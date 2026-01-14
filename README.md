# Snowflake-ClaudeCode-Playground

A production-ready Snowflake development playground optimized for AI-assisted development with Claude Code. Features modern Snowpark Python SDK and Snowflake CLI integration.

## What's Inside

- **Snowpark Python SDK** - Modern DataFrame API for data processing (like pandas/PySpark)
- **Snowflake CLI** - Command-line tool for Snowflake operations
- **MCP Server Integration** - Connect Claude Code directly to Snowflake (no Python needed!)
- **Demand Forecasting ML** - Complete ML pipeline example using Snowpark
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
├── .mcp/                        # MCP Server setup
│   ├── README.md               # MCP setup guide
│   ├── snowflake_mcp_setup.sql # SQL setup script
│   ├── YOUR_MCP_CREDENTIALS.md # Your credentials (if configured)
│   └── tools_config.yaml       # Tool permissions reference
├── snowflake/                   # Self-contained Snowpark module
│   ├── README.md               # Full Snowpark guide
│   ├── CLI_GUIDE.md            # Snowflake CLI guide
│   ├── pyproject.toml          # UV dependencies
│   └── snowflake_utils/        # The Python package
│       ├── __init__.py
│       └── connection.py       # SnowparkClient
├── demand_forecasting/          # ML pipeline example
│   ├── README.md               # Forecasting guide
│   ├── 01_explore_data.py      # Data exploration
│   ├── 02_train_model.py       # Model training
│   └── 03_predict.py           # Predictions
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

## MCP Server (Model Context Protocol)

**Connect Claude Code directly to Snowflake** - no Python scripts needed!

### What You Get
- ✅ Execute SQL queries directly from conversation
- ✅ Search Snowflake documentation with Cortex Search
- ✅ Secure OAuth authentication
- ✅ Role-based access control

### Quick Setup
```bash
# 1. Run the Snowflake setup script
snow sql -c claude -f .mcp/snowflake_mcp_setup.sql

# 2. Save the OAuth credentials from output

# 3. Configure Claude Code with credentials
# See .mcp/README.md for detailed instructions
```

**Full guide:** [.mcp/README.md](.mcp/README.md)

## Demand Forecasting ML Pipeline

Complete end-to-end ML example using **Snowpark** on the Tasty Bytes dataset.

### What's Included
- **Data Exploration** - Understand 10M+ records of food truck sales
- **Model Training** - Baseline using 7-day rolling averages (MAE ~5.8)
- **Predictions** - Forecast demand by location and menu item

### Run It
```bash
# 1. Explore the data
python demand_forecasting/01_explore_data.py

# 2. Train the model
python demand_forecasting/02_train_model.py

# 3. Make predictions
python demand_forecasting/03_predict.py
```

**Full guide:** [demand_forecasting/README.md](demand_forecasting/README.md)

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

- **[.mcp/README.md](.mcp/README.md)** - MCP Server setup and configuration
- **[demand_forecasting/README.md](demand_forecasting/README.md)** - ML pipeline guide
- **[snowflake/README.md](snowflake/README.md)** - Comprehensive Snowpark guide
- **[snowflake/CLI_GUIDE.md](snowflake/CLI_GUIDE.md)** - Snowflake CLI documentation
- **[examples/README.md](examples/README.md)** - Examples overview
- [Snowpark Python Docs](https://docs.snowflake.com/en/developer-guide/snowpark/python/index.html)
- [Snowflake CLI Docs](https://docs.snowflake.com/en/developer-guide/snowflake-cli/index.html)
- [MCP Protocol Spec](https://modelcontextprotocol.io)

## License

Provided as-is for educational and development purposes.
