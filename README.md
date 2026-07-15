# ML Studio

ML Studio is a local-first, full-stack machine learning workbench. It provides a focused workspace for creating projects, uploading CSV datasets, training models, tracking experiments, visualizing outcomes, generating reports, and serving batch predictions—without external APIs, cloud accounts, or data leaving the machine.

![License](https://img.shields.io/badge/license-MIT-violet) ![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB) ![React](https://img.shields.io/badge/React-19-61DAFB)

## Why ML Studio

Most exploratory ML work starts with disconnected notebooks, spreadsheets, and one-off scripts. ML Studio brings the essential workflow into one locally run application:

- Keep datasets, SQLite metadata, reports, and trained Joblib artifacts on your own machine.
- Create and organize ML projects.
- Upload CSV datasets through a drag-and-drop interface.
- Inspect columns, types, missing data, sample rows, and dataset metadata.
- Define repeatable data-cleaning steps with undo/redo history.
- Train classification or regression models in background jobs.
- Monitor progress, inspect experiment metrics, and retain model artifacts.
- Run predictions against saved models using JSON rows.
- Produce portable Markdown experiment reports.

## Features

| Area | Included capability |
| --- | --- |
| Project dashboard | Local project, dataset, and experiment overview with metric charting |
| Dataset explorer | CSV upload, row/column metadata, preview API, missing-value summary |
| Data preparation | Immutable cleaning-step definitions, duplicate removal, null handling, median imputation, renaming, undo/redo history |
| Feature processing | Automatic numeric median imputation and categorical one-hot encoding via scikit-learn pipelines |
| Model training | Random Forest and Gradient Boosting training for classification/regression |
| Experiment tracking | Parameters, target, algorithm, status, metrics, timestamps, and artifact locations |
| Job management | Background execution, progress polling, errors, and cancellation endpoint |
| Evaluation | Accuracy/F1 for classification; MAE/R² for regression |
| Prediction | Saved Joblib model inference from JSON records |
| Reporting | Local Markdown experiment report generation |
| Interface | Responsive React UI, glassmorphism styling, light/dark theme, keyboard shortcut affordance |

## Technology

### Frontend

- React 19 + TypeScript + Vite
- Tailwind CSS
- React Router
- TanStack Query
- Zustand
- React Hook Form
- Recharts
- Framer Motion-ready architecture

### Backend and ML

- Python 3.11+ (target: 3.13)
- FastAPI and Pydantic
- SQLAlchemy 2 + SQLite
- Pandas, NumPy, scikit-learn, Joblib
- Extension-ready dependencies for XGBoost and LightGBM

## Architecture

The application follows Clean Architecture boundaries:

```text
React feature modules
        │
        ▼
FastAPI routes ──► application services ──► repository adapter ──► SQLite
        │                    │
        │                    └────────────► ML pipeline ──► local artifacts
        ▼
in-process background job manager
```

- `backend/app/api`: HTTP routes and request validation.
- `backend/app/application`: project, dataset, job, reporting, and training use cases.
- `backend/app/domain`: SQLAlchemy domain entities.
- `backend/app/infrastructure`: repository adapters.
- `backend/app/ml`: preprocessing and model training components.
- `frontend/src/features`: independently composed screen-level features.
- `frontend/src/components`, `lib`, and `stores`: shared presentation, API, and UI state.

More detail: [System architecture](docs/ARCHITECTURE.md) and [API reference](docs/API.md).

## Quick start

### Prerequisites

- Node.js 20+
- Python 3.11+ (3.13 recommended)
- Optional: Docker Desktop

### Run with Docker

```bash
docker compose up --build
```

Then open:

- Application: `http://localhost:5173`
- OpenAPI docs: `http://localhost:8000/docs`

### Run locally

Start the API:

```powershell
cd backend
py -3.11 -m pip install fastapi "uvicorn[standard]" sqlalchemy pydantic-settings python-multipart pandas numpy scikit-learn joblib
py -3.11 -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In a second terminal, start the frontend:

```powershell
cd frontend
npm install
npm run dev -- --host 127.0.0.1 --port 5173
```

## Typical workflow

1. Create a project in **Settings**.
2. Upload a CSV in **Datasets**.
3. Inspect its available columns.
4. Go to **Train model**, select the project/dataset, and enter the target column.
5. Start a training job and monitor its progress.
6. Review metrics under **Experiments**.
7. Use **Predictions** to submit compatible JSON records to a completed model.

## API overview

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET`, `POST` | `/api/projects` | List or create projects |
| `GET`, `POST` | `/api/datasets` | List datasets or upload a CSV |
| `GET` | `/api/datasets/{id}/preview` | Return sample rows, types, and missing counts |
| `POST` | `/api/experiments/train` | Queue model training |
| `GET` | `/api/jobs/{id}` | Check job status and progress |
| `POST` | `/api/jobs/{id}/cancel` | Cancel queued/running work |
| `GET` | `/api/experiments` | List experiments and metrics |
| `POST` | `/api/experiments/{id}/predict` | Run JSON record predictions |
| `GET` | `/api/experiments/{id}/report` | Generate a Markdown report |

## Testing and validation

```powershell
# Frontend
cd frontend
npm run build
npm run test

# Backend
cd backend
py -3.11 -m pip install -e ".[dev]"
py -3.11 -m pytest -q
```

## Local data and privacy

ML Studio makes no network calls at runtime. It stores files under `backend/data` when run from the backend directory:

- `mlstudio.db`: SQLite project/dataset/experiment/job metadata.
- `uploads/`: uploaded CSV files.
- `models/`: serialized Joblib pipelines.
- `reports/`: generated Markdown reports.

Do not commit this directory; it is excluded by `.gitignore`.

## Roadmap

- Full visual pipeline editor with persisted step history
- Cross-validated hyperparameter tuning controls
- XGBoost and LightGBM model selectors
- Dataset visual profiling and additional charts
- Exportable HTML/PDF reports
- Process-backed job queue for multi-process durability

## Contributing

Issues and pull requests are welcome. Please keep changes local-first, add or update tests, and preserve the route → service → repository architecture.

## License

MIT. Add a `LICENSE` file before distributing the project publicly.
