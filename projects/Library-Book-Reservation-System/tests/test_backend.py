import requests, time
BASE='http://localhost:8000'

def test_list_books():
    r = requests.get(BASE + '/books/')
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_add_and_reserve_and_cancel():
    # add book
    r = requests.post(BASE + '/books/', json={'title':'Test Book','author':'T','total_copies':1})
    assert r.status_code == 200
    book = r.json()
    bid = book['id']
    # reserve
    r2 = requests.post(f'{BASE}/books/{bid}/reserve', json={'user_name':'Tester'})
    assert r2.status_code == 200
    res = r2.json()
    rid = res['id']
    # cancel
    r3 = requests.delete(f'{BASE}/reservations/{rid}')
    assert r3.status_code == 200

def test_invalid_reserve():
    r = requests.post(BASE + '/books/9999/reserve', json={'user_name':'X'})
    assert r.status_code in (400,404)
