# Snowflake-ClaudeCode-Playground

A production-ready Snowflake development playground optimized for AI-assisted development with Claude Code. Features modern Snowpark Python SDK and Snowflake CLI integration.

## What's Inside

- **Snowpark Python SDK** - Modern DataFrame API for data processing (like pandas/PySpark)
- **Snowflake CLI** - Command-line tool for Snowflake operations
- **Modular design** - Copy `snowflake/` to any project
- **Working examples** - Real-world usage patterns
- **UV package management** - Modern, fast Python dependency management

## Quick Start

```bash
# 1. Install UV (if needed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Set up credentials
cp .env.example .env
# Edit .env with your Snowflake credentials

# 3. Install the module
uv pip install -e ./snowflake

# 4. Try it out
python examples/basic_query.py
```

## Snowpark Python SDK

### Why Snowpark?

Snowpark is Snowflake's modern Python API:
- DataFrame API similar to pandas/PySpark
- Lazy evaluation for optimized performance
- Type-safe operations
- Better than the old connector
- Integrated support for Python UDFs

### Quick Example

```python
from snowflake_utils import SnowparkClient

with SnowparkClient() as client:
    # SQL
    df = client.sql("SELECT * FROM my_table WHERE status = 'active'")
    df.show()

    # DataFrame API
    from snowflake.snowpark.functions import col
    filtered = df.filter(col("price") > 100)
    filtered.group_by("category").count().show()
```

## Snowflake CLI

Manage Snowflake from the command line:

```bash
# Install
brew install snowflake-cli
# or: uv pip install snowflake-cli-labs

# Configure
snow connection add

# Use it
snow sql -q "SELECT * FROM my_table LIMIT 10"
snow object list database
snow snowpark deploy
```

See [snowflake/CLI_GUIDE.md](snowflake/CLI_GUIDE.md) for full CLI documentation.

## Project Structure

```
.
├── README.md                    # This file
├── .env.example                 # Credentials template
├── .gitignore                   # Excludes .env and artifacts
├── snowflake/                   # Self-contained Snowpark module
│   ├── README.md               # Full Snowpark guide
│   ├── CLI_GUIDE.md            # Snowflake CLI guide
│   ├── pyproject.toml          # UV dependencies
│   └── snowflake_utils/        # The Python package
│       ├── __init__.py
│       └── connection.py       # SnowparkClient
└── examples/                    # Working examples
    ├── README.md
    ├── basic_query.py
    ├── dataframe_operations.py
    └── error_handling.py
```

## Examples

Check out the `examples/` directory:

- **basic_query.py** - Snowpark basics, SQL queries, DataFrame creation
- **dataframe_operations.py** - DataFrame API, filtering, aggregations
- **error_handling.py** - Proper exception handling patterns

Run them:
```bash
cd examples
python basic_query.py
```

## Use in Your Projects

The `snowflake/` directory is self-contained:

1. Copy `snowflake/` to your project
2. Copy `.env.example` and create `.env`
3. Install: `uv pip install -e ./snowflake`
4. Import: `from snowflake_utils import SnowparkClient`

## Working with Claude Code

This playground is optimized for AI pair programming:

**When working with Claude:**
1. Share your schema (SHOW TABLES, DESCRIBE TABLE)
2. Describe what your data represents
3. Ask Claude to use Snowpark's DataFrame API for complex operations
4. Request error handling and best practices
5. Let Claude help optimize slow queries

**Example prompts:**
- "Help me write a query to find top 10 customers by revenue"
- "Use Snowpark DataFrame API to aggregate sales by category"
- "Add proper error handling to this Snowpark code"
- "Optimize this query using Snowpark lazy evaluation"

## Configuration

Edit `.env` with your credentials:

```env
SNOWFLAKE_ACCOUNT=xy12345.us-east-1
SNOWFLAKE_USER=your_username
SNOWFLAKE_PASSWORD=your_password
SNOWFLAKE_WAREHOUSE=COMPUTE_WH
SNOWFLAKE_DATABASE=MY_DATABASE
SNOWFLAKE_SCHEMA=PUBLIC
SNOWFLAKE_ROLE=MY_ROLE
```

For production, use key-pair authentication (see [snowflake/README.md](snowflake/README.md)).

## Requirements

- Python 3.10+
- Snowflake account with credentials
- UV package manager (or pip/conda)

## Documentation

- **[snowflake/README.md](snowflake/README.md)** - Comprehensive Snowpark guide
- **[snowflake/CLI_GUIDE.md](snowflake/CLI_GUIDE.md)** - Snowflake CLI documentation
- **[examples/README.md](examples/README.md)** - Examples overview
- [Snowpark Python Docs](https://docs.snowflake.com/en/developer-guide/snowpark/python/index.html)
- [Snowflake CLI Docs](https://docs.snowflake.com/en/developer-guide/snowflake-cli/index.html)

## License

Provided as-is for educational and development purposes.
