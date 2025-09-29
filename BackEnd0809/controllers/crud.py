from sqlalchemy.orm import Session
from sqlalchemy import func
from models import item, schemas

# ================== PRODUCTOS ==================
def create_producto(db: Session, producto: schemas.ProductoCreate):
    db_producto = item.Producto(**producto.dict())
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto

def get_productos(db: Session):
    return db.query(item.Producto).all()

def update_producto(db: Session, producto_id: int, producto: schemas.ProductoCreate):
    db_producto = db.query(item.Producto).filter(item.Producto.id == producto_id).first()
    if db_producto:
        for key, value in producto.dict().items():
            setattr(db_producto, key, value)
        db.commit()
        db.refresh(db_producto)
    return db_producto

def delete_producto(db: Session, producto_id: int):
    db_producto = db.query(item.Producto).filter(item.Producto.id == producto_id).first()
    if db_producto:
        db.delete(db_producto)
        db.commit()
    return db_producto

# ================== CLIENTES ==================
def create_cliente(db: Session, cliente: schemas.ClienteCreate):
    db_cliente = item.Cliente(**cliente.dict())
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

def get_clientes(db: Session):
    return db.query(item.Cliente).all()

def update_cliente(db: Session, cliente_id: int, cliente: schemas.ClienteCreate):
    db_cliente = db.query(item.Cliente).filter(item.Cliente.id == cliente_id).first()
    if db_cliente:
        for key, value in cliente.dict().items():
            setattr(db_cliente, key, value)
        db.commit()
        db.refresh(db_cliente)
    return db_cliente

def delete_cliente(db: Session, cliente_id: int):
    db_cliente = db.query(item.Cliente).filter(item.Cliente.id == cliente_id).first()
    if db_cliente:
        db.delete(db_cliente)
        db.commit()
    return db_cliente

# ================== VENTAS ==================
def create_venta(db: Session, venta: schemas.VentaCreate):
    db_venta = item.Venta(cliente_id=venta.cliente_id)
    db.add(db_venta)
    db.commit()
    db.refresh(db_venta)
    return db_venta

def get_ventas(db: Session):
    return db.query(item.Venta).all()

def update_venta(db: Session, venta_id: int, venta: schemas.VentaCreate):
    db_venta = db.query(item.Venta).filter(item.Venta.id == venta_id).first()
    if db_venta:
        db_venta.cliente_id = venta.cliente_id
        db.commit()
        db.refresh(db_venta)
    return db_venta

def delete_venta(db: Session, venta_id: int):
    db_venta = db.query(item.Venta).filter(item.Venta.id == venta_id).first()
    if db_venta:
        db.delete(db_venta)
        db.commit()
    return db_venta

# ================== DETALLES ==================
def create_detalle(db: Session, detalle: schemas.DetalleVentaCreate):
    db_detalle = item.DetalleVenta(**detalle.dict())
    db.add(db_detalle)

    # actualizar total de la venta
    venta = db.query(item.Venta).filter(item.Venta.id == detalle.venta_id).first()
    if venta:
        venta.total += (detalle.precio - detalle.descuento) * detalle.cantidad

    db.commit()
    db.refresh(db_detalle)
    return db_detalle

def get_detalles(db: Session):
    return db.query(item.DetalleVenta).all()

def update_detalle(db: Session, detalle_id: int, detalle: schemas.DetalleVentaCreate):
    db_detalle = db.query(item.DetalleVenta).filter(item.DetalleVenta.id == detalle_id).first()
    if db_detalle:
        for key, value in detalle.dict().items():
            setattr(db_detalle, key, value)
        db.commit()
        db.refresh(db_detalle)
    return db_detalle

def delete_detalle(db: Session, detalle_id: int):
    db_detalle = db.query(item.DetalleVenta).filter(item.DetalleVenta.id == detalle_id).first()
    if db_detalle:
        db.delete(db_detalle)
        db.commit()
    return db_detalle

# ================== REPORTES ==================
def productos_mas_vendidos(db: Session, limit: int = 5):
    return (
        db.query(item.Producto.nombre, func.sum(item.DetalleVenta.cantidad).label("cantidad_vendida"))
        .join(item.DetalleVenta, item.Producto.id == item.DetalleVenta.producto_id)
        .group_by(item.Producto.id)
        .order_by(func.sum(item.DetalleVenta.cantidad).desc())
        .limit(limit)
        .all()
    )

def clientes_mas_compras(db: Session, limit: int = 5):
    return (
        db.query(item.Cliente.nombre, func.count(item.Venta.id).label("compras"))
        .join(item.Venta, item.Cliente.id == item.Venta.cliente_id)
        .group_by(item.Cliente.id)
        .order_by(func.count(item.Venta.id).desc())
        .limit(limit)
        .all()
    )
