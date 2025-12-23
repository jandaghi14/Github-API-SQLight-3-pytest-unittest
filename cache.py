import sqlite3
from datetime import datetime , timedelta
import json


# cache_ttl = 5
DB_Name = "database.db"

def get_connection():
    return sqlite3.connect(DB_Name)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS cache (
                   key TEXT PRIMARY KEY,
                   data TEXT NOT NULL,
                   timestamp TEXT NOT NULL
                   )
                   """)
    conn.commit()
    conn.close()
init_db()
def get_from_cache(key):
    conn = get_connection()
    cursor = conn.cursor()
    result= cursor.execute("""
                        SELECT * FROM cache WHERE key = ?
                    """,(key,)).fetchone()
    conn.commit()
    if result is None:
        return result
    timestamp = datetime.strptime(result[2], "%d/%m/%Y, %H:%M:%S")
    if datetime.now()-timestamp  > timedelta(seconds= 5):
        return "old"
    result = json.loads(result[1])
    return result

def save_to_cache(key , data):
    conn = get_connection()
    cursor = conn.cursor()
    data = json.dumps(data)
    timestamp = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
    result= cursor.execute("""
                    INSERT INTO cache (key , data , timestamp)
                           VALUES (?,?,?)
                """,(key, data, timestamp))
    conn.commit()
    conn.close()

def clear_cache():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                   DELETE FROM cache """)
    conn.commit()
    conn.close()

def update_cache(key, data):
    conn = get_connection()
    cursor = conn.cursor()
    data = json.dumps(data)
    timestamp = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
    cursor.execute("""
                           UPDATE cache SET  data = ? , timestamp = ? WHERE key = ?
                           """,(data, timestamp , key))
    conn.commit()
    conn.close()

def show_all():
    conn = get_connection()
    cursor = conn.cursor()
    result= cursor.execute("""
                        SELECT * FROM cache
                        """).fetchall()
    print(result)

show_all()