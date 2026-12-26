
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from bson import ObjectId

import jwt
from jwt.exceptions import InvalidTokenError

from app.config import settings
from app.dependencies.database import get_database


# ==========================================
# 1. HTTP BEARER SECURITY
# ==========================================

security = HTTPBearer(auto_error=False)


# ==========================================
# 2. GET CURRENT USER
# ==========================================

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db=Depends(get_database)
):

    # 1. Check token exists
    if credentials is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = credentials.credentials

    # 2. Decode and verify JWT
    try:

        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
            options={
                "require": ["sub", "exp"]
            }
        )

        user_id = payload.get("sub")

        # 3. Validate User ID
        if not user_id or not ObjectId.is_valid(user_id):

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token",
                headers={"WWW-Authenticate": "Bearer"}
            )

    except InvalidTokenError:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # 4. Find User in MongoDB
    user = await db.users.find_one({
        "_id": ObjectId(user_id)
    })

    if not user:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # 5. Check account status
    if not user.get("isActive", True):

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is disabled"
        )

    # 6. Return current User
    return user


# ==========================================
# 3. REQUIRE ROLES
# ==========================================

def require_roles(*allowed_roles):

    async def role_checker(
        current_user: dict = Depends(get_current_user)
    ):

        if current_user.get("role") not in allowed_roles:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to access this resource"
            )

        return current_user

    return role_checker


# ==========================================
# 4. REQUIRE ADMIN
# ==========================================

require_admin = require_roles("admin")
