import datetime
import uuid
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from services.db import Base

def generate_uuid():
    return str(uuid.uuid4())

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, default=generate_uuid, unique=True, index=True)
    nombre = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    rut = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    modified_at = Column(DateTime, default=datetime.datetime.utcnow)

    ventas = relationship("Venta", back_populates="cliente")

class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, default=generate_uuid, unique=True, index=True)
    nombre = Column(String, nullable=False)
    categoria = Column(String, nullable=False)
    precio = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    modified_at = Column(DateTime, default=datetime.datetime.utcnow)

    detalles = relationship("DetalleVenta", back_populates="producto")

class Venta(Base):
    __tablename__ = "ventas"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, default=generate_uuid, unique=True, index=True)
    fecha = Column(DateTime, default=datetime.datetime.utcnow)
    total = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    modified_at = Column(DateTime, default=datetime.datetime.utcnow)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))

    cliente = relationship("Cliente", back_populates="ventas")
    detalles = relationship("DetalleVenta", back_populates="venta")

class DetalleVenta(Base):
    __tablename__ = "detalles_ventas"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, default=generate_uuid, unique=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id"))
    venta_id = Column(Integer, ForeignKey("ventas.id"))
    precio = Column(Integer, nullable=False)
    descuento = Column(Integer, default=0)
    cantidad = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    modified_at = Column(DateTime, default=datetime.datetime.utcnow)

    producto = relationship("Producto", back_populates="detalles")
    venta = relationship("Venta", back_populates="detalles")
