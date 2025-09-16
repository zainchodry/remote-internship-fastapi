from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.project import ProjectCreate, ProjectOut
from app.models.projects import Project
from app.utils.jwt_handler import get_current_user, require_role

router = APIRouter()


@router.post("/", response_model=ProjectOut)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db), current_user=Depends(require_role("manager","mentor"))):
    project = Project(**payload.dict(), owner_id=current_user.id)
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


@router.get("/", response_model=list[ProjectOut])
def list_projects(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return db.query(Project).order_by(Project.created_at.desc()).offset(skip).limit(limit).all()



@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).get(project_id)
    if not project:
        raise HTTPException(404, "Project not found")
    return project



@router.put("/{project_id}/close")
def close_project(project_id: int, db: Session = Depends(get_db), current_user=Depends(require_role("manager","mentor"))):
    project = db.query(Project).get(project_id)
    if not project:
        raise HTTPException(404, "Project not found")
    if project.owner_id != current_user.id and current_user.role != "manager":
        raise HTTPException(403, "Not authorized")
    project.is_open = False
    db.commit()
    return {"ok": True}

