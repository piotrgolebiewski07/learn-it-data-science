from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# -------------------------------------------------- #
print("Zadanie 3")
# -------------------------------------------------- #

# tworze silnik
engine = create_engine('sqlite:///test_03.db', echo=False)

# Tworzę bazę dla modeli
Base = declarative_base()


class Student(Base):
    __tablename__ = "student"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    email = Column(String(150), unique=True, nullable=False)


student_1 = Student(name="Wojtek", age=18, email="wojtek@example.com")
student_2 = Student(name="Anna", age=21, email="anna@example.com")
student_3 = Student(name="Paweł", age=22, email="pawel@example.com")
student_4 = Student(name="Karol", age=19, email="karol@example.com")
student_5 = Student(name="Paulina", age=24, email="paulina@example.com")

students = [student_1, student_2, student_3, student_4, student_5]

# usuwam istniejące table
Base.metadata.drop_all(engine)

# Tworzę tabele
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

session.add_all(students)
session.commit()

students_from_db = session.query(Student).all()
print(f"Wszsytkich studentów w bazie jest: {len(students_from_db)}") # sprawdza ile rekordów jest w bazie

# zamykam sesję i zwalniam zasoby sinika
session.close()
engine.dispose()