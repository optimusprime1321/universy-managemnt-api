from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from database import get_session
from models import Course, CourseCreate, Student
from services import course_service

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("", response_model=Course)
def create_course(course: CourseCreate, session: Session = Depends(get_session)):
    return course_service.create_course(session, course)


@router.get("", response_model=list[Course])
def get_courses(session: Session = Depends(get_session)):
    return course_service.get_courses(session)


# Əlaqənin digər tərəfi: course.students ilə kursa yazılan tələbələri alırıq.
@router.get("/{course_id}/students", response_model=list[Student])
def get_course_students(course_id: int, session: Session = Depends(get_session)):
    course = course_service.get_course(session, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course.students
