# MySQL Database Connection Guide

This framework provides `DatabaseConnection` in `util/database_connection.py`.
It uses `mysql-connector-python` to connect to MySQL and is suitable for Python
scripts and pytest tests.

## 1. Install the framework dependencies

Open PowerShell in the project root and install the requirements:

```powershell
python -m pip install -r requirements.txt
```

Confirm that the connector imports successfully:

```powershell
python -c "import mysql.connector; print('MySQL connector is ready')"
```

Use the same Python interpreter in PyCharm that you use to install the
dependencies and run pytest.

## 2. Start MySQL and verify the login

Make sure your local MySQL server is running and listening on port `3306`.
The helper defaults are:

- Host: `localhost`
- Port: `3306`
- Username: `root`
- Password: `root`

The password is only a local-development default. If your MySQL root password
differs, configure the actual password in Step 4. Do not use a root account or
development password in production.

## 3. Choose or create a database

Every query against a regular table needs a database/schema selected. This
framework's local MySQL server currently has a `students` table in the
`tutorial_management_system` database. The table name is plural, so use
`students`, not `student`:

```sql
SELECT * FROM students;
```

If you are setting up a new schema, connect to MySQL and run a minimal example:

```sql
CREATE DATABASE selenium_test;
USE selenium_test;

CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE
);

INSERT INTO students (first_name, email)
VALUES ('Example', 'example@example.com');
```

Use the schema you selected or created in the next steps.

## 4. Configure the connection

### Option A: Set environment variables in PowerShell

These settings apply to the current PowerShell window and processes launched
from it:

```powershell
$env:MYSQL_HOST = "localhost"
$env:MYSQL_PORT = "3306"
$env:MYSQL_USER = "root"
$env:MYSQL_PASSWORD = "your_actual_password"
$env:MYSQL_DATABASE = "tutorial_management_system"
```

Replace the password and database name with values for your local setup. The
helper reads these variables when `DatabaseConnection` is created.

### Option B: Pass settings to the helper

Pass settings directly when creating the connection. For example:

```python
from util import DatabaseConnection

db = DatabaseConnection(
    host="localhost",
    port=3306,
    user="root",
    password="your_actual_password",
    database="tutorial_management_system",
)
```

Avoid committing real passwords to source control. Environment variables are
preferred when the project is shared.

## 5. Verify the connection and read rows

Create a temporary Python file in the project root, such as
`check_database.py`, with this code:

```python
from util import DatabaseConnection

with DatabaseConnection(database="tutorial_management_system") as db:
    rows = db.fetch_all("SELECT * FROM students")
    print(rows)
```

Run it from the project root:

```powershell
python check_database.py
```

For the newly created `selenium_test` schema, replace the database argument
with `database="selenium_test"`.

## 6. Use the helper in a pytest test

Create a test under `test_cases`, for example
`test_database_connection.py`:

```python
from util import DatabaseConnection


def test_students_can_be_read():
    with DatabaseConnection(database="tutorial_management_system") as db:
        rows = db.fetch_all("SELECT * FROM students")

    assert rows is not None
```

Run only this test from the project root:

```powershell
python -m pytest test_cases/test_database_connection.py -v
```

The database must be running and contain the selected schema and table for the
test to pass.

## 7. Use the query methods

- `fetch_all(sql, params)` returns all rows as dictionaries.
- `fetch_one(sql, params)` returns the first row or `None`.
- `execute(sql, params)` runs a statement; reads return rows, while successful
  insert/update/delete statements are committed and return the affected-row
  count.
- The `with` block closes the connection automatically. Failed SQL statements
  are rolled back and raised to the caller.

For values supplied by a test, use `%s` placeholders and a parameter tuple:

```python
row = db.fetch_one(
    "SELECT * FROM students WHERE email = %s",
    ("example@example.com",),
)
```

Do not build SQL by concatenating user-provided values.

## Troubleshooting

- **`No database selected`:** Pass the schema with `database=...` or set `MYSQL_DATABASE`.
- **`Table ... doesn't exist`:** Confirm the selected schema and exact table name; this setup uses `students` (plural).
- **`Can't connect to MySQL server`:** Start the MySQL service and verify host and port.
- **`Access denied`:** Verify the username/password and the account's permissions.
- **`No module named 'mysql'`:** Install `requirements.txt` using the same interpreter selected in PyCharm.
