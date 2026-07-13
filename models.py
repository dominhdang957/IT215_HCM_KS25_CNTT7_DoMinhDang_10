from database import Base
from sqlalchemy import Column,Integer,String,Float

class EmployeeModel(Base):
    __tablename__ = "employee"
    id         = Column(Integer,primary_key=True,autoincrement=True,index=True)
    full_name  = Column(String(100),nullable=False)
    department = Column(String(100),nullable=False)
    position   = Column(String(100),nullable=False)
    salary     = Column(Float,nullable=False)
    