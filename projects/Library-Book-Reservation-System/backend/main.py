from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from datetime import datetime, timedelta
from .database import get_conn, DB_PATH
from . import models
import threading, time, os

app = FastAPI(title="Library Book Reservation System")

# Serve frontend static files
frontend_dir = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount('/static', StaticFiles(directory=frontend_dir), name="static")

@app.get('/', response_class=HTMLResponse)
def index():
    return FileResponse(os.path.join(frontend_dir, "index.html"))

# -- CRUD endpoints --
@app.post('/books/', response_model=models.Book)
def add_book(payload: models.BookCreate):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO books (title, author, total_copies, available_copies) VALUES (?,?,?,?)",
                (payload.title, payload.author, payload.total_copies, payload.total_copies))
    conn.commit()
    book_id = cur.lastrowid
    row = cur.execute('SELECT * FROM books WHERE id=?', (book_id,)).fetchone()
    conn.close()
    return dict(row)

@app.get('/books/')
def list_books():
    conn = get_conn()
    rows = conn.execute('SELECT * FROM books').fetchall()
    conn.close()
    return [dict(r) for r in rows]

@app.get('/books/{book_id}')
def get_book(book_id: int):
    conn = get_conn()
    row = conn.execute('SELECT * FROM books WHERE id=?', (book_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail='Book not found')
    return dict(row)

@app.post('/books/{book_id}/reserve')
def reserve_book(book_id: int, payload: models.ReservationCreate):
    conn = get_conn()
    cur = conn.cursor()
    book = cur.execute('SELECT * FROM books WHERE id=?', (book_id,)).fetchone()
    if not book:
        conn.close()
        raise HTTPException(status_code=404, detail='Book not found')
    if book['available_copies'] <= 0:
        conn.close()
        raise HTTPException(status_code=400, detail='No copies available')
    expires_at = datetime.utcnow() + timedelta(days=7)
    cur.execute('INSERT INTO reservations (book_id, user_name, expires_at, canceled) VALUES (?,?,?,0)',
                (book_id, payload.user_name, expires_at.isoformat()))
    cur.execute('UPDATE books SET available_copies = available_copies - 1 WHERE id=?', (book_id,))
    conn.commit()
    res_id = cur.lastrowid
    row = cur.execute('SELECT * FROM reservations WHERE id=?', (res_id,)).fetchone()
    conn.close()
    return {
        'id': row['id'],
        'book_id': row['book_id'],
        'user_name': row['user_name'],
        'expires_at': row['expires_at'],
        'canceled': bool(row['canceled'])
    }

@app.delete('/reservations/{reservation_id}')
def cancel_reservation(reservation_id: int):
    conn = get_conn()
    cur = conn.cursor()
    res = cur.execute('SELECT * FROM reservations WHERE id=?', (reservation_id,)).fetchone()
    if not res:
        conn.close()
        raise HTTPException(status_code=404, detail='Reservation not found')
    if res['canceled']:
        conn.close()
        raise HTTPException(status_code=400, detail='Reservation already canceled')
    cur.execute('UPDATE reservations SET canceled=1 WHERE id=?', (reservation_id,))
    cur.execute('UPDATE books SET available_copies = available_copies + 1 WHERE id=?', (res['book_id'],))
    conn.commit()
    conn.close()
    return {'detail': 'Reservation canceled'}

# Background: expire reservations older than now and not canceled
def expire_loop(interval_seconds=60*60*24):
    """Check every `interval_seconds` and free up expired reservations."""
    from datetime import datetime
    while True:
        try:
            conn = get_conn()
            now_iso = datetime.utcnow().isoformat()
            # Find expired and not canceled reservations
            rows = conn.execute('SELECT * FROM reservations WHERE canceled=0 AND expires_at <= ?', (now_iso,)).fetchall()
            for r in rows:
                conn.execute('UPDATE reservations SET canceled=1 WHERE id=?', (r['id'],))
                conn.execute('UPDATE books SET available_copies = available_copies + 1 WHERE id=?', (r['book_id'],))
            conn.commit()
            conn.close()
        except Exception as e:
            print('Expire loop error:', e)
        # Interval from env for easier testing
        try:
            iv = int(os.environ.get('DEV_EXPIRE_INTERVAL', str(interval_seconds)))
        except:
            iv = interval_seconds
        time.sleep(iv)

# Start background thread when the app starts
@app.on_event('startup')
def startup_event():
    t = threading.Thread(target=expire_loop, daemon=True)
    t.start()
