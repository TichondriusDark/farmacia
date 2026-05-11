from flask import Flask
from models.db import db
from routes.medicamentos_ruta import medicamentos_bp
from config.config import DATABASE_CONNECTION_URI

app = Flask (__name__)

app.register_blueprint(medicamentos_bp)

app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_CONNECTION_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    from models.medicamentos import Medicamento
    db.create_all()

if __name__=="__main__":
    app.run(debug=True)