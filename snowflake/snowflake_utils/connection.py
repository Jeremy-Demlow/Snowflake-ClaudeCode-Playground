"""
Snowflake Snowpark Connection Module

This module provides utilities for connecting to Snowflake using Snowpark,
Snowflake's modern Python API for data processing and application development.
"""

import os
import toml
from typing import Optional, Dict, Any
from pathlib import Path

from snowflake.snowpark import Session
from snowflake.snowpark.exceptions import SnowparkSessionException
from dotenv import load_dotenv


class SnowparkClient:
    """
    A client for managing Snowflake Snowpark sessions.

    This class handles session management, credential loading from environment
    variables, and provides a clean interface for working with Snowpark.

    Attributes:
        session: Active Snowpark Session object
    """

    def __init__(self, connection_name: Optional[str] = None, env_file: Optional[str] = None):
        """
        Initialize the Snowpark client.

        Args:
            connection_name: Optional Snowflake CLI connection name to use
            env_file: Optional path to .env file. If not provided, will look for
                     .env in the current directory.
        """
        self.session: Optional[Session] = None
        self.connection_name = connection_name
        self._load_env(env_file)

    def _load_env(self, env_file: Optional[str] = None):
        """Load environment variables from .env file."""
        if env_file:
            load_dotenv(env_file)
        else:
            load_dotenv()

    def _load_cli_connection(self, connection_name: str) -> Dict[str, Any]:
        """
        Load connection parameters from Snowflake CLI config.

        Args:
            connection_name: Name of the connection in ~/.snowflake/config.toml

        Returns:
            Dictionary of connection parameters

        Raises:
            ValueError: If connection not found
        """
        config_path = Path.home() / ".snowflake" / "config.toml"
        if not config_path.exists():
            raise ValueError(f"Snowflake CLI config not found at {config_path}")

        config = toml.load(config_path)
        connections = config.get("connections", {})

        if connection_name not in connections:
            available = list(connections.keys())
            raise ValueError(
                f"Connection '{connection_name}' not found. "
                f"Available: {', '.join(available[:5])}..."
            )

        conn = connections[connection_name]
        return {
            "account": conn.get("account"),
            "user": conn.get("user"),
            "password": conn.get("password"),
            "warehouse": conn.get("warehouse"),
            "database": conn.get("database"),
            "schema": conn.get("schema"),
            "role": conn.get("role"),
        }

    def _build_connection_params(self, **kwargs) -> Dict[str, Any]:
        """
        Build connection parameters from environment variables and kwargs.

        Args:
            **kwargs: Optional parameters to override environment variables

        Returns:
            Dictionary of connection parameters

        Raises:
            ValueError: If required credentials are missing
        """
        # Load from CLI config if connection name provided
        if self.connection_name:
            conn_params = self._load_cli_connection(self.connection_name)
        else:
            # Build connection parameters from environment
            conn_params = {
                "account": os.getenv("SNOWFLAKE_ACCOUNT"),
                "user": os.getenv("SNOWFLAKE_USER"),
                "password": os.getenv("SNOWFLAKE_PASSWORD"),
                "warehouse": os.getenv("SNOWFLAKE_WAREHOUSE"),
                "database": os.getenv("SNOWFLAKE_DATABASE"),
                "schema": os.getenv("SNOWFLAKE_SCHEMA"),
                "role": os.getenv("SNOWFLAKE_ROLE"),
            }

        # Handle key-pair authentication if configured
        private_key_path = os.getenv("SNOWFLAKE_PRIVATE_KEY_PATH")
        if private_key_path:
            conn_params["private_key_path"] = private_key_path
            passphrase = os.getenv("SNOWFLAKE_PRIVATE_KEY_PASSPHRASE")
            if passphrase:
                conn_params["private_key_passphrase"] = passphrase
            # Remove password if using key-pair auth
            conn_params.pop("password", None)

        # Override with any provided kwargs
        conn_params.update(kwargs)

        # Remove None values
        conn_params = {k: v for k, v in conn_params.items() if v is not None}

        # Validate required parameters
        required = ["account", "user", "warehouse"]
        missing = [k for k in required if k not in conn_params]
        if missing:
            raise ValueError(f"Missing required parameters: {', '.join(missing)}")

        return conn_params

    def connect(self, **kwargs) -> Session:
        """
        Establish a Snowpark session.

        Uses environment variables for credentials by default, but can be
        overridden with kwargs.

        Args:
            **kwargs: Optional connection parameters to override environment variables

        Returns:
            Snowpark Session object

        Raises:
            ValueError: If required credentials are missing
            SnowparkSessionException: If session creation fails
        """
        conn_params = self._build_connection_params(**kwargs)

        try:
            self.session = Session.builder.configs(conn_params).create()

            print(f"✓ Connected to Snowflake account: {conn_params['account']}")
            if 'warehouse' in conn_params:
                print(f"✓ Using warehouse: {conn_params['warehouse']}")
            if 'database' in conn_params:
                schema = conn_params.get('schema', 'PUBLIC')
                print(f"✓ Using database: {conn_params['database']}.{schema}")

            return self.session

        except SnowparkSessionException as e:
            raise SnowparkSessionException(f"Failed to create Snowpark session: {e}")

    def close(self):
        """Close the Snowpark session."""
        if self.session:
            self.session.close()
            print("✓ Snowpark session closed")
            self.session = None

    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()

    @property
    def sql(self):
        """
        Shortcut to session.sql() for running SQL queries.

        Returns:
            session.sql method

        Raises:
            RuntimeError: If not connected
        """
        if not self.session:
            raise RuntimeError("Not connected. Call connect() first.")
        return self.session.sql

    @property
    def table(self):
        """
        Shortcut to session.table() for accessing tables as DataFrames.

        Returns:
            session.table method

        Raises:
            RuntimeError: If not connected
        """
        if not self.session:
            raise RuntimeError("Not connected. Call connect() first.")
        return self.session.table


# Convenience function for quick connections
def get_session(**kwargs) -> Session:
    """
    Quick function to get a Snowpark session.

    Args:
        **kwargs: Connection parameters (overrides environment variables)

    Returns:
        Snowpark Session object
    """
    client = SnowparkClient()
    return client.connect(**kwargs)


if __name__ == "__main__":
    # Example usage
    print("Snowflake Snowpark Connection Module")
    print("=" * 50)
    print("\nTo use this module:")
    print("1. Copy .env.example to .env")
    print("2. Fill in your Snowflake credentials")
    print("3. Import and use:\n")
    print("   from snowflake_utils import SnowparkClient")
    print("   ")
    print("   with SnowparkClient() as client:")
    print("       df = client.sql('SELECT CURRENT_VERSION()').collect()")
    print("       print(df)")
