
from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    ConfigDict,
    field_validator
)


# ==========================================
# 1. ADDRESS SCHEMA
# ==========================================

class AddressSchema(BaseModel):

    recipient: str = Field(
        min_length=2,
        max_length=100
    )

    phone: str = Field(
        min_length=8,
        max_length=20
    )

    detail: str = Field(
        min_length=1,
        max_length=255
    )

    ward: str = ""

    district: str = ""

    city: str = Field(
        min_length=1,
        max_length=100
    )

    isDefault: bool = False

    model_config = ConfigDict(
        extra="forbid"
    )


# ==========================================
# 2. USER REGISTER SCHEMA
# ==========================================

class UserRegister(BaseModel):

    fullName: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    password: str = Field(
        min_length=6
    )

    phone: str = ""

    @field_validator("fullName")
    @classmethod
    def validate_full_name(cls, value):

        value = value.strip()

        if len(value) < 2:
            raise ValueError(
                "Họ tên phải có ít nhất 2 ký tự"
            )

        return value

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value):

        return str(value).strip().lower()

    @field_validator("phone")
    @classmethod
    def normalize_phone(cls, value):

        return value.strip()

    model_config = ConfigDict(
        extra="forbid"
    )


# ==========================================
# 3. USER LOGIN SCHEMA
# ==========================================

class UserLogin(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=1
    )

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value):

        return str(value).strip().lower()

    model_config = ConfigDict(
        extra="forbid"
    )


# ==========================================
# 4. USER UPDATE SCHEMA
# ==========================================

class UserUpdate(BaseModel):

    fullName: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    phone: Optional[str] = Field(
        default=None,
        max_length=20
    )

    @field_validator("fullName")
    @classmethod
    def validate_full_name(cls, value):

        if value is not None:
            value = value.strip()

            if len(value) < 2:
                raise ValueError(
                    "Họ tên phải có ít nhất 2 ký tự"
                )

        return value

    @field_validator("phone")
    @classmethod
    def normalize_phone(cls, value):

        if value is not None:
            return value.strip()

        return value

    model_config = ConfigDict(
        extra="forbid"
    )


# ==========================================
# 5. USER RESPONSE SCHEMA
# ==========================================

class UserResponse(BaseModel):

    id: str

    fullName: str

    email: EmailStr

    phone: str = ""

    role: str

    isActive: bool

    createdAt: datetime

    model_config = ConfigDict(
        extra="ignore"
    )


# ==========================================
# 6. USER PROFILE RESPONSE SCHEMA
# ==========================================

class UserProfileResponse(UserResponse):

    addresses: list[AddressSchema] = Field(
        default_factory=list
    )
