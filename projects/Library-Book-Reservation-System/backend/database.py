import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "library.db"

def get_conn():
    conn = sqlite3.connect(str(DB_PATH), detect_types=sqlite3.PARSE_DECLTYPES|sqlite3.PARSE_COLNAMES)
    conn.row_factory = sqlite3.Row
    return conn
