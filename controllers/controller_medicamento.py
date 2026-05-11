from models.medicamentos import Medicamento
from models.db import db

def obtener_medicamentos():
    return [medicamentos.serialize() for medicamentos in Medicamento.query.all()]

def obtener_medicamento(id):
    medicamento=Medicamento.query.get(id)
    if medicamento:
        return medicamento.serialize()
    return {"error": "Medicamento no encontrado"},404

def crear_medicamentos(data):
    medicamento_nuevo = Medicamento (**data)
    db.session.add(medicamento_nuevo)
    db.session.commit()
    return medicamento_nuevo.serialize(), 201

def borrar_medicamentos(id):
    medicamento = Medicamento.query.get(id)
    if not medicamento:
        return{"error": "Medicamento no encontrado"}
    db.session.delete(medicamento)
    db.session.commit()
    return {"Mensaje": f"Medicamento {id} eliminado"}
    



