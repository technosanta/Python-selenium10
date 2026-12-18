import os

import mysql.connector


class DatabaseConnection:
    """Manage a MySQL connection for scripts and pytest tests.

    Connection settings can be supplied as arguments or through MYSQL_* environment
    variables. Defaults are intended only for a local development database.
    """

    def __init__(
        self,
        host=None,
        port=None,
        user=None,
        password=None,
        database=None,
        **connection_options,
    ):
        self.config = {
            "host": host or os.getenv("MYSQL_HOST", "localhost"),
            "port": int(port or os.getenv("MYSQL_PORT", "3306")),
            "user": user or os.getenv("MYSQL_USER", "root"),
            "password": password if password is not None else os.getenv("MYSQL_PASSWORD", "root"),
            **connection_options,
        }
        database = database or os.getenv("MYSQL_DATABASE")
        if database:
            self.config["database"] = database

        self.connection = None

    def connect(self):
        """Open and return the MySQL connection."""
        if self.connection is None or not self.connection.is_connected():
            self.connection = mysql.connector.connect(**self.config)
        return self.connection

    def execute(self, query, params=None):
        """Execute SQL; return row dictionaries for reads or affected rows for writes."""
        connection = self.connect()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            if cursor.with_rows:
                return cursor.fetchall()

            connection.commit()
            return cursor.rowcount
        except mysql.connector.Error:
            connection.rollback()
            raise
        finally:
            cursor.close()

    def fetch_one(self, query, params=None):
        """Return the first result row, or None when no rows match."""
        rows = self.execute(query, params)
        return rows[0] if rows else None

    def fetch_all(self, query, params=None):
        """Return all result rows as dictionaries."""
        return self.execute(query, params)
    def delete_value(self, query, params=None):
        """Delete a record from the database and return the number of affected rows."""
        return self.execute(query, params)

    def close(self):
        """Close the connection if it is open."""
        if self.connection is not None and self.connection.is_connected():
            self.connection.close()
        self.connection = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exception_type, exception, traceback):
        if exception_type is not None and self.connection is not None:
            self.connection.rollback()
        self.close()
