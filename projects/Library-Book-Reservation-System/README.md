# Library Book Reservation System (Ready-to-run ZIP)

**What's included**
- FastAPI backend (SQLite) at `backend/`
- Simple frontend (HTML/JS) at `frontend/` served as static files
- Lightweight Python SDK in `library_sdk/` (no OpenAPI generator required)
- Unit tests using `pytest` in `tests/`
- `run_all.bat` — Windows script to create venv, install deps, seed DB and run backend
- `requirements.txt` — Python dependencies

**How to run on Windows (step-by-step)**

1. Extract the ZIP to a folder, e.g. `C:\projects\Library-Book-Reservation-System`.
2. Open PowerShell **as your normal user** (no admin required) and `cd` into the extracted folder.
3. Run the bundled script:
   ```powershell
   .\run_all.bat
   ```
   - This will:
     - create a Python virtual environment at `.venv`
     - install Python dependencies from `requirements.txt`
     - initialize the SQLite database and seed sample books
     - start the FastAPI backend on port 8000
4. Open your browser to `http://localhost:8000/` to use the frontend.
5. API docs (OpenAPI) are available at `http://localhost:8000/docs` and the raw spec at `http://localhost:8000/openapi.json`.

**Run tests**
- After step 3 (with the venv created), from PowerShell run:
  ```powershell
  .\.venv\Scripts\activate
  pip install -r requirements.txt
  pytest -q
  ```

**Notes**
- The frontend is a minimal single-page app (no npm required) to keep the ZIP runnable immediately on Windows.
- The SDK is a small Python wrapper placed in `library_sdk/` that uses `requests` to call the backend endpoints.
- Reservation expiration background task runs every 24 hours by default. For testing it runs every 60 seconds when env var `DEV_EXPIRE_INTERVAL=60` is set before launching the backend.

Enjoy — if you'd like a full React frontend or a generator-based SDK (OpenAPI Generator), tell me and I can create that as a follow-up.
