# repositories/user_repository.py

from database import get_connection


def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            tg_id BIGINT UNIQUE,
            tg_first_name TEXT,
            tg_last_name TEXT,
            first_name TEXT,
            last_name TEXT,
            username TEXT
        )
    """)

    conn.commit()
    cur.close()
    conn.close()


def add_user(user):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO users
        (tg_id, tg_first_name, tg_last_name, username)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (tg_id) DO NOTHING
    """, (
        user.id,
        user.first_name,
        user.last_name,
        user.username
    ))

    conn.commit()
    cur.close()
    conn.close()


def get_user(tg_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM users
        WHERE tg_id = %s
    """, (tg_id,))

    user = cur.fetchone()

    cur.close()
    conn.close()

    return user


def update_first_name(tg_id, first_name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET first_name = %s
        WHERE tg_id = %s
    """, (first_name, tg_id))

    conn.commit()
    cur.close()
    conn.close()


def update_last_name(tg_id, last_name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET last_name = %s
        WHERE tg_id = %s
    """, (last_name, tg_id))

    conn.commit()
    cur.close()
    conn.close()