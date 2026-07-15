from datetime import datetime
from pydantic import BaseModel, Field
class ProjectCreate(BaseModel): name: str = Field(min_length=1, max_length=120); description: str = ""
class ProjectOut(ProjectCreate): id: int; created_at: datetime
    
class DatasetOut(BaseModel): id: int; project_id: int | None; name: str; rows: int; columns: list[str]; created_at: datetime
class TrainRequest(BaseModel): project_id: int; dataset_id: int; name: str; target: str; algorithm: str = "random_forest"; parameters: dict = {}
class ExperimentOut(BaseModel): id:int; project_id:int; dataset_id:int; name:str; algorithm:str; target:str; status:str; metrics:dict; parameters:dict; artifact_path:str|None; created_at:datetime
class PredictRequest(BaseModel): rows: list[dict]
class JobOut(BaseModel): id:str; kind:str; status:str; progress:float; message:str; error:str|None
