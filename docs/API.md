# API summary

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET/POST` | `/api/projects` | List or create projects |
| `GET/POST` | `/api/datasets` | List datasets or upload CSV multipart data |
| `GET` | `/api/datasets/{id}/preview` | Inspect columns, first 100 rows and null counts |
| `POST` | `/api/experiments/train` | Queue a model-training job |
| `GET` | `/api/jobs/{id}` | Get job progress/status |
| `POST` | `/api/jobs/{id}/cancel` | Request cancellation |
| `GET` | `/api/experiments` | Track experiments and metrics |
| `POST` | `/api/experiments/{id}/predict` | Predict JSON rows with a saved artifact |
| `GET` | `/api/experiments/{id}/report` | Generate a local Markdown report |

OpenAPI documentation is automatically available at `/docs` while the backend is running.
