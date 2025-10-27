async function fetchBooks(){
  const res = await fetch('/books/');
  const books = await res.json();
  const el = document.getElementById('books');
  if(books.length===0){ el.innerHTML = '<p>No books</p>'; return; }
  let html = '<table><tr><th>ID</th><th>Title</th><th>Author</th><th>Available</th></tr>';
  for(const b of books){
    html += `<tr><td>${b.id}</td><td>${b.title}</td><td>${b.author}</td><td>${b.available_copies}/${b.total_copies}</td></tr>`;
  }
  html += '</table>';
  el.innerHTML = html;
}

document.getElementById('reserveForm').addEventListener('submit', async (e)=>{
  e.preventDefault();
  const bookId = document.getElementById('bookId').value;
  const userName = document.getElementById('userName').value;
  const res = await fetch(`/books/${bookId}/reserve`, {
    method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({user_name:userName})
  });
  const out = document.getElementById('reserveResult');
  if(res.ok){ const data = await res.json(); out.innerText = 'Reserved! ID: '+data.id+' Expires: '+data.expires_at; fetchBooks(); }
  else { const err = await res.json(); out.innerText = 'Error: '+(err.detail||JSON.stringify(err)); }
});

document.getElementById('cancelForm').addEventListener('submit', async (e)=>{
  e.preventDefault();
  const resId = document.getElementById('resId').value;
  const res = await fetch(`/reservations/${resId}`, { method: 'DELETE' });
  const out = document.getElementById('cancelResult');
  if(res.ok){ out.innerText = 'Canceled'; fetchBooks(); }
  else { const err = await res.json(); out.innerText = 'Error: '+(err.detail||JSON.stringify(err)); }
});

fetchBooks();
