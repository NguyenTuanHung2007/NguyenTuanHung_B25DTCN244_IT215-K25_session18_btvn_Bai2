from sqlalchemy.orm import Session
from fastapi import HTTPException, status
import model, schema

def create_classroom(db: Session, data: schema.ClassroomCreate):
    new_class = model.Classroom(**data.model_dump())
    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    return new_class

def create_student(db: Session, data: schema.StudentCreate):
    classroom = db.query(model.Classroom).filter(model.Classroom.id == data.classroom_id).first()
    if not classroom:
        raise HTTPException(status_code=404, detail="Lớp học không tồn tại")
    
    if classroom.status != "OPEN":
        raise HTTPException(status_code=400, detail="Không thể thêm sinh viên vào lớp đã đóng")
        
    current_count = db.query(model.Student).filter(model.Student.classroom_id == data.classroom_id).count()
    if current_count >= classroom.capacity:
        raise HTTPException(status_code=400, detail="Lớp học đã đủ sinh viên")
        
    new_student = model.Student(**data.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def get_classroom_detail(db: Session, classroom_id: int):
    classroom = db.query(model.Classroom).filter(model.Classroom.id == classroom_id).first()
    if not classroom:
        raise HTTPException(status_code=404, detail="Lớp học không tồn tại")
    return classroom

def transfer_student(db: Session, student_id: int, data: schema.TransferClassRequest):
    student = db.query(model.Student).filter(model.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")

    target_classroom = db.query(model.Classroom).filter(model.Classroom.id == data.new_classroom_id).first()
    if not target_classroom:
        raise HTTPException(status_code=404, detail="Lớp học đích không tồn tại")

    if target_classroom.status == "CLOSED":
        raise HTTPException(status_code=400, detail="Không thể chuyển sinh viên vào lớp học đã đóng")

    current_count = db.query(model.Student).filter(model.Student.classroom_id == data.new_classroom_id).count()
    if current_count >= target_classroom.capacity:
        raise HTTPException(status_code=400, detail="Lớp học đích đã đủ sinh viên")

    student.classroom_id = data.new_classroom_id
    db.commit()
    db.refresh(student)
    return student