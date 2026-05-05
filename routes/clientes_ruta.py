from flask import Blueprint, jsonify, request
from controllers.controller_cliente import *

cliente_bp= Blueprint("Cliente", __name__)

@cliente_bp.route("/clientes", methods= ["GET"])
def obtener_Clientes():
    return ObtenerClientes()

@cliente_bp.route("/cliente/<int:id>", methods=["GET"])
def obtener_cliente(id):
    return ObtenerCliente(id)

@cliente_bp.route("/cliente", methods=["POST"])
def crearCliente():
    data = request.get_json()
    return CrearCliente(data)

@cliente_bp.route("/cliente/<int:id>", methods=["DELETE"])
def eliminarCliente(id):
    return  BorrarCliente(id)