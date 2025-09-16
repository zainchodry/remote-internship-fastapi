from fastapi import FastAPI
from app.database import *
from app.routes import users, projects, applications


app = FastAPI()

Base.metadata.create_all(engine)


app.include_router(users.router)
app.include_router(projects.router, prefix="/api/v1/projects", tags=["projects"])
app.include_router(applications.router, prefix="/api/v1", tags=["applications"])


