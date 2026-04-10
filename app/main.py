from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.jobs import router as jobs_router
from app.db.session import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Job Tracker API")
app.include_router(auth_router)
app.include_router(jobs_router)


@app.get("/")
def healthcheck():
    return {"status": "ok", "service": "job-tracker API"}
