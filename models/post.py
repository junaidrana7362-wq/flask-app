import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "blog.db")


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the table and add two sample posts the first time."""
    with get_conn() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS posts (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   title TEXT NOT NULL,
                   body TEXT NOT NULL
               )"""
        )
        count = conn.execute("SELECT COUNT(*) FROM posts").fetchone()[0]
        if count == 0:
            conn.execute("INSERT INTO posts (title, body) VALUES (?, ?)",
                         ("Hello Flask", "My first post."))
            conn.execute("INSERT INTO posts (title, body) VALUES (?, ?)",
                         ("MVC in Python", "Models, views, and controllers."))


def list_posts():
    with get_conn() as conn:
        return conn.execute("SELECT * FROM posts ORDER BY id DESC").fetchall()


def get_post(post_id):
    with get_conn() as conn:
        return conn.execute("SELECT * FROM posts WHERE id = ?", (post_id,)).fetchone()


def create_post(title, body):
    with get_conn() as conn:
        cur = conn.execute("INSERT INTO posts (title, body) VALUES (?, ?)", (title, body))
        return cur.lastrowid


def update_post(post_id, title, body):
    with get_conn() as conn:
        conn.execute("UPDATE posts SET title = ?, body = ? WHERE id = ?", (title, body, post_id))


def delete_post(post_id):
    with get_conn() as conn:
        conn.execute("DELETE FROM posts WHERE id = ?", (post_id,))
