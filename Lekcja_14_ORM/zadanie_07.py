from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship


# -------------------------------------------------- #
print(f"\nZadanie 7")
# -------------------------------------------------- #

engine = create_engine('sqlite:///test_07.db', echo=False)
Base = declarative_base()


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    # Realacja jeden do wielu - jeden nauczyciel może mieć wiele kursów
    courses = relationship("Course", back_populates="teacher", cascade="all, delete-orphan")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)

    # Klucz obcy do Teacher
    teacher_id = Column(Integer, ForeignKey('teachers.id'), nullable=False)

    # Relacja, każdy kurs ma jednego nauczyciela
    teacher = relationship("Teacher", back_populates="courses")


Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


# Dodanie danych z relacja
teacher1 = Teacher(name="Aleksander")
course1 = Course(title="Podstawy Pythona", teacher=teacher1)
course2 = Course(title="Zaawansowane zagadnienia w Pandas", teacher=teacher1)
course3 = Course(title="Podstawy Machine Learning", teacher=teacher1)

session.add(teacher1)
session.add_all([course1, course2, course3])
session.commit()

teacher = session.query(Teacher).filter_by(name="Aleksander").first()
print(f"Nauczyciel: {teacher.name}")

course = session.query(Course).all()
print(f"Kursy: {[course.title for course in teacher.courses]}")

session.close()
engine.dispose()