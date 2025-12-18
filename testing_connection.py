from sqlalchemy import create_engine, text
from fastapidb import Base  # your SQLAlchemy Base from your app
from fastapidb import engine  # if you already define it in your app

# If you don’t define `engine` in your app, use the same URL from alembic.ini:
# engine = create_engine("mysql+pymysql://jetsetgo:22247076@localhost/aviation_cli")

with engine.connect() as connection:
    print("✅ Successfully connected to database!")

    # Run a small test query
    result = connection.execute(text("SELECT DATABASE();"))
    db_name = result.scalar()
    print(f"📦 Connected to database: {db_name}")

    # Optional: check if Alembic version table exists
    result = connection.execute(text(
        "SHOW TABLES LIKE 'alembic_version';"
    ))
    if result.first():
        print("📜 Alembic version table found — migrations are tracked.")
    else:
        print("⚠️ No Alembic version table found — you need to run `alembic upgrade head`.")
