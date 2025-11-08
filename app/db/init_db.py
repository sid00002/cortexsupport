import asyncio
import logging
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.db.session import engine, async_session_maker
from app.db.base import Base

# Import all models so they get registered in Base.metadata
from app.models.user import User
from app.models.agent import Agent
from app.models.ticket import Ticket
from app.models.message import Message

logger = logging.getLogger(__name__)


async def init_db():
    async with engine.begin() as conn:
        print("⚠️ Dropping and recreating all tables...")
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Tables dropped and recreated.")
    await seed_default_ai_agent()


async def seed_default_ai_agent():
    """
    Seeds the database with a default AI Agent if it doesn't exist.
    This agent will be used to handle AI-driven tickets or auto responses.
    """
    async with async_session_maker() as session:  
        ai_agent_exists = await session.execute(
            text("SELECT COUNT(*) FROM agents WHERE is_ai = true")
        )
        count = ai_agent_exists.scalar_one()

        if count == 0:
            logger.info("Seeding default AI agent...")
            ai_agent = Agent(
                name="Cortex AI Assistant",
                email="ai@cortexsupport.com",
                is_ai=True,
                active=True
            )
            session.add(ai_agent)
            await session.commit()
            logger.info("✅ Default AI agent created successfully.")
        else:
            logger.info("ℹ️ Default AI agent already exists — skipping seeding.")


if __name__ == "__main__":
    asyncio.run(init_db())
