from models.categoria import Categoria

from persistencia.json_repository import(ler_json, escrever_json)

from config import CAMINHO_CATEGORIAS

def adicionar_categoria(categoria: Categoria):

    categorias = ler_json(CAMINHO_CATEGORIAS)

    categorias.append(categoria.model_dump())
    
    escrever_json(CAMINHO_CATEGORIAS, categorias)

    return categoria 

def buscar_categoria_por_id(id: str):
    
    categorias = ler_json(CAMINHO_CATEGORIAS)

    for categoria in categorias:
        
        if categoria["id"] == id:
            return categoria
        
    return None

def listar_categorias() -> list:
    return ler_json(CAMINHO_CATEGORIAS)

