from sqlmodel import Session, select

from models import Course, Student, StudentCreate


def create_student(session: Session, student: StudentCreate) -> Student:
    db_student = Student.model_validate(student)
    session.add(db_student)
    session.commit()
    session.refresh(db_student)
    return db_student


def get_students(session: Session) -> list[Student]:
    return session.exec(select(Student)).all()


def get_student(session: Session, student_id: int) -> Student | None:
    return session.get(Student, student_id)


def enroll_student(session: Session, student: Student, course: Course) -> None:
    # Siyahıya əlavə etmək kifayətdir - SQLModel studentcourse cədvəlinə özü sətir yazır.
    student.courses.append(course)
    session.add(student)
    session.commit()
