from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from database import get_session
from models import Department, University, UniversityCreate
from services import university_service

router = APIRouter(prefix="/universities", tags=["Universities"])


@router.post("", response_model=University)
def create_university(
    university: UniversityCreate, session: Session = Depends(get_session)
):
    return university_service.create_university(session, university)


@router.get("", response_model=list[University])
def get_universities(session: Session = Depends(get_session)):
    return university_service.get_universities(session)


# One-to-Many: university.departments ilə universitetin bütün fakültələrini alırıq.
@router.get("/{university_id}/departments", response_model=list[Department])
def get_university_departments(
    university_id: int, session: Session = Depends(get_session)
):
    university = university_service.get_university(session, university_id)
    if not university:
        raise HTTPException(status_code=404, detail="University not found")
    return university.departments
