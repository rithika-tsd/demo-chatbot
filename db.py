import psycopg2
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

# Database connection
def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

# Initialize database and create table if not exists
def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id SERIAL PRIMARY KEY,
            role TEXT,
            message TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

# Save chat message
def save_message(role, message):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO chats (role, message, timestamp) VALUES (%s, %s, %s)",
        (role, message, datetime.now())
    )
    conn.commit()
    cur.close()
    conn.close()

# Load chat history
def load_history():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT role, message FROM chats ORDER BY id ASC")
    chats = cur.fetchall()
    cur.close()
    conn.close()
    return chats
