from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from database import get_session
from models import Department, DepartmentCreate, University
from services import department_service, university_service

router = APIRouter(prefix="/departments", tags=["Departments"])


@router.post("", response_model=Department)
def create_department(
    department: DepartmentCreate, session: Session = Depends(get_session)
):
    university = university_service.get_university(session, department.university_id)
    if not university:
        raise HTTPException(status_code=404, detail="University not found")
    return department_service.create_department(session, department)


@router.get("", response_model=list[Department])
def get_departments(session: Session = Depends(get_session)):
    return department_service.get_departments(session)


# Əlaqənin digər tərəfi: department.university ilə fakültənin universitetini alırıq.
@router.get("/{department_id}/university", response_model=University)
def get_department_university(
    department_id: int, session: Session = Depends(get_session)
):
    department = department_service.get_department(session, department_id)
    if not department:
        raise HTTPException(status_code=404, detail="Department not found")
    return department.university
