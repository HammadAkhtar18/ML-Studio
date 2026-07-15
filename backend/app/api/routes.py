from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session
from app.core.database import get_session
from app.domain.models import Project, Dataset, Experiment, Job
from app.infrastructure.repositories import SqlRepository
from app.application.services import StudioService
from app.application.reporting import save_report
from app.core.config import settings
from app.schemas import *
router=APIRouter(prefix="/api")
def repo(db=Depends(get_session)): return SqlRepository(db)
@router.get("/health")
def health(): return {"status":"ok"}
@router.get("/projects",response_model=list[ProjectOut])
def projects(r=Depends(repo)): return r.list(Project)
@router.post("/projects",response_model=ProjectOut,status_code=201)
def create_project(body:ProjectCreate,r=Depends(repo)): return r.save(Project(**body.model_dump()))
@router.get("/datasets",response_model=list[DatasetOut])
def datasets(r=Depends(repo)): return r.list(Dataset)
@router.post("/datasets",response_model=DatasetOut,status_code=201)
def upload(file:UploadFile=File(...),project_id:int|None=Form(None),db:Session=Depends(get_session)):
    try:return StudioService(db).upload_dataset(file,project_id)
    except ValueError as e: raise HTTPException(400,str(e))
@router.get("/datasets/{dataset_id}/preview")
def preview(dataset_id:int,db:Session=Depends(get_session)):
    try:return StudioService(db).preview(dataset_id)
    except LookupError as e: raise HTTPException(404,str(e))
@router.get("/experiments",response_model=list[ExperimentOut])
def experiments(r=Depends(repo)): return r.list(Experiment)
@router.post("/experiments/train",response_model=JobOut,status_code=202)
def train(body:TrainRequest,db:Session=Depends(get_session)): return StudioService(db).start_training(body)
@router.get("/jobs/{job_id}",response_model=JobOut)
def job(job_id:str,r=Depends(repo)):
    item=r.get(Job,job_id)
    if not item: raise HTTPException(404,"Job not found")
    return item
@router.post("/jobs/{job_id}/cancel",response_model=JobOut)
def cancel(job_id:str,db:Session=Depends(get_session)):
    try:return StudioService(db).cancel_job(job_id)
    except LookupError as e: raise HTTPException(404,str(e))
@router.get("/experiments/{experiment_id}/report")
def report(experiment_id:int,r=Depends(repo)):
    exp=r.get(Experiment,experiment_id)
    if not exp: raise HTTPException(404,"Experiment not found")
    return {"content":save_report(exp,settings.data_dir/"reports").read_text(encoding="utf-8")}
@router.post("/experiments/{experiment_id}/predict")
def predict(experiment_id:int,body:PredictRequest,db:Session=Depends(get_session)):
    try:return {"predictions":StudioService(db).predict(experiment_id,body.rows)}
    except LookupError as e: raise HTTPException(404,str(e))
