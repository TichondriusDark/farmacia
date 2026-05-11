from models.db import db

class Medicamento (db.Model):
    __tablename__="Medicamentos"
    
    id=db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre=db.Column(db.String(100))
    laboratorio=db.Column(db.String(100))
    precio=db.Column(db.String(100))
    stock=db.Column(db.String(100))

    def __init__(self, nombre,laboratorio, precio, stock):
        self.nombre=nombre
        self.laboratorio=laboratorio
        self.precio= precio
        self.stock= stock

    def serialize(self):
        return {
            'id': self.id,
            'nombre':self.nombre,
            'laboratorio': self.laboratorio,
            'precio': self.precio,
            'stock': self.stock

        }