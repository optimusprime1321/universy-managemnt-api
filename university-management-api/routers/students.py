from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from database import get_session
from models import Course, Student, StudentCreate
from services import course_service, student_service

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("", response_model=Student)
def create_student(student: StudentCreate, session: Session = Depends(get_session)):
    return student_service.create_student(session, student)


@router.get("", response_model=list[Student])
def get_students(session: Session = Depends(get_session)):
    return student_service.get_students(session)


# Many-to-Many: student.courses ilə tələbənin yazıldığı kursları alırıq.
@router.get("/{student_id}/courses", response_model=list[Course])
def get_student_courses(student_id: int, session: Session = Depends(get_session)):
    student = student_service.get_student(session, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student.courses


# Tələbəni kursa yazmaq.
@router.post("/{student_id}/courses/{course_id}")
def enroll_student(
    student_id: int, course_id: int, session: Session = Depends(get_session)
):
    student = student_service.get_student(session, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    course = course_service.get_course(session, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    if course in student.courses:
        raise HTTPException(status_code=400, detail="Student is already enrolled")

    student_service.enroll_student(session, student, course)
    return {"message": f"{student.full_name} enrolled in {course.title}"}
