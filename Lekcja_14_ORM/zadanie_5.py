from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker


# -------------------------------------------------- #
print("Zadanie 5")
# -------------------------------------------------- #

engine = create_engine('sqlite:///test_05.db', echo=False)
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
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

session.add_all(students)
session.commit()

student_1 = session.query(Student).filter_by(name="Wojtek").first()
print(f"Pred zmianą:\nStudent {student_1.id}, wiek: {student_1.age}, email: {student_1.email}")
student_1.age = 22
session.commit()
print(f"Po zmianie:\nStudent {student_1.id}, wiek: {student_1.age}, email: {student_1.email}")

# bulk update
session.query(Student).update({Student.age: Student.age + 1})
session.commit()

# weryfikacja
student_2 = session.query(Student).filter_by(name="Anna").first()
print(f"Po zmianie:\nStudent {student_2.id}, wiek: {student_2.age}, email: {student_2.email}")

session.close()
engine.dispose()