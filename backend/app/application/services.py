from pathlib import Path
from uuid import uuid4
from concurrent.futures import ThreadPoolExecutor
import pandas as pd, joblib
from sqlalchemy.orm import Session
from app.core.config import settings
from app.domain.models import Dataset, Experiment, Job
from app.infrastructure.repositories import SqlRepository
from app.ml.pipeline import train_csv

executor = ThreadPoolExecutor(max_workers=2)
class StudioService:
    def __init__(self, db: Session): self.db=db; self.repo=SqlRepository(db)
    def upload_dataset(self, file, project_id):
        if not file.filename or not file.filename.lower().endswith(".csv"): raise ValueError("Only CSV files are supported")
        path = settings.data_dir / "uploads" / f"{uuid4()}_{Path(file.filename).name}"; path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("wb") as out: out.write(file.file.read())
        frame = pd.read_csv(path, nrows=10000)
        return self.repo.save(Dataset(project_id=project_id, name=file.filename, path=str(path), rows=len(pd.read_csv(path)), columns=frame.columns.tolist()))
    def preview(self, dataset_id):
        dataset=self.repo.get(Dataset,dataset_id)
        if not dataset: raise LookupError("Dataset not found")
        df=pd.read_csv(dataset.path)
        return {"columns": dataset.columns, "rows": df.head(100).where(pd.notnull(df), None).to_dict("records"), "summary": {c: {"missing": int(df[c].isna().sum()), "dtype": str(df[c].dtype)} for c in df.columns}}
    def start_training(self, payload):
        exp=self.repo.save(Experiment(**payload.model_dump(), status="queued")); job=self.repo.save(Job(id=str(uuid4()),kind="training",status="queued"))
        executor.submit(self._train, job.id, exp.id); return job
    def _train(self, job_id, exp_id):
        from app.core.database import SessionLocal
        db=SessionLocal(); repo=SqlRepository(db)
        try:
            job=repo.get(Job,job_id); exp=repo.get(Experiment,exp_id); job.status="running"; job.progress=.1; job.message="Preparing data"; repo.save(job)
            dataset=repo.get(Dataset,exp.dataset_id); artifact=settings.data_dir/"models"/f"experiment_{exp.id}.joblib"
            job.progress=.3; job.message="Training model"; repo.save(job)
            metrics=train_csv(dataset.path,exp.target,exp.algorithm,exp.parameters,artifact)
            exp.metrics=metrics; exp.status="completed"; exp.artifact_path=str(artifact); repo.save(exp)
            job.status="completed"; job.progress=1; job.message="Complete"; repo.save(job)
        except Exception as exc:
            job=repo.get(Job,job_id); job.status="failed"; job.error=str(exc); job.message="Failed"; repo.save(job)
            exp=repo.get(Experiment,exp_id)
            if exp: exp.status="failed"; repo.save(exp)
        finally: db.close()
    def predict(self, experiment_id, rows):
        exp=self.repo.get(Experiment,experiment_id)
        if not exp or not exp.artifact_path: raise LookupError("Trained model not found")
        return joblib.load(exp.artifact_path).predict(pd.DataFrame(rows)).tolist()
    def cancel_job(self, job_id):
        job=self.repo.get(Job,job_id)
        if not job: raise LookupError("Job not found")
        if job.status in {"queued", "running"}:
            job.status="cancelled"; job.message="Cancelled by user"; self.repo.save(job)
        return job
