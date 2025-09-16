from sqlalchemy import String, Column, Integer, ForeignKey, Boolean, Enum
from sqlalchemy.orm import relationship
from app.database import Base
import enum


class RoleEnum(str, enum.Enum):
    intern = "intern"
    mentor = "mentor"
    manager = "manager"



class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key = True)
    username = Column(String, nullable = False)
    email = Column(String, nullable = False)
    password = Column(String, nullable = False)
    is_active = Column(Boolean, default=True, nullable = False)
    role = Column(Enum(RoleEnum), default=RoleEnum.intern)

    created_projects = relationship("Project", back_populates="owner")
    applications = relationship("Application", back_populates="applicant")

