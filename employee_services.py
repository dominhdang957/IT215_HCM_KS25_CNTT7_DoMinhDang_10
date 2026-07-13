from models import EmployeeModel
from schemas import EmployeeRequestDTO
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException,status


def create_employee(employee:EmployeeRequestDTO,db:Session):
    try:
        new_employee = EmployeeModel(
            full_name = employee.full_name,
            department = employee.department,
            position = employee.position,
            salary  = employee.salary
        )

        db.add(new_employee)
        db.commit()
        db.refresh(new_employee)
        return new_employee
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Lỗi từ cơ sở dữ liệu {e}")
    
def get_all_employee(db:Session):
    return db.query(EmployeeModel).all()

def get_detail_employee(emp_id:int,db:Session):
    return db.query(EmployeeModel).filter(EmployeeModel.id == emp_id).first()

def update_employee(emp_id:int,update_emp:EmployeeRequestDTO,db:Session):
    current_emp = get_detail_employee(emp_id,db)

    if not current_emp:
        return None
    
    current_emp.full_name = update_emp.full_name
    current_emp.department = update_emp.department
    current_emp.position = update_emp.position
    current_emp.salary = update_emp.salary

    db.commit()
    db.refresh(current_emp)

    return current_emp

def delete_employee(emp_id:int,db:Session):
    current_emp = get_detail_employee(emp_id,db)

    if not current_emp:
        return None
    
    db.delete(current_emp)
    db.commit()

    return True

