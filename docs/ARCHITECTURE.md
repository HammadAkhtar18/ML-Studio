# System Architecture

ML Studio is a local-only monorepo. The browser consumes a FastAPI JSON API; uploaded files and SQLite data remain on the host machine.

```mermaid
flowchart LR
  UI[React feature modules] --> API[FastAPI routes]
  API --> SVC[Application services]
  SVC --> REPO[Repository ports/adapters]
  SVC --> ML[ML pipeline]
  REPO --> DB[(SQLite)]
  ML --> FS[(Local artifacts)]
  JOB[Job manager] --> ML
```

## Backend layers

- `api`: transport validation and HTTP concerns only.
- `application`: use cases and orchestration.
- `domain`: entities/value types and interfaces.
- `infrastructure`: SQLAlchemy persistence and filesystem storage.
- `ml`: deterministic preprocessing, training, evaluation and reporting.

Long operations run in an in-process background worker abstraction. It is intentionally replaceable with a process-backed queue later. Each job exposes status, progress, errors, and cancellation.

## Security and operations

Uploads are size-limited, extension-allowlisted and stored with generated names. CORS is local development-only by default. All paths are rooted beneath `DATA_DIR`; no remote calls are used.
