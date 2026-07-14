import sqlite3
from datetime import datetime

DB_NAME = "database/security.db"


def connect_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            scan_date TEXT NOT NULL,
            total INTEGER DEFAULT 0,
            high INTEGER DEFAULT 0,
            medium INTEGER DEFAULT 0,
            low INTEGER DEFAULT 0,
            info INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


def save_scan(url, high, medium, low, info):
    total = high + medium + low + info

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO scans
        (
            url,
            scan_date,
            total,
            high,
            medium,
            low,
            info
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        url,
        datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        total,
        high,
        medium,
        low,
        info
    ))

    conn.commit()
    conn.close()


def get_history():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM scans
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows