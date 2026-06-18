from fastapi import FastAPI, HTTPException

from models.movimentacao import Movimentacao

from models.categoria import Categoria 

from services.movimentacao_service import (adicionar_movimentacao, listar_movimentacoes, calcular_resumo)

from services.categoria_service import (adicionar_categoria, listar_categorias)

from persistencia.json_repository import limpar_json

from config import (CAMINHO_CATEGORIAS, CAMINHO_MOVIMENTACOES)

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensagem": "Controle Financeiro Online!"}

@app.post("/movimentacoes")
def criar_movimentacao(movimentacao: Movimentacao):
    return adicionar_movimentacao(movimentacao)

@app.get("/movimentacoes")
def buscar_movimentacoes():
    return listar_movimentacoes()

@app.get("/resumo")
def resumo():
    return calcular_resumo()


@app.post("/categorias")
def criar_categoria(categoria: Categoria):
    return adicionar_categoria(categoria)

@app.get("/categorias")
def obter_categorias():
    return listar_categorias()

@app.delete("/dev/limpar-dados")
def limpar_dados():

    limpar_json(CAMINHO_CATEGORIAS)

    limpar_json(CAMINHO_MOVIMENTACOES)

    return {"mensagem": "Dados removidos com sucesso!"}
