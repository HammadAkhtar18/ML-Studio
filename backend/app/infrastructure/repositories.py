from sqlalchemy.orm import Session
from app.domain.models import Project, Dataset, Experiment, Job

class SqlRepository:
    def __init__(self, session: Session): self.session = session
    def list(self, model): return self.session.query(model).order_by(model.id.desc()).all()
    def get(self, model, identity): return self.session.get(model, identity)
    def save(self, entity):
        self.session.add(entity); self.session.commit(); self.session.refresh(entity); return entity
    def delete(self, entity): self.session.delete(entity); self.session.commit()
