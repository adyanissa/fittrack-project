# create_db.py
"""
Create database and all tables
"""
from sqlalchemy import create_engine, text
from app import create_app, db
from config import Config


def ensure_database_exists():
    """Create database if it doesn't exist"""
    uri = Config.SQLALCHEMY_DATABASE_URI
    db_name = uri.rsplit("/", 1)[1].split("?")[0]

    # Connect to MySQL server (without database)
    server_uri = uri.rsplit("/", 1)[0] + "/"
    engine = create_engine(server_uri)

    with engine.connect() as conn:
        # Execute with autocommit
        conn.execution_options(autocommit=True).execute(
            text(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
        )

    print(f" Database '{db_name}' ready!")


def create_all_tables():
    """Create all database tables"""
    app = create_app("development")

    with app.app_context():
        print("  Creating all tables...")
        db.create_all()
        print(" All tables created!")

        # List created tables
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()

        print(f"\n Created {len(tables)} tables:")
        for i, table in enumerate(tables, 1):
            print(f"   {i}. {table}")


def main():
    """Main function"""
    print(" Starting database initialization...\n")

    # Step 1: Ensure database exists
    ensure_database_exists()

    # Step 2: Create all tables
    create_all_tables()

    print("\n Database initialization complete!")


if __name__ == "__main__":
    main()