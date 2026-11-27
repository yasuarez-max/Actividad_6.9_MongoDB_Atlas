from pymongo import MongoClient
from pymongo.errors import PyMongoError
from urllib.parse import quote_plus
from getpass import getpass
from bson import ObjectId

usuario = "yasuarez_db_user"
password = quote_plus(getpass("Contraseña de MongoDB Atlas: "))

uri = (
    f"mongodb+srv://{usuario}:{password}"
    "@uach-clouddb.ihbmwkl.mongodb.net/"
    "?retryWrites=true&w=majority"
)

cliente = MongoClient(uri, serverSelectionTimeoutMS=10000)

try:
    cliente.admin.command("ping")
    print("\nConexion exitosa con MongoDB Atlas")
except PyMongoError:
    print("No se pudo conectar con MongoDB Atlas")
    cliente.close()
    raise SystemExit(1)

db = cliente["sample_mflix"]
movies = db["movies"]


# CREATE - Registrar pelicula
def registrar():
    print("\n--- REGISTRAR PELICULA ---")

    titulo = input("Titulo: ")
    anio = int(input("Año: "))
    genero = input("Genero: ")
    duracion = int(input("Duracion en minutos: "))

    pelicula = {
        "title": titulo,
        "year": anio,
        "genres": [genero],
        "runtime": duracion,
        "type": "movie",
        "practica_uach": True
    }

    resultado = movies.insert_one(pelicula)

    print("Pelicula registrada correctamente")
    print("ID:", resultado.inserted_id)


# READ - Buscar pelicula
def buscar():
    print("\n--- BUSCAR PELICULA ---")

    titulo = input("Titulo exacto: ")

    resultados = movies.find(
        {"title": titulo},
        {"title": 1, "year": 1, "genres": 1, "runtime": 1}
    ).limit(10)

    encontrado = False

    for pelicula in resultados:
        print(pelicula)
        encontrado = True

    if not encontrado:
        print("No se encontraron peliculas")


# READ - Listar peliculas
def listar():
    print("\n--- LISTADO DE PELICULAS ---")

    for pelicula in movies.find(
        {}, {"title": 1, "year": 1}
    ).limit(10):
        print(pelicula)


# UPDATE - Actualizar pelicula
def actualizar():
    print("\n--- ACTUALIZAR PELICULA ---")

    id_pelicula = input("ID de la pelicula: ")
    nuevo_titulo = input("Nuevo titulo: ")
    nuevo_anio = int(input("Nuevo año: "))

    resultado = movies.update_one(
        {
            "_id": ObjectId(id_pelicula),
            "practica_uach": True
        },
        {"$set": {
            "title": nuevo_titulo,
            "year": nuevo_anio
        }}
    )

    if resultado.matched_count:
        print("Pelicula localizada")
        print("Documentos modificados:",
              resultado.modified_count)
    else:
        print("No se encontro una pelicula de practica")


# DELETE - Eliminar pelicula
def eliminar():
    print("\n--- ELIMINAR PELICULA ---")

    id_pelicula = input("ID de la pelicula: ")
    confirmar = input("¿Confirmar eliminacion? (s/n): ")

    if confirmar.lower() == "s":
        resultado = movies.delete_one({
            "_id": ObjectId(id_pelicula),
            "practica_uach": True
        })

        if resultado.deleted_count:
            print("Pelicula eliminada correctamente")
        else:
            print("No se encontro una pelicula de practica")
    else:
        print("Operacion cancelada")


# MENU PRINCIPAL
while True:
    print("\n======================================")
    print("  SISTEMA DE ADMINISTRACION DE CINE")
    print("          MONGODB ATLAS - UACH")
    print("======================================")
    print("1. Registrar pelicula")
    print("2. Buscar pelicula por titulo")
    print("3. Listar peliculas")
    print("4. Actualizar pelicula")
    print("5. Eliminar pelicula")
    print("0. Salir")
    print("======================================")

    opcion = input("Selecciona una opcion: ")

    try:
        if opcion == "1":
            registrar()
        elif opcion == "2":
            buscar()
        elif opcion == "3":
            listar()
        elif opcion == "4":
            actualizar()
        elif opcion == "5":
            eliminar()
        elif opcion == "0":
            cliente.close()
            print("Conexion cerrada. Hasta pronto.")
            break
        else:
            print("Opcion no valida")

    except Exception as e:
        print("Error:", e)

    input("\nPresiona Enter para continuar...")

