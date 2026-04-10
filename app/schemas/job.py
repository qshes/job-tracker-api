from datetime import datetime

from pydantic import BaseModel, Field

from app.models.job import JobStatus


class JobBase(BaseModel):
    company: str = Field(min_length=2, max_length=120)
    position: str = Field(min_length=2, max_length=120)
    status: JobStatus = JobStatus.saved
    salary_min: int | None = None
    salary_max: int | None = None
    source: str | None = None
    notes: str | None = None


class JobCreate(JobBase):
    pass


class JobUpdate(BaseModel):
    company: str | None = None
    position: str | None = None
    status: JobStatus | None = None
    salary_min: int | None = None
    salary_max: int | None = None
    source: str | None = None
    notes: str | None = None


class JobRead(JobBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class JobStats(BaseModel):
    total: int
    by_status: dict[str, int]
