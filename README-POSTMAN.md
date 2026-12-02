# Probar una API con Postman

Postman es un programa para enviar peticiones a una API y ver qué responde, sin escribir código. Sirve para probar los endpoints, guardar las peticiones y compartirlas con el equipo.

Vamos a usar la Biblioteca de la Clase: en la carpeta `api` hay una API pequeña con algunos de los libros que recomendasteis.

## 1. Instalar Postman

Descárgalo de https://www.postman.com/downloads/ y crea una cuenta gratuita.

- Mac: elige Apple silicon (M1 en adelante) o Intel, y arrastra Postman a Aplicaciones.
- Windows: ejecuta el instalador.

## 2. Arrancar la API

Actualiza el repo y entra en la carpeta `api`:

```bash
git pull
cd api
```

Mac:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Deja la terminal abierta. La API está en http://127.0.0.1:8000 y la documentación en http://127.0.0.1:8000/docs.

Los cambios que hagas se guardan solo en memoria. Si paras la API (Ctrl + C) y la arrancas otra vez, vuelven los libros originales.

## 3. Primera petición

En Postman abre una pestaña nueva (botón +), deja el método en GET, escribe la URL y pulsa Send:

```
GET http://127.0.0.1:8000/libros
```

Abajo sale la respuesta. Mira siempre dos cosas: el código de estado (200 OK) y el Body, que es el JSON con los libros.

## 4. El CRUD

Leer un libro:

```
GET http://127.0.0.1:8000/libros/1
```

Pedir uno que no existe. Responde 404:

```
GET http://127.0.0.1:8000/libros/999
```

Filtrar por equipo. En la pestaña Params añade la clave `equipo` y el nombre de tu equipo:

```
GET http://127.0.0.1:8000/libros?equipo=DDEKOY
```

Crear un libro. En la pestaña Body elige raw y JSON:

```
POST http://127.0.0.1:8000/libros
```

```json
{
  "titulo": "El Hobbit",
  "autor": "J. R. R. Tolkien",
  "equipo": "Mi equipo"
}
```

Responde 201 y te devuelve el libro con su `id`. Apúntalo, lo necesitas para las siguientes. Si quitas el autor del JSON, responde 422.

Reemplazar el libro entero (cambia el 7 por tu id):

```
PUT http://127.0.0.1:8000/libros/7
```

```json
{
  "titulo": "El Hobbit",
  "autor": "J. R. R. Tolkien",
  "equipo": "Otro equipo"
}
```

Borrar. Responde 204 y no devuelve nada:

```
DELETE http://127.0.0.1:8000/libros/7
```

## 5. Métodos seguros e idempotentes

- Seguro: no cambia nada en el servidor, solo lee. GET es seguro.
- Idempotente: da igual hacer la petición una vez que diez, el servidor queda igual.

| Método | Seguro | Idempotente |
|---|---|---|
| GET | sí | sí |
| PUT | no | sí |
| DELETE | no | sí |
| POST | no | no |

Compruébalo:

1. Envía el POST tres veces y lista los libros. Hay tres libros nuevos, cada uno con su id. No es idempotente.
2. Envía el PUT tres veces. El libro queda igual que después de la primera. Es idempotente.
3. Envía el DELETE dos veces. La primera responde 204 y la segunda 404, pero el resultado es el mismo: el libro no está. Es idempotente.

Por eso, si una petición se queda colgada, un GET o un PUT se pueden repetir sin problema, pero un POST repetido puede crear un duplicado.

## 6. Guardar las peticiones en una colección

1. En Collections pulsa + y crea una colección. Ponle el nombre de la API.
2. Guarda cada petición con Save (Cmd + S en Mac, Ctrl + S en Windows) y dale un nombre que diga lo que hace: "Crear un libro".

Para no repetir la URL en todas las peticiones:

1. En Environments crea un entorno que se llame Local.
2. Añade la variable `base_url` con el valor `http://127.0.0.1:8000`.
3. Selecciona el entorno arriba a la derecha.
4. Cambia las URL a `{{base_url}}/libros`.

Cuando despleguéis la API, creáis otro entorno con la URL nueva y no hay que tocar las peticiones.

## 7. Compartir la colección

En los tres puntos de la colección elige Export y guarda el archivo en una carpeta `postman` del repo. Haz lo mismo con el entorno. El resto del grupo lo abre con Import.

## 8. Ahora ustedes

Haced la colección de vuestro proyecto:

- Una carpeta por recurso.
- Un entorno Local con `base_url`.
- Cada persona añade las peticiones de sus historias de usuario, también algún caso que falle (404 o 422).
- Exportadla y subidla al repo.

## Si algo falla

- `ECONNREFUSED`: la API no está arrancada.
- `{{base_url}}` en rojo: no has seleccionado el entorno.
- 422: revisa el JSON, falta un campo o hay una coma de más.
- 405: el método no corresponde a esa ruta.
