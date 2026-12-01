from sqlalchemy import create_engine, Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# -------------------------------------------------- #
print("Zadanie 9")
# -------------------------------------------------- #

Base = declarative_base()

# Tabela asocjacyjna (pośrednicząca) - Many-to-Many wymaga dodatkowej tabeli
movie_actor_association = Table(
    'movie_actor',
    Base.metadata,
    Column('movie_id', Integer, ForeignKey('movies.id'), primary_key=True),
    Column('actor_id', Integer, ForeignKey('actors.id'), primary_key=True)
)


class Movie(Base):
    __tablename__ = 'movies'

    id = Column(Integer, primary_key=True)
    name = Column(String(100))

    # Relacja Many-to-Many
    actors = relationship("Actor", secondary=movie_actor_association, back_populates="movies")

    def __repr__(self):
        return f"<Movie(name='{self.name}', actors={len(self.actors)})>"


class Actor(Base):

    __tablename__ = 'actors'
    id = Column(Integer, primary_key=True)
    name = Column(String(100))

    # Relacja Many-to-Many
    movies = relationship("Movie", secondary=movie_actor_association, back_populates="actors") # back_populates = dwustronne powiązanie relacji między modelami.

    def __repr__(self):
        return f"<Actor(title='{self.name}', movies={len(self.movies)})>"


# Utworzenie bazy
engine = create_engine('sqlite:///test_09.db', echo=False)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# Tworzenie instancji aktorów
actor_1 = Actor(name="Leonardo DiCaprio")
actor_2 = Actor(name="Tom Hardy")
actor_3 = Actor(name="Kate Winslet")
actor_4 = Actor(name="Keanu Reeves")
actor_5 = Actor(name="Laurence Fishburne")
actor_6 = Actor(name="Johnny Depp")
actor_7 = Actor(name="Orlando Bloom")

# Tworzenie instancji filmów
movie_1 = Movie(name="Inception")
movie_2 = Movie(name="Titanic")
movie_3 = Movie(name="The Matrix")
movie_4 = Movie(name="John Wick")
movie_5 = Movie(name="Pirates of the Caribbean")

# Przypisywanie aktorów do filmów
movie_1.actors.extend([actor_1, actor_2])
movie_2.actors.extend([actor_1, actor_3])
movie_3.actors.extend([actor_4, actor_5])
movie_4.actors.append(actor_4)
movie_5.actors.extend([actor_6, actor_7])

# Dodawanie obiektów do sesji
session.add_all([
    movie_1, movie_2, movie_3, movie_4, movie_5
])

# Zapis do bazy
session.commit()

# szukamy filmów danego aktora
actor = session.query(Actor).filter_by(name="Leonardo DiCaprio").first()
print(f"Filmy aktora {actor.name}: {[movie.name for movie in actor.movies]}")

# szukamy aktorów grających w filmach
movie = session.query(Movie).filter_by(name="Titanic").first()
print(f"W filmie: {movie.name} grają aktorzy: {[actor.name for actor in movie.actors]}")

session.close()
engine.dispose()