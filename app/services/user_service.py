
import re

from bson import ObjectId

from fastapi import HTTPException, status

from pymongo import DESCENDING


# ==========================================
# 1. GET ALL USERS
# ==========================================

async def get_users(
    db,
    page=1,
    limit=10,
    keyword=None,
    role=None,
    is_active=None
):

    # 1. Build filter
    query = {}

    # 2. Search keyword
    if keyword:

        keyword = re.escape(keyword.strip())

        query["$or"] = [
            {
                "fullName": {
                    "$regex": keyword,
                    "$options": "i"
                }
            },
            {
                "email": {
                    "$regex": keyword,
                    "$options": "i"
                }
            },
            {
                "phone": {
                    "$regex": keyword,
                    "$options": "i"
                }
            }
        ]

    # 3. Filter by role
    if role:

        if role not in ["admin", "customer"]:

            raise HTTPException(
                status_code=400,
                detail="Invalid user role"
            )

        query["role"] = role

    # 4. Filter by account status
    if is_active is not None:

        query["isActive"] = is_active

    # 5. Pagination
    skip = (page - 1) * limit

    # 6. Count total users
    total = await db.users.count_documents(query)

    # 7. Get users
    cursor = (
        db.users.find(
            query,
            {
                "passwordHash": 0
            }
        )
        .sort("createdAt", DESCENDING)
        .skip(skip)
        .limit(limit)
    )

    users = await cursor.to_list(length=limit)

    # 8. Convert ObjectId to string
    for user in users:

        user["id"] = str(user.pop("_id"))

    # 9. Pagination information
    total_pages = (total + limit - 1) // limit

    return {
        "users": users,
        "pagination": {
            "total": total,
            "page": page,
            "limit": limit,
            "totalPages": total_pages
        }
    }


# ==========================================
# 2. GET USER BY ID
# ==========================================

async def get_user_by_id(db, user_id):

    # 1. Validate ObjectId
    if not ObjectId.is_valid(user_id):

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID"
        )

    # 2. Find user
    user = await db.users.find_one(
        {
            "_id": ObjectId(user_id)
        },
        {
            "passwordHash": 0
        }
    )

    # 3. Check user exists
    if not user:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # 4. Convert ObjectId
    user["id"] = str(user.pop("_id"))

    return user


# ==========================================
# 3. UPDATE USER STATUS
# ==========================================

async def update_user_status(
    db,
    user_id,
    is_active,
    current_user
):

    # 1. Validate ObjectId
    if not ObjectId.is_valid(user_id):

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID"
        )

    target_id = ObjectId(user_id)

    current_user_id = current_user["_id"]

    # 2. Find target user
    target_user = await db.users.find_one({
        "_id": target_id
    })

    if not target_user:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # 3. Prevent self-disable
    if (
        target_id == current_user_id
        and is_active is False
    ):

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You cannot disable your own account"
        )

    # 4. Prevent disabling the last active admin
    if (
        target_user.get("role") == "admin"
        and target_user.get("isActive", True)
        and is_active is False
    ):

        active_admins = await db.users.count_documents({
            "role": "admin",
            "isActive": True
        })

        if active_admins <= 1:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot disable the last active admin"
            )

    # 5. Update status
    await db.users.update_one(
        {
            "_id": target_id
        },
        {
            "$set": {
                "isActive": is_active
            }
        }
    )

    # 6. Return updated user
    updated_user = await get_user_by_id(
        db,
        user_id
    )

    action = "activated" if is_active else "disabled"

    return {
        "user": updated_user,
        "action": action
    }
