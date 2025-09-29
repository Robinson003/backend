from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from services.db import SessionLocal
from models import item, schemas

router = APIRouter(prefix="/ventas", tags=["Ventas"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.VentaResponse)
def create_venta(venta: schemas.VentaCreate, db: Session = Depends(get_db)):
    db_venta = item.Venta(**venta.dict())
    db.add(db_venta)
    db.commit()
    db.refresh(db_venta)
    return db_venta


@router.get("/", response_model=list[schemas.VentaResponse])
def get_ventas(db: Session = Depends(get_db)):
    return db.query(item.Venta).all()
