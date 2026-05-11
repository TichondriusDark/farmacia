from models.cliente import Cliente
from models.db import db

def ObtenerClientes():
    return [cliente.serialize() for cliente in Cliente.query.all()]

def ObtenerCliente(id):
    cliente= Cliente.query.get(id)
    if cliente: 
        return cliente.serialize()
    return {"error": "Cliente no encontrado"}, 404

def CrearCliente(data):
    cliente_nuevo= Cliente(**data)
    db.session.add(cliente_nuevo)
    db.session.commit()
    return cliente_nuevo.serialize(), 201

def BorrarCliente(id):
    cliente= Cliente.query.get(id)
    if not cliente:
        return {"error": "Cliente no encontrado"}
    db.session.delete(cliente)
    db.session.commit()
    return {"Mensaje": f"Cliente {id} eliminado"}

