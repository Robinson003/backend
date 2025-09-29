from fastapi import FastAPI
from services.db import Base, engine
from controllers.routers.router import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Ventas",
    description="Una API para gestionar productos, clientes, ventas y detalles",
    version="1.0.0",
    contact={
        "nombre": "Tu Nombre",
        "email": "tuemail@ejemplo.com",
    },
)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "API funcionando correctamente 🚀"}
