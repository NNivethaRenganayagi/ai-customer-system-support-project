import sqlite3
import hashlib


DB_NAME = "users.db"


# CREATE DATABASE
def init_db():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT,
            role TEXT
        )
    """)

    conn.commit()
    conn.close()


# HASH PASSWORD
def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# ADD USER
def add_user(username, password, role):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    hashed = hash_password(password)

    cursor.execute("""
        INSERT OR REPLACE INTO users
        VALUES (?, ?, ?)
    """, (username, hashed, role))

    conn.commit()
    conn.close()


# VERIFY USER
def verify_user(username, password):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    hashed = hash_password(password)

    cursor.execute("""
        SELECT role FROM users
        WHERE username=? AND password=?
    """, (username, hashed))

    result = cursor.fetchone()

    conn.close()

    return result

# CHECK IF USER EXISTS
def user_exists(username):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT username FROM users
        WHERE username=?
    """, (username,))

    result = cursor.fetchone()

    conn.close()

    return result is not None

# CREATE DEFAULT ADMIN
def create_default_admin():

    init_db()

    if not user_exists("admin"):

        add_user(
            "admin",
            "admin123",
            "admin"
        )