from sqlalchemy.orm import Session
import models, schemas

# Get a single student by ID
def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

# Get a student by email (useful for checking duplicates)
def get_student_by_email(db: Session, email: str):
    return db.query(models.Student).filter(models.Student.email == email).first()

# Get a list of all students (with optional pagination)
def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()

# Create a new student
def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(
        name=student.name, 
        email=student.email, 
        age=student.age, 
        course=student.course
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

# Update an existing student
def update_student(db: Session, student_id: int, student_update: schemas.StudentCreate):
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if db_student:
        db_student.name = student_update.name
        db_student.email = student_update.email
        db_student.age = student_update.age
        db_student.course = student_update.course
        db.commit()
        db.refresh(db_student)
    return db_student

# Delete a student
def delete_student(db: Session, student_id: int):
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
        return True
    return False
