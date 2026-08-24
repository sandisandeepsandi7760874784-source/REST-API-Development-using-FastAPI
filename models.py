from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
    """
    SQLAlchemy Model for the Student database table.
    This defines how the student data is stored in the database.
    """
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    age = Column(Integer)
    course = Column(String)
