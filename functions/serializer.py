import json
import sqlite3

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def save_upload(filename, filepath, user_id):
    conn = get_db_connection()
    conn.execute("INSERT INTO uploads (filename, filepath, user_id) VALUES (?, ?, ?)", (filename, filepath, user_id))
    conn.commit()
    conn.close()
