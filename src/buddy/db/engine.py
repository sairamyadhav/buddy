from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from buddy.config import settings

engine = create_engine(
    f"postgresql+psycopg2://{settings.db_user}:{settings.db_pass}@localhost:5432/{settings.db_name}"
)

SessionLocal = sessionmaker(bind=engine, autoflush=True, autocommit=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db = get_db()
db.execute(text("""
        CREATE TABLE employees (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            age INTEGER,
            salary NUMERIC(10, 2),
            is_active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """))

print("Table created successfully!")