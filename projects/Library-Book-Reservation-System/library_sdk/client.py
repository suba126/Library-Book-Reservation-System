"""Simple synchronous SDK for the Library API (uses requests)."""
import requests

class LibraryClient:
    def __init__(self, base_url='http://localhost:8000'):
        self.base = base_url.rstrip('/')
    def list_books(self):
        r = requests.get(self.base + '/books/'); r.raise_for_status(); return r.json()
    def get_book(self, book_id):
        r = requests.get(f'{self.base}/books/{book_id}'); r.raise_for_status(); return r.json()
    def add_book(self, title, author, total_copies):
        payload = {'title': title, 'author': author, 'total_copies': total_copies}
        r = requests.post(self.base + '/books/', json=payload); r.raise_for_status(); return r.json()
    def reserve_book(self, book_id, user_name):
        r = requests.post(f'{self.base}/books/{book_id}/reserve', json={'user_name': user_name}); r.raise_for_status(); return r.json()
    def cancel_reservation(self, reservation_id):
        r = requests.delete(f'{self.base}/reservations/{reservation_id}'); r.raise_for_status(); return r.json()
