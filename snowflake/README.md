# Snowflake Snowpark Python Module

A production-ready Snowpark module for Python projects. This guide covers both the Snowpark Python SDK and Snowflake CLI setup for seamless Snowflake development.

## What's Included

- **Snowpark Python SDK** - Modern DataFrame API for data processing
- **Snowflake CLI** - Command-line tool for Snowflake operations
- **Full setup guides** - Get up and running quickly
- **Working examples** - Real-world usage patterns

## Quick Start

### 1. Install UV (if needed)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# or: brew install uv
```

### 2. Install This Module

```bash
# From project root
uv pip install -e ./snowflake
```

### 3. Configure Credentials

```bash
cp ../.env.example ../.env
# Edit .env with your Snowflake credentials
```

### 4. Test It

```python
from snowflake_utils import SnowparkClient

with SnowparkClient() as client:
    df = client.sql("SELECT CURRENT_VERSION()")
    df.show()
```

## Snowpark Python SDK

### Why Snowpark?

Snowpark is Snowflake's modern Python API that provides:
- **DataFrame API** - Similar to pandas/PySpark
- **Lazy evaluation** - Optimized query execution
- **Type safety** - Better IDE support and fewer runtime errors
- **Python UDFs** - Write custom functions in Python
- **Better performance** - Optimized over the old connector

### Basic Usage

```python
from snowflake_utils import SnowparkClient

with SnowparkClient() as client:
    # SQL queries
    df = client.sql("SELECT * FROM my_table WHERE status = 'active'")
    df.show()

    # DataFrame API
    from snowflake.snowpark.functions import col
    filtered = df.filter(col("price") > 100)
    aggregated = filtered.group_by("category").count()
    aggregated.show()

    # Access tables directly
    users_df = client.table("users")
    users_df.select("user_id", "username").show()
```

### Configuration

The module uses environment variables from `.env`:

```env
SNOWFLAKE_ACCOUNT=xy12345.us-east-1
SNOWFLAKE_USER=your_username
SNOWFLAKE_PASSWORD=your_password
SNOWFLAKE_WAREHOUSE=COMPUTE_WH
SNOWFLAKE_DATABASE=MY_DATABASE
SNOWFLAKE_SCHEMA=PUBLIC
SNOWFLAKE_ROLE=MY_ROLE
```

### Key-Pair Authentication

For production, use key-pair auth:

```bash
# Generate keys
openssl genrsa 2048 | openssl pkcs8 -topk8 -inform PEM -out snowflake_key.p8 -nocrypt
openssl rsa -in snowflake_key.p8 -pubout -out snowflake_key.pub

# Configure in Snowflake
ALTER USER your_username SET RSA_PUBLIC_KEY='<public_key_content>';
```

Update `.env`:
```env
SNOWFLAKE_PRIVATE_KEY_PATH=/path/to/snowflake_key.p8
```

## Snowflake CLI

The Snowflake CLI is a command-line tool for managing Snowflake resources. See [CLI_GUIDE.md](CLI_GUIDE.md) for full documentation.

### Quick CLI Setup

```bash
# Install
brew install snowflake-cli
# or: uv pip install snowflake-cli-labs

# Configure
snow connection add

# Test
snow sql -q "SELECT CURRENT_VERSION()"
```

### Common CLI Commands

```bash
# Execute SQL
snow sql -q "SELECT * FROM my_table LIMIT 10"
snow sql -f script.sql

# Manage objects
snow object list warehouse
snow object list database
snow object describe table MY_TABLE

# Deploy Snowpark apps
snow snowpark deploy
snow snowpark execute procedure MY_PROC
```

See [CLI_GUIDE.md](CLI_GUIDE.md) for comprehensive CLI documentation.

## Examples

Check out the `../examples/` directory:

- **basic_query.py** - Snowpark basics and SQL queries
- **dataframe_operations.py** - DataFrame API operations
- **error_handling.py** - Proper exception handling

Run examples:
```bash
cd ../examples
python basic_query.py
```

## Working with Claude Code

This module is optimized for AI pair programming:

1. **Share your schema**:
   ```sql
   SHOW TABLES IN DATABASE my_db;
   DESCRIBE TABLE my_table;
   ```

2. **Ask Claude for help**:
   - "Help me write a query to find top customers by revenue"
   - "Optimize this slow query"
   - "Add error handling to this code"

3. **Let Claude use Snowpark's DataFrame API**:
   - Chain operations for complex transformations
   - Use type-safe column operations
   - Leverage lazy evaluation for performance

## API Reference

### SnowparkClient

```python
from snowflake_utils import SnowparkClient

client = SnowparkClient()
client.connect()

# Properties
client.session  # Access raw Snowpark Session
client.sql      # Shortcut to session.sql()
client.table    # Shortcut to session.table()

# Methods
client.connect(**kwargs)  # Create session
client.close()            # Close session
```

### Convenience Function

```python
from snowflake_utils import get_session

session = get_session()  # Returns Snowpark Session
df = session.sql("SELECT * FROM my_table")
session.close()
```

## Troubleshooting

### Import errors

```bash
# Reinstall module
uv pip install -e ./snowflake
```

### Connection issues

```python
# Test with explicit parameters
from snowflake_utils import SnowparkClient

client = SnowparkClient()
client.connect(
    account="xy12345.us-east-1",
    user="your_username",
    password="your_password",
    warehouse="COMPUTE_WH"
)
```

### Enable debug logging

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Resources

- [Snowpark Python Documentation](https://docs.snowflake.com/en/developer-guide/snowpark/python/index.html)
- [Snowpark API Reference](https://docs.snowflake.com/en/developer-guide/snowpark/reference/python/index.html)
- [Snowflake CLI Documentation](https://docs.snowflake.com/en/developer-guide/snowflake-cli/index.html)
- [Snowflake CLI Guide](CLI_GUIDE.md) - This repo's comprehensive CLI guide

## License

Provided as-is for educational and development purposes.
