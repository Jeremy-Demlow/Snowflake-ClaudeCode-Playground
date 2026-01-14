"""
Basic Snowflake Snowpark Query Example

This script demonstrates the most basic usage of the Snowpark connection module.

Prerequisites:
- Install the module: `uv pip install -e ../snowflake`
- Configure .env with your Snowflake credentials
"""

from snowflake_utils import SnowparkClient


def main():
    print("Basic Snowflake Snowpark Example")
    print("=" * 50)

    # Using context manager for automatic cleanup
    with SnowparkClient() as client:
        # Check Snowflake version
        print("\n1. Checking Snowflake version...")
        df = client.sql("SELECT CURRENT_VERSION()").collect()
        print(f"   Snowflake version: {df[0][0]}")

        # Get current user and role
        print("\n2. Getting current context...")
        query = """
            SELECT
                CURRENT_USER() as user,
                CURRENT_ROLE() as role,
                CURRENT_WAREHOUSE() as warehouse,
                CURRENT_DATABASE() as database,
                CURRENT_SCHEMA() as schema
        """
        context = client.sql(query).collect()
        row = context[0]
        print(f"   User: {row['USER']}")
        print(f"   Role: {row['ROLE']}")
        print(f"   Warehouse: {row['WAREHOUSE']}")
        print(f"   Database: {row['DATABASE']}")
        print(f"   Schema: {row['SCHEMA']}")

        # List tables in current schema
        print("\n3. Listing tables in current schema...")
        tables = client.sql("SHOW TABLES").collect()
        if tables:
            print(f"   Found {len(tables)} tables:")
            for table in tables[:5]:  # Show first 5
                print(f"   - {table['name']}")
            if len(tables) > 5:
                print(f"   ... and {len(tables) - 5} more")
        else:
            print("   No tables found in current schema")

        # Example using Snowpark DataFrame API
        print("\n4. Using Snowpark DataFrame API...")
        # Create a simple DataFrame
        data = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
        schema = ["id", "name"]
        df = client.session.create_dataframe(data, schema=schema)
        print("   Created DataFrame:")
        df.show()

    print("\n" + "=" * 50)
    print("Done! Session automatically closed.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nError: {e}")
        print("\nMake sure you have:")
        print("1. Installed the module: uv pip install -e ../snowflake")
        print("2. Created a .env file with your Snowflake credentials")
        import sys
        sys.exit(1)
