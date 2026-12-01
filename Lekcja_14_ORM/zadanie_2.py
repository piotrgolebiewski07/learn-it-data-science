from sqlalchemy import Column, Integer, String, inspect, create_engine
from sqlalchemy.orm import declarative_base


# -------------------------------------------------- #
print("Zadanie 2")
# -------------------------------------------------- #


# tworze silnik
engine = create_engine('sqlite:///test_02.db', echo=False)

# Tworzę bazę klas dla modeli - to z niej będą dziedziczyć modele
Base = declarative_base()


class Student(Base):
    __tablename__ = "student"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    email = Column(String(150), unique=True, nullable=False)


# usuwam istniejące table
Base.metadata.drop_all(engine)

# Tworzę tabele
Base.metadata.create_all(engine)

# Sprawdzenie struktury
inspector = inspect(engine)
print("Tabele w bazie:", inspector.get_table_names())
print("Kolumny w 'student':", [col['name'] for col in inspector.get_columns('student')])

# zwalniam zasoby silnika
engine.dispose()