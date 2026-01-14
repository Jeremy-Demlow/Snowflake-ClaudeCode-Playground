## Examples

This directory contains example scripts demonstrating how to use the Snowflake Snowpark module.

## Setup

1. **Install the module** (from project root):
   ```bash
   uv pip install -e ./snowflake
   ```

2. **Configure credentials**:
   ```bash
   cp .env.example .env
   # Edit .env with your Snowflake credentials
   ```

3. **Run examples**:
   ```bash
   python basic_query.py
   python dataframe_operations.py
   python error_handling.py
   ```

## Available Examples

### basic_query.py
Introduction to Snowpark:
- Connecting to Snowflake
- Executing SQL queries
- Getting current context
- Listing tables
- Creating and displaying DataFrames

### dataframe_operations.py
Snowpark DataFrame API:
- Date manipulation
- Creating DataFrames from Python data
- Filtering and selecting
- Aggregations and grouping
- Working with existing tables

### error_handling.py
Proper error handling patterns:
- Connection errors
- SQL errors
- Runtime errors
- DataFrame operation errors
- Best practices for production code

## Why Snowpark?

Snowpark is Snowflake's modern Python API that provides:
- DataFrame API similar to pandas/PySpark
- Lazy evaluation for optimized query execution
- Type-safe operations
- Better performance than the old connector
- Integrated support for Python UDFs and stored procedures

## Quick Example

```python
from snowflake_utils import SnowparkClient

with SnowparkClient() as client:
    # SQL
    df = client.sql("SELECT * FROM my_table LIMIT 10")
    df.show()

    # DataFrame API
    from snowflake.snowpark.functions import col
    filtered = df.filter(col("price") > 100)
    filtered.show()
```

## Tips

- Use `client.sql()` for SQL queries (returns DataFrame)
- Use `client.table()` to access tables as DataFrames
- Call `.collect()` to fetch results to Python
- Call `.show()` to display results in terminal
- Chain DataFrame operations for complex transformations
- See [Snowpark Documentation](https://docs.snowflake.com/en/developer-guide/snowpark/python/index.html) for more
