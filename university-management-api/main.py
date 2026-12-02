from fastapi import FastAPI

from database import create_db_and_tables
from routers import courses, departments, students, universities

app = FastAPI(title="University Management API")

create_db_and_tables()

# Hər router öz endpoint-lərini saxlayır, burada sadəcə tətbiqə qoşuruq.
app.include_router(universities.router)
app.include_router(departments.router)
app.include_router(students.router)
app.include_router(courses.router)
