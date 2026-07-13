from fastapi import FastAPI,Depends,status
from database import Base,get_db,engine
from sqlalchemy.orm import Session
from sqlalchemy import text
from employee_services import create_employee,get_all_employee,get_detail_employee,update_employee,delete_employee 
from schemas import EmployeeRequestDTO,EmployeeResponseDTO,standard_response,StandardResponse
from fastapi.requests import Request



app = FastAPI()

Base.metadata.create_all(bind = engine )

@app.get("/",response_model=StandardResponse)
def check_api(request:Request):
    return standard_response(status.HTTP_200_OK,None,None,"Chạy thành công API",request)

@app.get("/test-connection")
def test_connection(db:Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"message":"kết nối thành công database"}
    except Exception as e:
        return {"message":f"Kết nối thất bại Lỗi {e}"}
    

@app.post("/employees",response_model=StandardResponse)
def create_employee_func(employee:EmployeeRequestDTO,request:Request,db:Session = Depends(get_db)):
    employee_data = create_employee(employee,db)

    return standard_response(status.HTTP_201_CREATED,EmployeeResponseDTO.model_validate(employee_data),None,"Create employee succes",request)


@app.get("/employees",response_model=StandardResponse)
def get_all_employee_func(request:Request,db:Session = Depends(get_db)):
    employee = get_all_employee(db)
    response = [EmployeeResponseDTO.model_validate(emp) for emp in employee]

    return standard_response(status.HTTP_200_OK,response,None,"Get list employee succes",request)

@app.get("/employees/{employee_id}",response_model=StandardResponse)
def get_detail_employee_func(employee_id:int,request:Request,db:Session = Depends(get_db)):
    employee = get_detail_employee(employee_id,db)
    if not employee:
        return standard_response(status.HTTP_404_NOT_FOUND,None,"Employee not found","Get employee fail",request)

    return standard_response(status.HTTP_200_OK,EmployeeResponseDTO.model_validate(employee),None,"Get detail employee succes",request)


@app.put("/employees/{employee_id}",response_model=StandardResponse)
def update_employee_func(employee_id:int,request:Request, update_data:EmployeeRequestDTO,db:Session = Depends(get_db)):
    employee = update_employee(employee_id,update_data,db)
    if not employee:
        return standard_response(status.HTTP_404_NOT_FOUND,None,"Employee not found","Get employee fail",request)
    
    return standard_response(status.HTTP_200_OK,EmployeeResponseDTO.model_validate(employee),None,"Update employee succes",request)

@app.delete("/employees/{employee_id}",response_model=StandardResponse)
def delete_employee_func(employee_id:int,request:Request,db:Session = Depends(get_db)):
    employee = delete_employee(employee_id,db)
    if not employee:
        return standard_response(status.HTTP_404_NOT_FOUND,None,"Employee not found","Get employee fail",request)
    
    return standard_response(status.HTTP_200_OK,None,None,"Delete employee succes",request)




