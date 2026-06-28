import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("banglasenti.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            result TEXT NOT NULL,
            confidence REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def save_prediction(text, result, confidence):
    conn = sqlite3.connect("banglasenti.db")
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO predictions (text, result, confidence, timestamp)
        VALUES (?, ?, ?, ?)
    ''', (text, result, confidence, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def get_all_predictions():
    conn = sqlite3.connect("banglasenti.db")
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM predictions ORDER BY id DESC')
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_stats():
    conn = sqlite3.connect("banglasenti.db")
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM predictions')
    total = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM predictions WHERE result="Hate Speech"')
    hate = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM predictions WHERE result="Normal"')
    normal = cursor.fetchone()[0]
    conn.close()
    return {"total": total, "hate": hate, "normal": normal}