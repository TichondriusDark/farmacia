from flask import Blueprint, request, jsonify
from controllers.controller_medicamento import (
    obtener_medicamentos,
    obtener_medicamento,
    crear_medicamentos,
    borrar_medicamentos
)

medicamentos_bp = Blueprint ('Medicamento', __name__)

#Ruta para ver todos los medicamentos
@medicamentos_bp.route("/medicamentos", methods= ["GET"])
def ObtenerMedicamentos():
    return obtener_medicamentos()

#Ruta para buscar un medicamentto
@medicamentos_bp.route("/medicamentos/<int:id>", methods=["GET"])
def ObtenerMedicamento(id):
    return obtener_medicamento(id)

#Ruta para cargar nuevos medicamentos
@medicamentos_bp.route("/medicamentos", methods=["POST"])
def CrearMedicamentos():
    data = request.get_json()
    return crear_medicamentos(data)

#Ruta para eliminar medicamentosd
@medicamentos_bp.route("/medicamentos/<int:id>", methods=["DELETE"])
def BorrarMedicamentos(id):
    return  borrar_medicamentos(id)
