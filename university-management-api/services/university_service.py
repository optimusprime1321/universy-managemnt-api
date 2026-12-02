from sqlmodel import Session, select

from models import University, UniversityCreate


def create_university(session: Session, university: UniversityCreate) -> University:
    db_university = University.model_validate(university)
    session.add(db_university)
    session.commit()
    session.refresh(db_university)
    return db_university


def get_universities(session: Session) -> list[University]:
    return session.exec(select(University)).all()


def get_university(session: Session, university_id: int) -> University | None:
    return session.get(University, university_id)
