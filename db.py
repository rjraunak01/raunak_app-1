import sqlite3

def init_db():
    conn = sqlite3.connect("carnivale_pro.db", check_same_thread=False)
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS branches(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )""")
    
    c.execute("""CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT,
        branch TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS guests(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        mobile TEXT,
        branch TEXT,
        staff TEXT,
        date TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        feedback_id TEXT,
        guest_id INTEGER,
        food INTEGER,
        service INTEGER,
        behaviour INTEGER,
        ambience INTEGER,
        cleanliness INTEGER,
        comment TEXT,
        date TEXT
    )""")
    
    conn.commit()
    return conn, c

def get_connection():
    return init_db()