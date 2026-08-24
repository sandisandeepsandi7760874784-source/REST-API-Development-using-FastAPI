from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import engine, get_db

# Create the database tables if they don't exist
models.Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Student Management API",
    description="A simple REST API for managing students.",
    version="1.0.0"
)

@app.post("/students", response_model=schemas.StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    """
    Create a new student in the database.
    """
    db_student = crud.get_student_by_email(db, email=student.email)
    if db_student:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_student(db=db, student=student)

@app.get("/students", response_model=List[schemas.StudentResponse])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get a list of all students.
    """
    students = crud.get_students(db, skip=skip, limit=limit)
    return students

@app.get("/students/{id}", response_model=schemas.StudentResponse)
def read_student(id: int, db: Session = Depends(get_db)):
    """
    Get a specific student by their ID.
    """
    db_student = crud.get_student(db, student_id=id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student

@app.put("/students/{id}", response_model=schemas.StudentResponse)
def update_student(id: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    """
    Update a student's information.
    """
    # Check if student exists
    db_student = crud.get_student(db, student_id=id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    
    # Check if new email is already taken by another student
    student_with_email = crud.get_student_by_email(db, email=student.email)
    if student_with_email and student_with_email.id != id:
        raise HTTPException(status_code=400, detail="Email already registered to another student")
        
    return crud.update_student(db=db, student_id=id, student_update=student)

@app.delete("/students/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(id: int, db: Session = Depends(get_db)):
    """
    Delete a student from the database.
    """
    success = crud.delete_student(db=db, student_id=id)
    if not success:
        raise HTTPException(status_code=404, detail="Student not found")
    return None
