from models.venta import Venta
from models.db import db

def ver_info():
    return [venta.serialize() for venta in Venta.query.all()]

def ver_info(id):
    venta = Venta.query.get(id)
    if venta:
        return venta.serialize()
    return {"error": "Id de producto no encontrado"}, 404

def Crear_venta(data):
    nueva_venta = Venta(**data)
    db.session.add(nueva_venta)
    db.session.commit()
    return nueva_venta.serialize()

def borrar_venta(id_venta):
    venta = Venta.query.get(id_venta)
    if not venta:
        return False
    
    db.session.delete(venta)
    db.session.commit()
    return True


