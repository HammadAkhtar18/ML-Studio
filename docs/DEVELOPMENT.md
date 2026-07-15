# Development

Requirements: Python 3.11+ (the project targets 3.13) and Node 20+.

```powershell
cd backend; python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -e ".[dev]"; uvicorn app.main:app --reload
cd frontend; npm install; npm run dev
```

Run backend tests with `pytest`; run client checks with `npm run lint` and `npm run build`.
