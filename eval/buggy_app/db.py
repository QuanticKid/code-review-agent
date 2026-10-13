import sqlite3


def get_user(conn, username):
    query = f"SELECT id, name, email FROM users WHERE name = '{username}'"
    return conn.execute(query).fetchone()


def count_users(path):
    conn = sqlite3.connect(path)
    return conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]


def list_emails(conn):
    rows = conn.execute("SELECT email FROM users ORDER BY email").fetchall()
    return [row[0] for row in rows]
