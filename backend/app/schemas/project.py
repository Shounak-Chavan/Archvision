from enum import Enum

from pydantic import BaseModel


class ProjectTypeSchema(str, Enum):
    residential = "residential"
    commercial = "commercial"
    interior = "interior"
    other = "other"


class ProjectResponse(BaseModel):
    id: int
    title: str
    slug: str
    category: ProjectTypeSchema
    location: str
    year: int
    cover_image: str
    description: str

    class Config:
        from_attributes = True