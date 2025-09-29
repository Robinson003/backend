from pydantic import BaseModel
from datetime import datetime

# ================== PRODUCTOS ==================
class ProductoBase(BaseModel):
    nombre: str
    categoria: str
    precio: int

class ProductoCreate(ProductoBase):
    pass

class ProductoResponse(ProductoBase):
    id: int
    uuid: str
    created_at: datetime
    modified_at: datetime

    class Config:
        from_attributes = True

# ================== CLIENTES ==================
class ClienteBase(BaseModel):
    nombre: str
    email: str
    rut: str

class ClienteCreate(ClienteBase):
    pass

class ClienteResponse(ClienteBase):
    id: int
    uuid: str
    created_at: datetime
    modified_at: datetime

    class Config:
        from_attributes = True

# ================== VENTAS ==================
class VentaBase(BaseModel):
    cliente_id: int

class VentaCreate(VentaBase):
    pass

class VentaResponse(VentaBase):
    id: int
    uuid: str
    fecha: datetime
    total: int
    created_at: datetime
    modified_at: datetime

    class Config:
        from_attributes = True

# ================== DETALLE VENTA ==================
class DetalleVentaBase(BaseModel):
    producto_id: int
    venta_id: int
    precio: int
    descuento: int
    cantidad: int

class DetalleVentaCreate(DetalleVentaBase):
    pass

class DetalleVentaResponse(DetalleVentaBase):
    id: int
    uuid: str
    created_at: datetime
    modified_at: datetime

    class Config:
        from_attributes = True
