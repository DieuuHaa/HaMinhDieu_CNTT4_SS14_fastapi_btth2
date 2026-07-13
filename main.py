from fastapi import FastAPI
from app.database import engine
from app.models import student as models
from app.routers import student as student_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API")

app.include_router(student_router.router)

@app.get("/")
def root():
    return {"message": "Chào mừng đến với hệ thống quản lý sinh viên!"}