import asyncio

from agent.tools.chroma_docs import ChromaDocumentStore
from backend.config.settings import get_settings
from backend.infrastructure.mysql.database import Database
from backend.infrastructure.mysql.models import Base
from backend.repositories.users import UserRepository
from backend.security import hash_password


async def bootstrap() -> None:
    settings = get_settings()
    database = Database(settings.mysql_url)
    async with database.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with database.session_factory() as session:
        users = UserRepository(session)
        if await users.by_email(settings.demo_user_email) is None:
            await users.create(settings.demo_user_email, hash_password(settings.demo_user_password))
    await database.close()
    store = ChromaDocumentStore(settings.chroma_path, settings.api_docs_path)
    if store.collection.count() == 0:
        store.reindex()


if __name__ == "__main__":
    asyncio.run(bootstrap())
