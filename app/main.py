
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.database import (
    connect_database,
    close_database
)
from app.models.user import create_user_indexes
from app.routes.auth_routes import router as auth_router
from app.routes.user_routes import router as user_router
@asynccontextmanager
async def lifespan(app: FastAPI):

    # Khởi động ứng dụng
    await connect_database(app)
     # Create database indexes
    await create_user_indexes(app.state.db)

    yield

    # Đóng kết nối khi ứng dụng dừng
    await close_database(app)


app = FastAPI(
    title=settings.APP_NAME,
    description="ECommerce Backend API",
    version="1.0.0",
    lifespan=lifespan
)
# Register routes
app.include_router(auth_router)
app.include_router(user_router)
@app.get("/")
async def home():

    return {
        "success": True,
        "message": "ECommerce Python API is running"
    }


@app.get("/health")
async def health():

    return {
        "success": True,
        "message": "Server is healthy"
    }
