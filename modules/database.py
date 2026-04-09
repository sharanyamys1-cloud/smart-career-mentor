import sqlite3

def create_table():
    conn = sqlite3.connect("career_history.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            interest TEXT,
            skills TEXT,
            recommended_career TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_to_db(name, interest, skills, recommended_career):
    conn = sqlite3.connect("career_history.db")
    c = conn.cursor()
    c.execute('''
        INSERT INTO history (name, interest, skills, recommended_career)
        VALUES (?, ?, ?, ?)
    ''', (name, interest, skills, recommended_career))
    conn.commit()
    conn.close()