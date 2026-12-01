from sqlalchemy import Column, Integer, String, ForeignKey, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, joinedload
import time

Base = declarative_base()


class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    books = relationship("Book",
                         back_populates="author")  # back_populates="author" – wskazuje na dokładną nazwę zmiennej w klasie Book, która spina relację w drugą stronę


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    author_id = Column(Integer, ForeignKey("authors.id"))
    author = relationship("Author", back_populates="books")


engine = create_engine("sqlite:///test_10.db", echo=True)
Base.metadata.drop_all(engine)  # Czyści bazę przy każdym uruchomieniu skryptu
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

authors_data = {"J.R.R. Tolkien": ["Hobbit, czyli tam i z powrotem", "Władca Pierścieni: Drużyna Pierścienia",
                                   "Władca Pierścieni: Dwie Wieże", "Władca Pierścieni: Powrót Króla", "Silmarillion"],
                "Christopher Tolkien": ["Niedokończone opowieści", "Dzieci Húrina", "Beren i Lúthien",
                                        "Upadek Gondolinu", "Historia Śródziemia"],
                "Gandalf": ["Wędrówki po Śródziemiu", "Historia Pierścieni Władzy", "Tajemnice Mordoru",
                            "Bitwa Pięciu Armii", "Opowieści z Białej Rady"],
                "Bilbo Baggins": ["Tam i z powrotem", "Moje przygody z krasnoludami", "Spotkanie ze Smaugiem",
                                  "Podróż przez Góry Mgliste", "Sekrety Samotnej Góry"],
                "Frodo Baggins": ["Droga do Mordoru", "Dziennik Powiernika Pierścienia", "Wyprawa Drużyny Pierścienia",
                                  "Ostatni etap podróży", "Powrót do Shire"],
                "Samwise Gamgee": ["Opowieści z Shire", "Ogród Sama", "Wyprawa do Mordoru",
                                   "Przyjaźń silniejsza niż Pierścień", "Powrót do domu"],
                "Legolas": ["Kroniki Leśnego Królestwa", "Tajemnice Mrocznej Puszczy", "Łuk i strzała",
                            "Podróż przez Rohan", "Opowieści elfów"],
                "Gimli": ["Kroniki Ereboru", "Historia krasnoludów", "Sekrety Morii",
                          "Bitwa o Helmowy Jar", "Dziedzictwo Durina"],
                "Aragorn": ["Dziedzictwo Isildura", "Wędrówki Obieżyświata", "Historia Gondoru",
                            "Droga do Minas Tirith", "Powrót króla"],
                "Galadriela": ["Historia Lothlórien", "Pierścienie Elfów", "Zwierciadło Galadrieli",
                               "Kroniki Noldorów", "Tajemnice Valinoru"]}

# 1. Zapis słownika do bazy danych (10 autorów x 5 książek = 50 książek)
for author_name, books_list in authors_data.items():
    author = Author(name=author_name)
    for book_title in books_list:
        book = Book(title=book_title, author=author)
        session.add(book)
    session.add(author)

session.commit()
session.close()

# LAZY LOADING (domyślne) - wykonuje dodatkowe zapytanie SQL dla każdej relacji
czasy_lazy = []
for _ in range(3):
    session = Session()
    start = time.perf_counter()

    authors = session.query(Author).all()
    for author in authors:
        # Każda iteracja wykonuje osobne SELECT dla books
        print(f"{author.name}: {len(author.books)} książek")  # N+1 queries!

    end = time.perf_counter()
    session.close()
    czasy_lazy.append(end - start)

# EAGER LOADING - ładuje relacje od razu (JOIN w SQL)
czasy_eager = []
for _ in range(3):
    session = Session()
    start = time.perf_counter()
    authors = session.query(Author).options(joinedload(Author.books)).all()

    for author in authors:
        # Brak dodatkowych zapytań - wszystko w jednym SELECT z JOIN
        print(f"{author.name}: {len(author.books)} książek")  # 1 query!

    end = time.perf_counter()
    session.close()
    czasy_eager.append(end - start)

# Porównanie
srednia_lazy = (sum(czasy_lazy) / 3) * 1000
srednia_eager = (sum(czasy_eager) / 3) * 1000

print(f"LAZY LOADING:  {srednia_lazy:.4f} ms")
print(f"EAGER LOADING: {srednia_eager:.4f} ms")

session.close()
engine.dispose()