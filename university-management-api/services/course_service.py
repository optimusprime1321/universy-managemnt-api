from sqlmodel import Session, select

from models import Course, CourseCreate


def create_course(session: Session, course: CourseCreate) -> Course:
    db_course = Course.model_validate(course)
    session.add(db_course)
    session.commit()
    session.refresh(db_course)
    return db_course


def get_courses(session: Session) -> list[Course]:
    return session.exec(select(Course)).all()


def get_course(session: Session, course_id: int) -> Course | None:
    return session.get(Course, course_id)
