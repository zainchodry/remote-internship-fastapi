from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, BackgroundTasks
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.application import Application
from app.models.projects import Project
from app.utils.jwt_handler import get_current_user
from app.utils.storage import save_file
from app.config import settings
from app.utils.email import send_application_notification

router = APIRouter(prefix="/applications", tags=["Applications"])


# ✅ Apply for a project
@router.post("/apply/{project_id}")
def apply_for_project(
    project_id: int,
    cover_letter: str | None = None,
    resume: UploadFile | None = File(None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    bg: BackgroundTasks = None
):
    project = db.get(Project, project_id)
    if not project or not project.is_open:
        raise HTTPException(status_code=404, detail="Project not open for applications")

    existing = db.query(Application).filter_by(
        project_id=project_id, applicant_id=current_user.id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="You have already applied")

    resume_path = None
    if resume:
        resume_path = save_file(resume, settings.FILE_UPLOAD_DIR)

    app = Application(
        project_id=project_id,
        applicant_id=current_user.id,
        cover_letter=cover_letter,
        resume_path=resume_path,
        status="pending"
    )
    db.add(app)
    db.commit()
    db.refresh(app)

    # Send notification to project owner
    if bg:
        bg.add_task(send_application_notification, project.owner_id, current_user.email, project.title)

    return {
        "message": "Application submitted successfully",
        "application": {
            "id": app.id,
            "status": app.status,
            "cover_letter": app.cover_letter,
            "resume": app.resume_path
        }
    }


# ✅ Get all applications for a project (owner only)
@router.get("/project/{project_id}")
def list_applications(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    project = db.get(Project, project_id)
    if not project or project.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view applications")

    apps = db.query(Application).filter_by(project_id=project_id).all()
    return {"applications": apps}


# ✅ Approve/Reject an application (owner only)
@router.put("/{application_id}/status")
def update_application_status(application_id: int, status: str, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    app = db.get(Application, application_id)
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")

    project = db.get(Project, app.project_id)
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    if status not in ["approved", "rejected"]:
        raise HTTPException(status_code=400, detail="Invalid status")

    app.status = status
    db.commit()
    db.refresh(app)
    return {"message": f"Application {status}", "application": app}


# ✅ View your own applications
@router.get("/me")
def my_applications(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    apps = db.query(Application).filter_by(applicant_id=current_user.id).all()
    return {"applications": apps}
