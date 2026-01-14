"""
Snowpark DataFrame Operations Example

Demonstrates using Snowpark's DataFrame API for data manipulation.

Prerequisites:
- Install the module: `uv pip install -e ../snowflake`
- Configure .env with your Snowflake credentials
"""

from datetime import datetime, timedelta
from snowflake_utils import SnowparkClient
from snowflake.snowpark.functions import col, lit, dateadd


def main():
    print("Snowpark DataFrame Operations Example")
    print("=" * 50)

    with SnowparkClient() as client:
        # Example 1: Working with dates using DataFrame API
        print("\n1. Date manipulation with Snowpark...")
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

        df = client.sql(f"""
            SELECT
                CURRENT_DATE() as today,
                '{start_date}'::DATE as start_date,
                DATEDIFF('day', '{start_date}'::DATE, CURRENT_DATE()) as days_ago
        """)

        result = df.collect()
        print(f"   Today: {result[0]['TODAY']}")
        print(f"   Start: {result[0]['START_DATE']}")
        print(f"   Days ago: {result[0]['DAYS_AGO']}")

        # Example 2: Creating and filtering DataFrames
        print("\n2. Creating and filtering DataFrames...")

        # Create sample data
        data = [
            (1, "Product A", 100, "active"),
            (2, "Product B", 250, "active"),
            (3, "Product C", 1500, "active"),
            (4, "Product D", 50, "inactive"),
        ]
        schema = ["id", "name", "price", "status"]
        df = client.session.create_dataframe(data, schema=schema)

        # Filter DataFrame
        active_expensive = df.filter(
            (col("status") == "active") & (col("price") > 100)
        )

        print("   Active products over $100:")
        active_expensive.show()

        # Example 3: Aggregations
        print("\n3. Aggregations with Snowpark...")
        from snowflake.snowpark.functions import sum as sum_, avg, count

        stats = df.group_by("status").agg([
            count("*").alias("count"),
            sum_("price").alias("total_price"),
            avg("price").alias("avg_price")
        ])

        print("   Statistics by status:")
        stats.show()

        # Example 4: Working with existing tables (if you have any)
        print("\n4. Querying existing tables...")
        try:
            # Try to get information schema
            tables_df = client.sql("""
                SELECT table_name, row_count, bytes
                FROM information_schema.tables
                WHERE table_schema = CURRENT_SCHEMA()
                LIMIT 5
            """)
            tables = tables_df.collect()

            if tables:
                print("   Sample tables in current schema:")
                for table in tables:
                    print(f"   - {table['TABLE_NAME']}: {table['ROW_COUNT']} rows")
            else:
                print("   No tables found")
        except Exception as e:
            print(f"   Could not query tables: {e}")

    print("\n" + "=" * 50)
    print("Done!")
    print("\nKey Snowpark concepts demonstrated:")
    print("- Creating DataFrames from Python data")
    print("- Filtering with conditions")
    print("- Aggregations and grouping")
    print("- Working with SQL and DataFrame APIs together")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nError: {e}")
        import sys
        sys.exit(1)
