from app.database.db import Base, engine
from app.database.models import AuditLog


def init_database():
    """
    Create all database tables.
    """

    Base.metadata.create_all(
        bind=engine
    )

    print("Database initialized successfully.")


if __name__ == "__main__":
    init_database()