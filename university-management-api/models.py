from sqlmodel import Field, Relationship, SQLModel

# ---------------------------------------------------------------
# One-to-Many: bir University -> çoxlu Department
# ---------------------------------------------------------------


class University(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    city: str

    # Relationship bazada sütun yaratmır, Python tərəfində əlaqəli obyektləri gətirir.
    # back_populates="university" - Department modelindəki "university" sahəsi ilə bağlıdır.
    departments: list["Department"] = Relationship(back_populates="university")


class Department(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str

    # foreign_key="university.id" - bu sütun university cədvəlinin id-sinə istinad edir.
    # Default dəyər yoxdur, yəni department yaradarkən university_id mütləq göndərilməlidir.
    university_id: int = Field(foreign_key="university.id")

    # Hər department yalnız bir university-yə aiddir.
    university: University | None = Relationship(back_populates="departments")


# ---------------------------------------------------------------
# Many-to-Many: çoxlu Student <-> çoxlu Course
# ---------------------------------------------------------------


# Link model (ara cədvəl) - hansı tələbənin hansı kursa yazıldığını saxlayır.
# İki sütun birlikdə primary key-dir, ona görə eyni cüt iki dəfə yazıla bilməz.
class StudentCourse(SQLModel, table=True):
    student_id: int | None = Field(
        default=None, foreign_key="student.id", primary_key=True
    )
    course_id: int | None = Field(
        default=None, foreign_key="course.id", primary_key=True
    )


class Student(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    full_name: str

    # link_model=StudentCourse - əlaqə ara cədvəl vasitəsilə qurulur.
    courses: list["Course"] = Relationship(
        back_populates="students", link_model=StudentCourse
    )


class Course(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str

    students: list[Student] = Relationship(
        back_populates="courses", link_model=StudentCourse
    )


# ---------------------------------------------------------------
# Request modelləri (table=True yoxdur). Gələn məlumat bunlarla yoxlanılır.
# ---------------------------------------------------------------


class UniversityCreate(SQLModel):
    name: str
    city: str


class DepartmentCreate(SQLModel):
    name: str
    university_id: int


class StudentCreate(SQLModel):
    full_name: str


class CourseCreate(SQLModel):
    title: str
