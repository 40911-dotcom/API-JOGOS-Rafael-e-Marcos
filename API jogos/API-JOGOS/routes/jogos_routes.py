from flask import Blueprint, request
from controllers.jogos_controllers import get_jogos, create_jogos, get_jogos_by_id

jogos_routes = Blueprint('jogos_routes', __name__)

@jogos_routes.route('/jogos', methods=['GET'])
def jogos_get():
    return get_jogos()

@jogos_routes.route('/jogos/<int:jogos_id>', methods=['GET'])
def jogos_get_by_id(jogos_id):
    return get_jogos_by_id(jogos_id)

@jogos_routes.route('/jogos', methods=['POST'])
def jogos_post():
    return create_jogos(request.json)

@jogos_routes.route('/jogos/<int:jogos_id>', methods=['PUT'])
def jogos_put(jogos_id):
    return update_jogos(jogos.id, request.json)