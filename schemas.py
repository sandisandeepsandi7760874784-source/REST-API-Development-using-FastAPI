from pydantic import BaseModel, EmailStr

# Base Schema for common attributes
class StudentBase(BaseModel):
    name: str
    email: EmailStr
    age: int
    course: str

# Schema used for creating a new Student
class StudentCreate(StudentBase):
    pass

# Schema used for returning Student data
class StudentResponse(StudentBase):
    id: int

    class Config:
        # Allows Pydantic to read data from SQLAlchemy models
        from_attributes = True 
