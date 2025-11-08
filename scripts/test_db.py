import asyncio
import time
from sqlalchemy import text
from app.db.session import engine

async def test_connection(retries=3, delay=2):
    for attempt in range(1, retries + 1):
        try:
            async with engine.connect() as conn:
                result = await conn.execute(text("SELECT NOW();"))
                print("✅ Connected to Postgres:", result.scalar())
                return
        except Exception as e:
            print(f"❌ Attempt {attempt} failed: {e}")
            if attempt < retries:
                print(f"⏳ Retrying in {delay}s...")
                time.sleep(delay)
    print("🚨 Could not connect after several attempts.")

if __name__ == "__main__":
    asyncio.run(test_connection())
