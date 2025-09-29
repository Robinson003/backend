from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.db import get_db
from models import schemas
import controllers.crud as crud

router = APIRouter()

# ================== PRODUCTOS ==================
@router.post("/Crear productos/", response_model=schemas.ProductoResponse)
def create_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    return crud.create_producto(db, producto)

@router.get("/Listar productos/", response_model=list[schemas.ProductoResponse])
def get_productos(db: Session = Depends(get_db)):
    return crud.get_productos(db)

@router.put("/Actualizar productos/", response_model=schemas.ProductoResponse)
def update_producto(producto_id: int, producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    return crud.update_producto(db, producto_id, producto)

@router.delete("/Eliminar productos/")
def delete_producto(producto_id: int, db: Session = Depends(get_db)):
    return crud.delete_producto(db, producto_id)

# ================== CLIENTES ==================
@router.post("/Crear clientes/", response_model=schemas.ClienteResponse)
def create_cliente(cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    return crud.create_cliente(db, cliente)

@router.get("/Listar clientes/", response_model=list[schemas.ClienteResponse])
def get_clientes(db: Session = Depends(get_db)):
    return crud.get_clientes(db)

@router.put("/Actualizar clientes/", response_model=schemas.ClienteResponse)
def update_cliente(cliente_id: int, cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    return crud.update_cliente(db, cliente_id, cliente)

@router.delete("/Eliminar clientes/")
def delete_cliente(cliente_id: int, db: Session = Depends(get_db)):
    return crud.delete_cliente(db, cliente_id)

# ================== VENTAS ==================
@router.post("/Crear ventas/", response_model=schemas.VentaResponse)
def create_venta(venta: schemas.VentaCreate, db: Session = Depends(get_db)):
    return crud.create_venta(db, venta)

@router.get("/Listar ventas/", response_model=list[schemas.VentaResponse])
def get_ventas(db: Session = Depends(get_db)):
    return crud.get_ventas(db)

@router.put("/Actualizar ventas/", response_model=schemas.VentaResponse)
def update_venta(venta_id: int, venta: schemas.VentaCreate, db: Session = Depends(get_db)):
    return crud.update_venta(db, venta_id, venta)

@router.delete("/Eliminar ventas/")
def delete_venta(venta_id: int, db: Session = Depends(get_db)):
    return crud.delete_venta(db, venta_id)

# ================== DETALLES ==================
@router.post("/Crear detalles/", response_model=schemas.DetalleVentaResponse)
def create_detalle(detalle: schemas.DetalleVentaCreate, db: Session = Depends(get_db)):
    return crud.create_detalle(db, detalle)

@router.get("/Listar detalles/", response_model=list[schemas.DetalleVentaResponse])
def get_detalles(db: Session = Depends(get_db)):
    return crud.get_detalles(db)

@router.put("/Actualizar detalles/", response_model=schemas.DetalleVentaResponse)
def update_detalle(detalle_id: int, detalle: schemas.DetalleVentaCreate, db: Session = Depends(get_db)):
    return crud.update_detalle(db, detalle_id, detalle)

@router.delete("/Eliminar detalles/")
def delete_detalle(detalle_id: int, db: Session = Depends(get_db)):
    return crud.delete_detalle(db, detalle_id)

# ================== REPORTES ==================
@router.get("/Reportes/productos más vendidos")
def reporte_productos(db: Session = Depends(get_db)):
    return crud.productos_mas_vendidos(db)

@router.get("/Reportes/clientes con más compras")
def reporte_clientes(db: Session = Depends(get_db)):
    return crud.clientes_mas_compras(db)
