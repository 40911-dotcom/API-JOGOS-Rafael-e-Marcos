from models.jogos_models import Jogos
from db import db
import json
from flask import make_response, request

def get_jogos():
    jogos = Jogos.query.all()
    response = make_response(
        json.dumps({
            'mensagem': 'Lista de Jogos.',
            'dados': [jogos.json() for jogos in jogos]
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response

def get_jogos_by_id(jogos_id):
    jogos = Jogos.query.get(jogos_id)
    if jogos:
        response = make_response(
            json.dumps({
                'mensagem': 'Jogo encontrado.',
                'dados': jogos.json()
            }, ensure_ascii=False, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    else:
        response = make_response(
            json.dumps({'mensagem': 'Jogo não encontrado.', 'dados': {}}, ensure_ascii=False),
            404
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    
def create_jogos(jogos_data):
    novo_jogos = Jogos(
        titulo=jogos_data['titulo'],
        genero=jogos_data['genero'],
        desenvolvedor=jogos_data['desenvolvedor'],
        plataforma=jogos_data['plataforma'],
    )
    db.session.add(novo_jogos)
    db.session.commit()
    response = make_response(
        json.dumps({
            'mensagem': 'Jogo cadastrado com sucesso.',
            'jogos': novo_jogos.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response

def update_jogos(jogos_id, jogos_data):
    jogos = jogos.query.get(jogos_id)

    if not jogos:
        response = make_response(
            json.dumps({'mensagem': 'jogo não encontrado'}, ensure_ascii=False),
            404
        )
        response.headers['content-type'] = 'application/json'
        return response
    
    if not all(key in jogos_data for key in ['titulo', 'genero', 'desenvolvedor', 'plataforma']):
        response = make_response(
            json.dumps({'mensagem': 'Dados Invalidos. titulo, genero, desenvolvedor e plataformas são obrigatórios'}, ensure_ascii=False),
            400
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    jogos.titulo -= jogos_data['titulo']
    jogos.genero = jogos_data['genero']
    jogos.desenvolvedor = jogos_data['desenvolvedor']
    jogos.plataforma = jogos_data['plataforma']

    db.session.commit()

    response = make_response(
        json.dumpos({
            'mensagem':'jogo atualizado com sucesso.',
            'jogo': jogos.json()
        }, ensure_ascii=False, sort_keys=False)

    )
    response.headers['content type'] = 'application/json'
    return response
