# Pourquoi cette organisation ?
# Élément	Rôle
# engine	Gère le pool de connexions PostgreSQL.
# pool_pre_ping=True	Vérifie qu'une connexion du pool est encore utilisable avant de la fournir.
# SessionLocal	Fabrique des sessions indépendantes.
# Base	Classe mère de nos futurs modèles SQLAlchemy.
# get_db()	Fournit une session à un endpoint FastAPI et la ferme après utilisation.

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings


# SQLAlchemy Engine
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
)


# Session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


# Base class for SQLAlchemy models
class Base(DeclarativeBase):
    pass


# FastAPI database dependency
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
