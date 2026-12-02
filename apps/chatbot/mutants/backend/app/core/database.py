from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from backend.app.core.config import settings

# SQLite compatibility arguments
connect_args = {}
if "sqlite" in settings.DATABASE_URL:
    connect_args["check_same_thread"] = False

engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,
    connect_args=connect_args,
    future=True,
)

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)
async_sessionmaker = AsyncSessionLocal  # Alias for compatibility with existing tests

Base = declarative_base()


initialized = False
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_get_db__mutmut: MutantDict = {}  # type: ignore # mutmut generated

@_mutmut_mutated(mutants_x_get_db__mutmut)
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields an active database session.
    Ensures the database schema is initialized (including legacy columns) before first use.
    """
    global initialized
    if not initialized:
        # Initialize tables and add missing columns (e.g., enable_memory) if needed.
        # This is safe to call multiple times; it will create tables if absent and ignore existing schema.
        await init_db()
        initialized = True
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

async def x_get_db__mutmut_orig() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields an active database session.
    Ensures the database schema is initialized (including legacy columns) before first use.
    """
    global initialized
    if not initialized:
        # Initialize tables and add missing columns (e.g., enable_memory) if needed.
        # This is safe to call multiple times; it will create tables if absent and ignore existing schema.
        await init_db()
        initialized = True
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

async def x_get_db__mutmut_1() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields an active database session.
    Ensures the database schema is initialized (including legacy columns) before first use.
    """
    global initialized
    if initialized:
        # Initialize tables and add missing columns (e.g., enable_memory) if needed.
        # This is safe to call multiple times; it will create tables if absent and ignore existing schema.
        await init_db()
        initialized = True
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

async def x_get_db__mutmut_2() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields an active database session.
    Ensures the database schema is initialized (including legacy columns) before first use.
    """
    global initialized
    if not initialized:
        # Initialize tables and add missing columns (e.g., enable_memory) if needed.
        # This is safe to call multiple times; it will create tables if absent and ignore existing schema.
        await init_db()
        initialized = None
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

async def x_get_db__mutmut_3() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields an active database session.
    Ensures the database schema is initialized (including legacy columns) before first use.
    """
    global initialized
    if not initialized:
        # Initialize tables and add missing columns (e.g., enable_memory) if needed.
        # This is safe to call multiple times; it will create tables if absent and ignore existing schema.
        await init_db()
        initialized = False
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

mutants_x_get_db__mutmut['_mutmut_orig'] = x_get_db__mutmut_orig # type: ignore # mutmut generated
mutants_x_get_db__mutmut['x_get_db__mutmut_1'] = x_get_db__mutmut_1 # type: ignore # mutmut generated
mutants_x_get_db__mutmut['x_get_db__mutmut_2'] = x_get_db__mutmut_2 # type: ignore # mutmut generated
mutants_x_get_db__mutmut['x_get_db__mutmut_3'] = x_get_db__mutmut_3 # type: ignore # mutmut generated
mutants_x_init_db__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_init_db__mutmut)
async def init_db() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_orig() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_1() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(None)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_2() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "XXsqliteXX" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_3() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "SQLITE" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_4() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" not in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_5() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = None
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_6() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                None
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_7() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text(None)
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_8() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("XXPRAGMA table_info(knowledge_document_chunks);XX")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_9() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("pragma table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_10() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA TABLE_INFO(KNOWLEDGE_DOCUMENT_CHUNKS);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_11() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = None
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_12() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[2] for row in pragma_result.fetchall()]
            if "user_id" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_13() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "XXuser_idXX" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_14() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "USER_ID" not in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.


async def x_init_db__mutmut_15() -> None:
    """Create database tables if they do not exist and ensure schema is up-to-date.
    This function is safe to call multiple times; it creates missing tables and
    adds new columns (e.g., `user_id` on `knowledge_document_chunks`) via ALTER
    statements when necessary.
    """
    # Import all model modules so that Base.metadata knows about the tables
    from backend.app.models import (
        user,
        user_memory,
        doctor,
        appointment,
        service,
        chatbot,
        medicine,
    )
    # 1️⃣ Create all tables defined by the models
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # 2️⃣ SQLite‑specific legacy migration: add ``user_id`` column if missing
    if "sqlite" in settings.DATABASE_URL:
        async with engine.begin() as conn:
            from sqlalchemy import text
            pragma_result = await conn.execute(
                text("PRAGMA table_info(knowledge_document_chunks);")
            )
            columns = [row[1] for row in pragma_result.fetchall()]
            if "user_id" in columns:
                await conn.execute(
                    text(
                        "ALTER TABLE knowledge_document_chunks ADD COLUMN user_id INTEGER"
                    )
                )
            # else: column already present – nothing to do
    # Note: For production migrations, use Alembic instead of this function.

mutants_x_init_db__mutmut['_mutmut_orig'] = x_init_db__mutmut_orig # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_1'] = x_init_db__mutmut_1 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_2'] = x_init_db__mutmut_2 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_3'] = x_init_db__mutmut_3 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_4'] = x_init_db__mutmut_4 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_5'] = x_init_db__mutmut_5 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_6'] = x_init_db__mutmut_6 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_7'] = x_init_db__mutmut_7 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_8'] = x_init_db__mutmut_8 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_9'] = x_init_db__mutmut_9 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_10'] = x_init_db__mutmut_10 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_11'] = x_init_db__mutmut_11 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_12'] = x_init_db__mutmut_12 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_13'] = x_init_db__mutmut_13 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_14'] = x_init_db__mutmut_14 # type: ignore # mutmut generated
mutants_x_init_db__mutmut['x_init_db__mutmut_15'] = x_init_db__mutmut_15 # type: ignore # mutmut generated


