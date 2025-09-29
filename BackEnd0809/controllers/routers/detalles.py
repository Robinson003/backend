from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from services.db import SessionLocal
from models import item, schemas

router = APIRouter(prefix="/detalles", tags=["Detalles de Ventas"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.DetalleVentaResponse)
def create_detalle(detalle: schemas.DetalleVentaCreate, db: Session = Depends(get_db)):
    db_detalle = item.DetalleVenta(**detalle.dict())
    db.add(db_detalle)

    # actualizar total de la venta
    venta = db.query(item.Venta).filter(item.Venta.id == detalle.venta_id).first()
    if venta:
        venta.total += (detalle.precio - detalle.descuento) * detalle.cantidad

    db.commit()
    db.refresh(db_detalle)
    return db_detalle
