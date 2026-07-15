from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import schema, service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hệ thống Quản lý Lớp học - MySQL")

@app.post("/classrooms", status_code=status.HTTP_201_CREATED)
def api_create_classroom(data: schema.ClassroomCreate, db: Session = Depends(get_db)):
    return service.create_classroom(db, data)

@app.post("/students", response_model=schema.StudentResponse, status_code=status.HTTP_201_CREATED)
def api_create_student(data: schema.StudentCreate, db: Session = Depends(get_db)):
    return service.create_student(db, data)

@app.get("/classrooms/{classroom_id}", response_model=schema.ClassroomDetailResponse)
def api_get_classroom_detail(classroom_id: int, db: Session = Depends(get_db)):
    return service.get_classroom_detail(db, classroom_id)

@app.put("/students/{student_id}/transfer", response_model=schema.StudentResponse)
def api_transfer_student(student_id: int, data: schema.TransferClassRequest, db: Session = Depends(get_db)):
    return service.transfer_student(db, student_id, data)