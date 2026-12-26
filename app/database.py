
from pymongo import AsyncMongoClient

from app.config import settings


async def connect_database(app):

    client = AsyncMongoClient(
        settings.MONGODB_URI
    )

    # Kiểm tra kết nối MongoDB
    await client.admin.command("ping")

    # Lưu MongoDB client vào ứng dụng
    app.state.mongo_client = client

    # Chọn database
    app.state.db = client[settings.MONGODB_DB]

    print("MongoDB connected successfully!")
    print(f"Database: {settings.MONGODB_DB}")


async def close_database(app):

    client = getattr(
        app.state,
        "mongo_client",
        None
    )

    if client is not None:
        await client.close()

        print("MongoDB connection closed!")
