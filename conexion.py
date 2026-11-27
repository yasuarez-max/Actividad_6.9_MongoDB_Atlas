from pymongo import MongoClient
from urllib.parse import quote_plus
from getpass import getpass

usuario = "yasuarez_db_user"
password = quote_plus(getpass("Contraseña de MongoDB Atlas: "))

uri = (
    f"mongodb+srv://{usuario}:{password}"
    "@uach-clouddb.ihbmwkl.mongodb.net/"
    "?retryWrites=true&w=majority"
)

try:
    cliente = MongoClient(uri, serverSelectionTimeoutMS=10000)
    cliente.admin.command("ping")

    db = cliente["sample_mflix"]
    movies = db["movies"]

    print("\nConexion exitosa con MongoDB Atlas")
    print("Base de datos:", db.name)
    print("Coleccion:", movies.name)
    print("Total de peliculas:", movies.count_documents({}))

except Exception as e:
    print("Error de conexion:", e)
