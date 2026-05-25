from pydantic import BaseModel, EmailStr

from app.schemas.project import ProjectTypeSchema


class LeadCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str | None = None
    project_type: ProjectTypeSchema
    message: str
    website: str | None = None


class LeadResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str | None
    project_type: ProjectTypeSchema
    message: str
    contacted: bool

    class Config:
        from_attributes = True