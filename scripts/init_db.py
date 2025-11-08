import asyncio
from app.db.session import engine
from app.db.base import Base

async def init_db(drop_existing: bool = False):
    async with engine.begin() as conn:
        if drop_existing:
            print("⚠️ Dropping all tables...")
            await conn.run_sync(Base.metadata.drop_all)
        print("🛠️ Creating tables (if not exist)...")
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database schema initialization complete!")

if __name__ == "__main__":
    asyncio.run(init_db(drop_existing=False))
