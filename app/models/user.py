
from datetime import datetime, timezone

from bson import ObjectId


# ==========================================
# 1. USER CONSTANTS
# ==========================================

USER_ROLES = ["customer", "admin"]


# ==========================================
# 2. ADDRESS DOCUMENT
# ==========================================

def build_address_document(data: dict) -> dict:

    return {
        "_id": ObjectId(),

        "recipient": data["recipient"].strip(),

        "phone": data["phone"].strip(),

        "detail": data["detail"].strip(),

        "ward": data.get("ward", "").strip(),

        "district": data.get("district", "").strip(),

        "city": data["city"].strip(),

        "isDefault": data.get("isDefault", False)
    }


# ==========================================
# 3. USER DOCUMENT
# ==========================================

def build_user_document(
    full_name: str,
    email: str,
    password_hash: str,
    phone: str = ""
) -> dict:

    now = datetime.now(timezone.utc)

    return {
        "fullName": full_name.strip(),

        "email": email.strip().lower(),

        "passwordHash": password_hash,

        "phone": phone.strip(),

        "role": "customer",

        "addresses": [],

        "isActive": True,

        "createdAt": now,

        "updatedAt": now
    }


# ==========================================
# 4. CREATE USER INDEXES
# ==========================================

async def create_user_indexes(db):

    await db.users.create_index(
        [("email", 1)],
        unique=True,
        # name="email_unique_index"
    )
    print("User indexes checked successfully!")
