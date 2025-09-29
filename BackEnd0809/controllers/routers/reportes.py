from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from services.db import SessionLocal
from models import item

router = APIRouter(prefix="/reportes", tags=["Reportes"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Productos más vendidos
@router.get("/productos_mas_vendidos")
def productos_mas_vendidos(db: Session = Depends(get_db)):
    resultados = (
        db.query(
            item.Producto.nombre,
            func.sum(item.DetalleVenta.cantidad).label("total_vendido")
        )
        .join(item.DetalleVenta.producto)
        .group_by(item.Producto.id)
        .order_by(func.sum(item.DetalleVenta.cantidad).desc())
        .all()
    )
    return resultados

# Clientes con más compras
@router.get("/clientes_mas_compras")
def clientes_mas_compras(db: Session = Depends(get_db)):
    resultados = (
        db.query(
            item.Cliente.nombre,
            func.count(item.Venta.id).label("compras")
        )
        .join(item.Venta.cliente)
        .group_by(item.Cliente.id)
        .order_by(func.count(item.Venta.id).desc())
        .all()
    )
    return resultados
