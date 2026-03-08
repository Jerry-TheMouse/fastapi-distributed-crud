from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID


# -----------------------
# Students (Postgres)
# -----------------------
class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=3, max_length=120)


class StudentOut(BaseModel):
    id: UUID
    name: str
    email: str


# -----------------------
# Items (MongoDB)
# -----------------------
class ItemCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: Optional[str] = None
    location_found: str = Field(min_length=1, max_length=150)


class ItemOut(BaseModel):
    id: UUID
    title: str
    description: Optional[str] = None
    location_found: str


# -----------------------
# Claims (Neo4j)
# -----------------------
class ClaimCreate(BaseModel):
    student_id: UUID
    item_id: UUID


# -----------------------
# Notifications (TiDB)
# -----------------------
class NotificationCreate(BaseModel):
    message: str = Field(min_length=1, max_length=300)


class NotificationOut(BaseModel):
    id: UUID
    message: str