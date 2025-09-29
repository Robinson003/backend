from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.db import get_db
import controllers.crud as crud
from models.schemas import (
    ClienteCreate, ClienteOut,
    ProductoCreate, ProductoOut,
    VentaCreate, VentaOut,
    DetalleVentaCreate, DetalleVentaOut
)
from typing import List

router = APIRouter()

# ============================
# Clientes
# ============================
@router.post("/clientes/", response_model=ClienteOut)
def create_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    return crud.create_cliente(db, cliente)

@router.get("/clientes/", response_model=List[ClienteOut])
def get_clientes(db: Session = Depends(get_db)):
    return crud.get_clientes(db)

# ============================
# Productos
# ============================
@router.post("/productos/", response_model=ProductoOut)
def create_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    return crud.create_producto(db, producto)

@router.get("/productos/", response_model=List[ProductoOut])
def get_productos(db: Session = Depends(get_db)):
    return crud.get_productos(db)

# ============================
# Ventas
# ============================
@router.post("/ventas/", response_model=VentaOut)
def create_venta(venta: VentaCreate, db: Session = Depends(get_db)):
    return crud.create_venta(db, venta)

@router.get("/ventas/", response_model=List[VentaOut])
def get_ventas(db: Session = Depends(get_db)):
    return crud.get_ventas(db)

# ============================
# Detalles de ventas
# ============================
@router.post("/detalles/", response_model=DetalleVentaOut)
def create_detalle(detalle: DetalleVentaCreate, db: Session = Depends(get_db)):
    return crud.create_detalle_venta(db, detalle)

@router.get("/detalles/", response_model=List[DetalleVentaOut])
def get_detalles(db: Session = Depends(get_db)):
    return crud.get_detalles_ventas(db)
