from models.db import db

class Venta(db.Model):
    __tablename__ = "Ventas"
    id_venta = db.Column(db.Integer, primary_key = True)
    fecha = db.Column(db.Integer)
    total = db.Column(db.Float)
    def __init__(self, id_venta, fecha, total):
        self.id_venta = id_venta
        self.fecha = fecha
        self.total = total
    def serialilize(self):
        return{
            "id_venta": self.id_venta,
            "fecha": self.fecha,
            "total": self.total
        }
    



        