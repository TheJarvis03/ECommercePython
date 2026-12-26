
from typing import Optional

from fastapi import (
    APIRouter,
    Depends,
    Query
)

from app.dependencies.database import get_database

from app.dependencies.auth import (
    get_current_user,
    require_admin
)

from app.schemas.user_management_schema import (
    UserStatusUpdate
)

from app.controllers.user_controller import (
    get_users_controller,
    get_user_by_id_controller,
    update_user_status_controller,
    get_my_profile_controller
)


router = APIRouter(
    prefix="/api/users",
    tags=["Users"]
)


# ==========================================
# 1. GET MY PROFILE
# ==========================================

@router.get("/me")
async def get_my_profile(
    current_user=Depends(get_current_user)
):

    return await get_my_profile_controller(
        current_user
    )


# ==========================================
# 2. GET ALL USERS
# ==========================================

@router.get("")
async def get_all_users(

    page: int = Query(
        default=1,
        ge=1
    ),

    limit: int = Query(
        default=10,
        ge=1,
        le=100
    ),

    keyword: Optional[str] = None,

    role: Optional[str] = None,

    is_active: Optional[bool] = None,

    db=Depends(get_database),

    current_user=Depends(require_admin)

):

    return await get_users_controller(
        db=db,
        page=page,
        limit=limit,
        keyword=keyword,
        role=role,
        is_active=is_active
    )


# ==========================================
# 3. GET USER BY ID
# ==========================================

@router.get("/{user_id}")
async def get_user_by_id_route(

    user_id: str,

    db=Depends(get_database),

    current_user=Depends(require_admin)

):

    return await get_user_by_id_controller(
        db,
        user_id
    )


# ==========================================
# 4. UPDATE USER STATUS
# ==========================================

@router.patch("/{user_id}/status")
async def update_user_status_route(

    user_id: str,

    status_data: UserStatusUpdate,

    db=Depends(get_database),

    current_user=Depends(require_admin)

):

    return await update_user_status_controller(
        db=db,
        user_id=user_id,
        is_active=status_data.isActive,
        current_user=current_user
    )
