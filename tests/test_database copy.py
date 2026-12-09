import psycopg2
import pytest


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
    yield connection
    connection.close()


def test_users_count(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM users;")
        count = cur.fetchone()[0]

    assert count == 3


def test_alex_expenses(conn):
    with conn.cursor() as cur:
        cur.execute(
            "SELECT id, category, amount FROM expenses WHERE user_id = 1;"
        )
        rows = cur.fetchall()

        cur.execute(
            "SELECT SUM(amount) FROM expenses WHERE user_id = 1;"
        )
        total = cur.fetchone()[0]

    assert len(rows) == 3
    assert total == 55.00


def test_expense_categories(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT DISTINCT category FROM expenses;")
        categories = [row[0] for row in cur.fetchall()]

    assert "food" in categories
    assert "transport" in categories
    assert "games" in categories


def test_users_with_total_expenses(conn):
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT users.name, SUM(expenses.amount) AS total
            FROM users
            JOIN expenses ON expenses.user_id = users.id
            GROUP BY users.id, users.name;
            """
        )
        rows = cur.fetchall()

    totals = {name: float(total) for name, total in rows}

    assert "Alex" in totals
    assert totals["Alex"] == 55.00