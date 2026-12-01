from sqlalchemy import create_engine


# -------------------------------------------------- #
print("Zadanie 1")
# -------------------------------------------------- #

# tworze silnik
engine = create_engine('sqlite:///test.db', echo=False)

# Sprawdzam połączenie
try:
    connection = engine.connect()
    print("Połączenie udane")
    connection.close()
except Exception as e:
    print(f"Brak połączenia: {e}")
