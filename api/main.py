from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Biblioteca de la Clase")

# Libros recomendados por los equipos de la clase. 
# Se guardan en memoria: al reiniciar la API vuelven a ser estos.
libros = [
    {"id": 1, "titulo": "El principito", "autor": "Antoine de Saint-Exupéry", "equipo": "DDEKOY"},
    {"id": 2, "titulo": "El juego de Ender", "autor": "Orson Scott Card", "equipo": "DDEKOY"},
    {"id": 3, "titulo": "Cien años de soledad", "autor": "Gabriel García Márquez", "equipo": "Book4U"},
    {"id": 4, "titulo": "La sombra del viento", "autor": "Carlos Ruiz Zafón", "equipo": "Equipo 3"},
    {"id": 5, "titulo": "El Padrino", "autor": "Mario Puzo", "equipo": "Equipo 3"},
    {"id": 6, "titulo": "Caballo de Troya", "autor": "Juan José Benítez", "equipo": "El Silbón"},
]

siguiente_id = 7


# Datos que hay que enviar para crear o reemplazar un libro
class Libro(BaseModel):
    titulo: str
    autor: str
    equipo: str


# Datos para cambiar solo una parte: todos son opcionales
class CambiosLibro(BaseModel):
    titulo: str | None = None
    autor: str | None = None
    equipo: str | None = None


def buscar_libro(libro_id):
    for libro in libros:
        if libro["id"] == libro_id:
            return libro
    raise HTTPException(status_code=404, detail="Libro no encontrado")


@app.get("/libros")
def listar_libros(equipo: str | None = None):
    if equipo is None:
        return libros

    libros_del_equipo = []
    for libro in libros:
        if libro["equipo"] == equipo:
            libros_del_equipo.append(libro)
    return libros_del_equipo


@app.get("/libros/{libro_id}")
def ver_libro(libro_id: int):
    return buscar_libro(libro_id)


@app.post("/libros", status_code=201)
def crear_libro(datos: Libro):
    global siguiente_id

    libro = {
        "id": siguiente_id,
        "titulo": datos.titulo,
        "autor": datos.autor,
        "equipo": datos.equipo,
    }
    libros.append(libro)
    siguiente_id = siguiente_id + 1
    return libro


@app.put("/libros/{libro_id}")
def reemplazar_libro(libro_id: int, datos: Libro):
    libro = buscar_libro(libro_id)
    libro["titulo"] = datos.titulo
    libro["autor"] = datos.autor
    libro["equipo"] = datos.equipo
    return libro


@app.patch("/libros/{libro_id}")
def modificar_libro(libro_id: int, cambios: CambiosLibro):
    libro = buscar_libro(libro_id)
    if cambios.titulo is not None:
        libro["titulo"] = cambios.titulo
    if cambios.autor is not None:
        libro["autor"] = cambios.autor
    if cambios.equipo is not None:
        libro["equipo"] = cambios.equipo
    return libro


@app.delete("/libros/{libro_id}", status_code=204)
def borrar_libro(libro_id: int):
    libro = buscar_libro(libro_id)
    libros.remove(libro)
