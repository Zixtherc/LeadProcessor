import os
from dotenv import load_dotenv # Добавляем импорт
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

# Подгружаем переменные из файла .env в окружение
load_dotenv()

# Теперь эта функция вернет строку, а не None
DATABASE_URL = os.getenv("DATABASE_URL")

# Проверка на случай, если .env не найден или пуст
if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found in environment. Check your .env file!")

# Создаем движок
engine = create_async_engine(DATABASE_URL, echo=True)

# Настройка фабрики сессий
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Dependency Injection для FastAPI
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()