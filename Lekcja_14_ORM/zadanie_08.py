from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

import pandas as pd

# -------------------------------------------------- #
print("Zadanie 8")
# -------------------------------------------------- #

engine = create_engine('sqlite:///test_08.db', echo=False)
Base = declarative_base()

products_data = {"name": ["Laptop","Smartphone", "Headphones", "Monitor", "Keyboard", "Office Chair",
                          "Desk", "Bookshelf", "Python Basics", "Machine Learning Guide"],
                 "category": ["Electronics", "Electronics", "Electronics", "Electronics", "Electronics",
                              "Furniture", "Furniture", "Furniture", "Books", "Books"],
                 "price": [4500.00, 2800.00, 350.00, 1200.00, 180.00, 850.00, 650.00, 420.00, 79.99, 129.99]
                 }

df = pd.DataFrame(products_data)


class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    category = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)


Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

lista = []
for _, row in df.iterrows():    # przechodzę po wierszach df, gdzie _ to indeks wiersza , a row cały wiersz
    product = Product(**row.to_dict()) # ** rozkapowuje słownik (bo wiersz już tu staje się słownikiem) i przekazuje jego wartości jako argumenty nazwane
    lista.append(product)


session.add_all(lista)
session.commit()

# odczytanie produktów z bazy
products_db = session.query(Product).all()
print(len(products_db))

products_data_db = []

for product in products_db:
    products_data_db.append({
        "name": product.name,
        "category": product.category,
        "price": product.price
    })

df_2 = pd.DataFrame(products_data_db)

print(df.equals(df_2))

session.close()
engine.dispose()