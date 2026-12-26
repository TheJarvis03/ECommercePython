
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError

from app.config import settings
from app.models.user import build_user_document


# ==========================================
# 1. REGISTER USER
# ==========================================

async def register_user(db, user_data):

    # 1. Get registration data
    full_name = user_data.fullName.strip()

    normalized_email = user_data.email.strip().lower()

    password = user_data.password

    phone = user_data.phone or ""

    # 2. Check existing email
    existing_user = await db.users.find_one({
        "email": normalized_email
    })

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    # 3. Hash password using bcrypt
    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt(rounds=12)
    ).decode("utf-8")

    # 4. Build user document
    user_document = build_user_document(
        full_name=full_name,
        email=normalized_email,
        password_hash=password_hash,
        phone=phone
    )

    # 5. Save user to MongoDB
    try:

        result = await db.users.insert_one(
            user_document
        )

    except DuplicateKeyError:

        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    # 6. Return safe user information
    return {
        "id": str(result.inserted_id),
        "fullName": user_document["fullName"],
        "email": user_document["email"],
        "phone": user_document["phone"],
        "role": user_document["role"],
        "isActive": user_document["isActive"],
        "createdAt": user_document["createdAt"]
    }


# ==========================================
# 2. LOGIN USER
# ==========================================

async def login_user(db, login_data):

    # 1. Check JWT configuration
    if not settings.JWT_SECRET_KEY:

        raise HTTPException(
            status_code=500,
            detail="JWT_SECRET_KEY is not configured"
        )

    # 2. Normalize email
    normalized_email = login_data.email.strip().lower()

    # 3. Find user
    user = await db.users.find_one({
        "email": normalized_email
    })

    if not user:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # 4. Check account status
    if not user.get("isActive", True):

        raise HTTPException(
            status_code=403,
            detail="Account is disabled"
        )

    # 5. Compare password
    password_hash = user.get("passwordHash")

    if not password_hash:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    try:

        is_password_valid = bcrypt.checkpw(
            login_data.password.encode("utf-8"),
            password_hash.encode("utf-8")
        )

    except (ValueError, TypeError):

        is_password_valid = False

    if not is_password_valid:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # 6. Generate JWT
    now = datetime.now(timezone.utc)

    expire = now + timedelta(
        minutes=settings.JWT_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user["_id"]),
        "iat": now,
        "exp": expire
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )

    # 7. Return token and safe user information
    return {
        "accessToken": token,
        "tokenType": "Bearer",
        "expiresIn": "1d",
        "user": {
            "id": str(user["_id"]),
            "fullName": user["fullName"],
            "email": user["email"],
            "phone": user.get("phone", ""),
            "role": user["role"],
            "isActive": user.get("isActive", True)
        }
    }
