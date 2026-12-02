from sqlmodel import Session, select

from models import Department, DepartmentCreate


def create_department(session: Session, department: DepartmentCreate) -> Department:
    db_department = Department.model_validate(department)
    session.add(db_department)
    session.commit()
    session.refresh(db_department)
    return db_department


def get_departments(session: Session) -> list[Department]:
    return session.exec(select(Department)).all()


def get_department(session: Session, department_id: int) -> Department | None:
    return session.get(Department, department_id)
