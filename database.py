import sqlite3

DB_NAME = "omad_shou.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_tables():
    db = connect()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            spins INTEGER DEFAULT 20,
            points INTEGER DEFAULT 0,
            referrals INTEGER DEFAULT 0
        )
    """)

    db.commit()
    db.close()


def add_user(user_id, username):
    db = connect()
    cursor = db.cursor()

    cursor.execute(
        "INSERT OR IGNORE INTO users (user_id, username) VALUES (?, ?)",
        (user_id, username)
    )

    db.commit()
    db.close()


def use_spin(user_id):
    db = connect()
    cursor = db.cursor()

    cursor.execute(
        "UPDATE users SET spins = spins - 1 WHERE user_id = ? AND spins > 0",
        (user_id,)
    )

    success = cursor.rowcount > 0

    db.commit()
    db.close()

    return success

def set_spins(user_id, amount=20):
    db = connect()
    cursor = db.cursor()

    cursor.execute(
        "UPDATE users SET spins = ? WHERE user_id = ?",
        (amount, user_id)
    )

    db.commit()
    db.close()
