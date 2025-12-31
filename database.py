from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from config import settings


# Get database URL from environment
DATABASE_URL = settings.DATABASE_URL

# Single Unified Base Class (Reflection + to_dict)
class ReflectionBase(DeclarativeBase):
    """Universal Base class for all SQLAlchemy models with to_dict()."""
    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

# Create engine
engine = create_engine(
    DATABASE_URL,
    pool_size=3,
    max_overflow=20,
    pool_timeout=30,
    pool_recycle=1800,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Dependency to get database session
def get_db():
    """Database dependency for FastAPI"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
