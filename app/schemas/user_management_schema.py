
from pydantic import BaseModel, ConfigDict


# ==========================================
# 1. UPDATE USER STATUS
# ==========================================

class UserStatusUpdate(BaseModel):

    isActive: bool

    model_config = ConfigDict(
        extra="forbid"
    )
