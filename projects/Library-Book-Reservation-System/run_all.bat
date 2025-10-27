@echo off
        REM Run this from the folder where this file is located.
        SETLOCAL ENABLEDELAYEDEXPANSION

        if exist .venv (
          echo Virtualenv already exists. Activating...
        ) else (
          echo Creating virtual environment...
          python -m venv .venv
        )

        echo Activating virtual environment...
        call .venv\Scripts\activate

        echo Installing dependencies...
        pip install --upgrade pip
        pip install -r requirements.txt

        echo Initializing database and seeding sample data...
        REM Run the backend seeder which will create the SQLite DB if missing
        python -m backend.seed_db

        echo Starting FastAPI backend on http://localhost:8000/
        REM If you'd like to run in background, open another shell and run the uvicorn command there.
        uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
