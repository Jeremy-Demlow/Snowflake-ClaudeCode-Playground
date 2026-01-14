"""
Error Handling Example

Demonstrates proper error handling when working with Snowpark.

Prerequisites:
- Install the module: `uv pip install -e ../snowflake`
- Configure .env with your Snowflake credentials
"""

from snowflake_utils import SnowparkClient
from snowflake.snowpark.exceptions import (
    SnowparkSQLException,
    SnowparkSessionException,
)


def handle_connection_errors():
    """Demonstrate connection error handling."""
    print("\n1. Testing connection error handling...")
    try:
        client = SnowparkClient()
        client.connect()
        print("   \u2713 Connection successful")
        client.close()
    except ValueError as e:
        print(f"   Configuration Error: {e}")
    except SnowparkSessionException as e:
        print(f"   Session Error: {e}")
    except Exception as e:
        print(f"   Unexpected Error: {e}")


def handle_query_errors():
    """Demonstrate query error handling."""
    print("\n2. Testing query error handling...")
    try:
        with SnowparkClient() as client:
            # This will fail - invalid SQL
            client.sql("SELECT * FROM nonexistent_table_xyz").collect()
    except SnowparkSQLException as e:
        print("   SQL Error (expected): Table does not exist")
        print(f"   Error code: {e.error_code}")
        print(f"   Message: {str(e)[:100]}...")
    except Exception as e:
        print(f"   Unexpected Error: {e}")


def handle_runtime_errors():
    """Demonstrate runtime error handling."""
    print("\n3. Testing runtime error handling...")
    try:
        client = SnowparkClient()
        # Try to execute query without connecting first
        client.sql("SELECT 1")
    except RuntimeError as e:
        print(f"   Runtime Error (expected): {e}")
    except Exception as e:
        print(f"   Unexpected Error: {e}")
    finally:
        if client.session:
            client.close()


def safe_query_pattern():
    """Demonstrate a safe query pattern with full error handling."""
    print("\n4. Demonstrating safe query pattern...")
    client = None
    try:
        client = SnowparkClient()
        client.connect()

        # Execute query with error handling
        df = client.sql("SELECT CURRENT_TIMESTAMP() as now")
        results = df.collect()

        if results:
            print(f"   \u2713 Query successful: {results[0]['NOW']}")
        else:
            print("   No results returned")

    except SnowparkSQLException as e:
        print(f"   SQL Error: {e}")
        return None
    except SnowparkSessionException as e:
        print(f"   Session Error: {e}")
        return None
    except Exception as e:
        print(f"   Unexpected Error: {e}")
        return None
    finally:
        if client and client.session:
            client.close()
            print("   \u2713 Session closed")


def dataframe_error_handling():
    """Demonstrate DataFrame-specific error handling."""
    print("\n5. DataFrame error handling...")
    try:
        from snowflake.snowpark.functions import col

        with SnowparkClient() as client:
            # Try to divide by zero in DataFrame
            data = [(1, 0), (2, 0), (3, 0)]
            df = client.session.create_dataframe(data, schema=["a", "b"])

            # This will fail
            result_df = df.select((col("a") / col("b")).alias("division"))
            result_df.show()

    except SnowparkSQLException as e:
        print("   SQL Error (expected): Division by zero")
        print(f"   Error code: {e.error_code}")
    except Exception as e:
        print(f"   Error: {e}")


def main():
    print("Error Handling Examples")
    print("=" * 50)

    handle_connection_errors()
    handle_query_errors()
    handle_runtime_errors()
    safe_query_pattern()
    dataframe_error_handling()

    print("\n" + "=" * 50)
    print("Done!")
    print("\nKey Takeaways:")
    print("1. Always use try-except blocks for database operations")
    print("2. Handle specific exceptions (SnowparkSQLException, SnowparkSessionException)")
    print("3. Use context managers (with) for automatic cleanup")
    print("4. Always close sessions in finally blocks if not using context managers")
    print("5. Snowpark exceptions provide error codes and detailed messages")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nFatal Error: {e}")
        import sys
        sys.exit(1)
