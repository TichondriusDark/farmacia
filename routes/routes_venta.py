from flask import Blueprint, jsonify, request
from controllers.controller_venta import *

venta_bp = Blueprint('producto', __name__)


@venta_bp.route('/venta', methods=['GET'])
def ver_info():
    return jsonify(())


@venta_bp.route('/venta', methods=['POST'])
def crear_venta():
    data = request.json
    venta = crear_venta(data)
    return jsonify(venta), 201


@venta_bp.route('/venta/<int:id_venta>', methods=['DELETE'])
def eliminar_venta(id_venta):
    success = borrar_venta(id_venta)
    if success:
        return jsonify({'mensaje': 'Venta eliminada'})
    return jsonify({'error': 'Venta no encontrado'}), 404