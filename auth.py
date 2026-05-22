import sqlite3
import hashlib
import os

DB_NAME = "users.db"


# =====================================================
# DATABASE INIT
# =====================================================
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


# =====================================================
# HASH PASSWORD
# =====================================================
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# =====================================================
# ADD / UPDATE USER
# =====================================================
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


# =====================================================
# VERIFY USER LOGIN
# =====================================================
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


# =====================================================
# CHECK USER EXISTS
# =====================================================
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


# =====================================================
# DEFAULT ADMIN (NOW FROM ENV)
# =====================================================
def create_default_admin():
    init_db()

    admin_username = os.getenv("ADMIN_USERNAME", "admin")
    admin_password = os.getenv("ADMIN_PASSWORD", "admin123")

    if not user_exists(admin_username):
        add_user(
            admin_username,
            admin_password,
            "admin"
        )