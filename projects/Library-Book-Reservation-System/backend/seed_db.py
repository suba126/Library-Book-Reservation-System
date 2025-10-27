import sqlite3, os
from .database import DB_PATH, get_conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        total_copies INTEGER NOT NULL,
        available_copies INTEGER NOT NULL
    );
    ''')
    cur.execute('''
    CREATE TABLE IF NOT EXISTS reservations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER NOT NULL,
        user_name TEXT NOT NULL,
        expires_at TEXT NOT NULL,
        canceled INTEGER NOT NULL DEFAULT 0,
        FOREIGN KEY(book_id) REFERENCES books(id)
    );
    ''')
    conn.commit()
    conn.close()

def seed_sample():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) as c FROM books')
    c = cur.fetchone()['c']
    if c == 0:
        cur.executemany('INSERT INTO books (title, author, total_copies, available_copies) VALUES (?,?,?,?)', [
            ('Clean Code', 'Robert C. Martin', 3, 3),
            ('Introduction to Algorithms', 'Cormen et al.', 2, 2),
            ('The Pragmatic Programmer', 'Andrew Hunt', 1, 1)
        ])
        conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    seed_sample()
    print('Database initialized and sample data seeded at', DB_PATH)
