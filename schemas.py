from pydantic import BaseModel,ConfigDict
from typing import Optional,Any
from datetime import datetime,timezone
from fastapi.requests import Request

class EmployeeRequestDTO(BaseModel):
    id : int
    full_name : str
    department : str
    position : str
    salary : float

    model_config = ConfigDict(from_attributes=True)

class EmployeeResponseDTO(BaseModel):
    id : int
    full_name : str
    department : str
    position : str
    salary : float

    model_config = ConfigDict(from_attributes=True)

class StandardResponse(BaseModel):
    statusCode : int
    data      : Optional[Any] | None
    error      : Optional[Any] | None
    message    : str
    path       : str
    timestamp  : datetime

def standard_response(statusCode:int, data:Optional[Any] | None,error:Optional[Any] | None,message:str,request:Request)->StandardResponse:
    return StandardResponse(
        statusCode=statusCode,
        data=data,
        error=error,
        message=message,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc)
    )
    