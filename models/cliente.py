from models.db import db

class Cliente (db.Model):
    __tablename__= "Clientes"
    id = db.Column(db.Integer, primary_key= True)
    nombre = db.Column(db.String(25))
    apellido = db.Column(db.String(25))
    dni= db.Column(db.Integer, unique= True)
    domicilio= db.Column(db.String(100))

    def __init__(self, nombre, apellido, dni, domicilio):
        self.nombre= nombre
        self.apellido= apellido
        self.dni= dni
        self.domicilio= domicilio

    def serialize(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "dni": self.dni,
            "domicilio": self.domicilio
        }