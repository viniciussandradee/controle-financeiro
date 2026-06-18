from fastapi import HTTPException

from models.movimentacao import Movimentacao

from services.categoria_service import buscar_categoria_por_id

from persistencia.json_repository import (ler_json, escrever_json)

from config import CAMINHO_MOVIMENTACOES

def adicionar_movimentacao(movimentacao: Movimentacao):
    
    if buscar_categoria_por_id(movimentacao.categoria_id) is None:

        raise HTTPException(status_code = 400, detail = f"Categoria '{movimentacao.categoria_id}' não encontrada.")
    
    movimentacoes = ler_json(CAMINHO_MOVIMENTACOES)

    movimentacoes.append(movimentacao.model_dump())

    escrever_json(CAMINHO_MOVIMENTACOES, movimentacoes)

    return movimentacao

def listar_movimentacoes():
    
    return ler_json(CAMINHO_MOVIMENTACOES)

def calcular_resumo():
    
    movimentacoes = ler_json(CAMINHO_MOVIMENTACOES)

    total_entradas = 0
    total_saidas = 0

    for movimentacao in movimentacoes:

        if movimentacao["tipo"] == "entrada":
            total_entradas += movimentacao["valor"]

        else:
            total_saidas += movimentacao["valor"]

    return {"total_entradas": total_entradas, "total_saidas": total_saidas, "saldo": total_entradas - total_saidas}
