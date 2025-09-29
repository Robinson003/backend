# README - API Ventas (BackEnd0809)

Proyecto de ejemplo: una API REST en **FastAPI** + **SQLite** para gestionar **Productos**, **Clientes**, **Ventas** y **Detalles de Ventas**.

---

## Estructura del proyecto

```
BackEnd0809/
├── main.py
├── app.db
├── services/
│   └── db.py
├── models/
│   ├── item.py
│   ├── schemas.py
│   └── seed_data.py
├── controllers/
│   └── crud.py
└── controllers/routers/
    └── router.py
```

---

## Requisitos

* Python 3.11+ (o la versión que uses en el entorno)
* Paquetes (recomendado instalar en un virtualenv):

```
pip install -r requirements.txt
```

Ejemplo `requirements.txt` mínimo:

```
fastapi
uvicorn[standard]
sqlalchemy
pydantic
```

> Nota: en el proyecto se intentó compatibilizar con Pydantic v2 (usar `from_attributes = True` en los schemas).

---

## Configuración y ejecución

1. Coloca el proyecto en una carpeta y sitúate en ella (donde está `main.py`).

2. Para crear la base de datos (si no existe) y las tablas, basta con levantar el servidor:

```bash
uvicorn main:app --reload
```

Al iniciar, SQLAlchemy ejecuta `Base.metadata.create_all(bind=engine)` y crea `app.db`.

---

## Seed (datos de prueba)

Si quieres poblar la base con datos de ejemplo, hay dos opciones:

* Ejecutar `seed_data.py` (si existe y está adaptado a tu estructura) con:

```bash
python seed_data.py
```

* O permitir que `main.py` inserte datos en el evento `startup` (si así lo configuraste).

---

## Endpoints principales

Ruta base: `http://127.0.0.1:8000`
Documentación automática (Swagger): `http://127.0.0.1:8000/docs`

Rutas disponibles (ejemplos):

* **Productos**

  * `GET /productos/` - listar productos
  * `POST /productos/` - crear producto
  * `PUT /productos/{id}` - actualizar producto
  * `DELETE /productos/{id}` - eliminar producto

* **Clientes**

  * `GET /clientes/` - listar clientes
  * `POST /clientes/` - crear cliente
  * `PUT /clientes/{id}` - actualizar cliente
  * `DELETE /clientes/{id}` - eliminar cliente

* **Ventas**

  * `GET /ventas/` - listar ventas
  * `POST /ventas/` - crear venta
  * `PUT /ventas/{id}` - actualizar venta
  * `DELETE /ventas/{id}` - eliminar venta

* **Detalles de ventas**

  * `GET /detalles/`
  * `POST /detalles/`
  * `PUT /detalles/{id}`
  * `DELETE /detalles/{id}`

* **Reportes**

  * `GET /reportes/productos-mas-vendidos`
  * `GET /reportes/clientes-mas-compras`

---

## Notas importantes

* Si ya existe `app.db` y cambiaste los modelos, puedes borrar `app.db` para regenerarla (se perderán los datos actuales):

```bash
del app.db   # windows
rm app.db    # linux/mac
```

* En Pydantic v2, reemplaza `orm_mode = True` por `from_attributes = True` en los modelos de respuesta.

* Si usas el comando `uvicorn` y no está en PATH, puedes ejecutar:

```bash
python -m uvicorn main:app --reload
```

---

## Consejos de uso

* Prueba primero creando algunos `clientes` y `productos` antes de crear `ventas` y `detalles`.
* Revisa la consola donde corre `uvicorn` para ver errores y tracebacks (muy útil para depuración).

---

Si quieres, puedo generar también un `README.md` personalizado con ejemplos de payloads JSON para cada endpoint, o añadir instrucciones para desplegar en producción.
