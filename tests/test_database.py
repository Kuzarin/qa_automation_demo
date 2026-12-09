import psycopg2
import pytest
from psycopg2 import errors


DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "postgres",
    "user": "postgres",
    "password": "secret",
}


@pytest.fixture(scope="module")
def conn():
    connection = psycopg2.connect(**DB_CONFIG)
    connection.autocommit = False
    yield connection
    connection.close()


def test_cannot_add_expense_for_missing_user(conn):
    with pytest.raises(errors.ForeignKeyViolation):
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO expenses (user_id, category, amount) "
                "VALUES (%s, %s, %s);",
                (999, "food", 20.00),
            )
    conn.rollback()


def test_cannot_add_user_with_null_name(conn):
    with pytest.raises(errors.NotNullViolation):
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO users (name) VALUES (%s);",
                (None,),
            )
    conn.rollback()


def test_cannot_add_expense_without_category(conn):
    with pytest.raises(errors.NotNullViolation):
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO expenses (user_id, category, amount) "
                "VALUES (%s, %s, %s);",
                (1, None, 20.00),
            )
    conn.rollback()