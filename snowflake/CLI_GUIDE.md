## Snowflake CLI Setup Guide

The Snowflake CLI is a command-line tool for managing Snowflake resources, executing queries, and deploying applications.

### Installation

#### Option 1: Using Homebrew (macOS/Linux)

```bash
brew tap Snowflake-Labs/snowflake-cli
brew install snowflake-cli
```

#### Option 2: Using pip/uv

```bash
# With UV (recommended)
uv pip install snowflake-cli-labs

# With pip
pip install snowflake-cli-labs
```

#### Option 3: Using pipx (isolated environment)

```bash
pipx install snowflake-cli-labs
```

### Verify Installation

```bash
snow --version
```

### Configuration

#### Create Connection Configuration

The Snowflake CLI uses a configuration file at `~/.snowflake/config.toml`:

```bash
# Create the directory
mkdir -p ~/.snowflake

# Create initial config
snow connection add
```

You'll be prompted for:
- Connection name (e.g., `dev`, `prod`)
- Account identifier
- Username
- Authentication method (password, key-pair, SSO)
- Warehouse, database, schema, role

#### Example config.toml

```toml
[connections.dev]
account = "xy12345.us-east-1"
user = "your_username"
password = "your_password"  # Or use key-pair auth
warehouse = "COMPUTE_WH"
database = "MY_DATABASE"
schema = "PUBLIC"
role = "MY_ROLE"

[connections.prod]
account = "xy12345.us-east-1"
user = "your_username"
authenticator = "externalbrowser"  # For SSO
warehouse = "PROD_WH"
database = "PROD_DATABASE"
schema = "PUBLIC"
role = "PROD_ROLE"
```

### Basic Usage

#### Test Connection

```bash
# Test default connection
snow connection test

# Test specific connection
snow connection test --connection dev
```

#### Execute SQL

```bash
# Run a simple query
snow sql -q "SELECT CURRENT_VERSION()"

# Run with specific connection
snow sql -q "SELECT CURRENT_USER()" --connection prod

# Execute SQL file
snow sql -f queries/my_query.sql

# Interactive SQL shell
snow sql
```

#### Manage Objects

```bash
# List warehouses
snow object list warehouse

# List databases
snow object list database

# Describe a table
snow object describe table MY_TABLE

# Show grants
snow sql -q "SHOW GRANTS ON TABLE MY_TABLE"
```

#### Snowpark Projects

```bash
# Create a new Snowpark project
snow init my_project

# Deploy Snowpark procedures/functions
snow snowpark deploy

# Execute a stored procedure
snow snowpark execute procedure MY_PROC
```

### Key-Pair Authentication with CLI

#### Generate Keys

```bash
# Generate private key
openssl genrsa 2048 | openssl pkcs8 -topk8 -inform PEM -out ~/.snowflake/snowflake_key.p8 -nocrypt

# Generate public key
openssl rsa -in ~/.snowflake/snowflake_key.p8 -pubout -out ~/.snowflake/snowflake_key.pub
```

#### Configure Snowflake User

```sql
-- Copy the public key content (without headers)
-- Then in Snowflake:
ALTER USER your_username SET RSA_PUBLIC_KEY='MIIBIjANBg...';
```

#### Update config.toml

```toml
[connections.dev]
account = "xy12345.us-east-1"
user = "your_username"
private_key_path = "~/.snowflake/snowflake_key.p8"
warehouse = "COMPUTE_WH"
database = "MY_DATABASE"
schema = "PUBLIC"
role = "MY_ROLE"
```

### Common Commands

```bash
# Connection management
snow connection list
snow connection test
snow connection set-default dev

# SQL execution
snow sql -q "SELECT * FROM MY_TABLE LIMIT 10"
snow sql -f script.sql
snow sql  # Interactive mode

# Object management
snow object list warehouse
snow object list database
snow object list schema --database MY_DB
snow object list table --database MY_DB --schema PUBLIC

# Stage management (file uploads)
snow object stage list --stage MY_STAGE
snow object stage copy file.csv @MY_STAGE
snow object stage get @MY_STAGE/file.csv ./

# Snowpark deployment
snow snowpark build
snow snowpark deploy
snow snowpark execute procedure MY_PROC '(arg1, arg2)'
```

### Environment Variables

You can also use environment variables instead of config file:

```bash
export SNOWFLAKE_ACCOUNT="xy12345.us-east-1"
export SNOWFLAKE_USER="your_username"
export SNOWFLAKE_PASSWORD="your_password"
export SNOWFLAKE_WAREHOUSE="COMPUTE_WH"
export SNOWFLAKE_DATABASE="MY_DATABASE"
export SNOWFLAKE_SCHEMA="PUBLIC"
export SNOWFLAKE_ROLE="MY_ROLE"

# Then use CLI without --connection flag
snow sql -q "SELECT CURRENT_VERSION()"
```

### Integration with Python

The CLI and Python SDK share the same configuration:

```python
from snowflake_utils import SnowparkClient

# Uses same .env or environment variables
with SnowparkClient() as client:
    df = client.sql("SELECT CURRENT_VERSION()").collect()
    print(df)
```

### Tips

- Use `--help` with any command to see options: `snow sql --help`
- Set a default connection: `snow connection set-default dev`
- Use `-o json` for JSON output: `snow object list warehouse -o json`
- Enable debug logging: `snow --debug sql -q "SELECT 1"`

### Resources

- [Snowflake CLI Documentation](https://docs.snowflake.com/en/developer-guide/snowflake-cli/index.html)
- [Snowflake CLI GitHub](https://github.com/Snowflake-Labs/snowflake-cli)
- [Snowflake CLI Commands Reference](https://docs.snowflake.com/en/developer-guide/snowflake-cli/reference.html)
