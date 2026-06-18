import os
import json
from pathlib import Path
from datetime import date

def serializar_json(objeto):

    if isinstance(objeto, date):
        return objeto.isoformat()
    
    raise TypeError(f"Tipo não suportado: {type(objeto)}")

def desserializar_json(dados):

    if isinstance(dados, list):
        return[desserializar_json(item) for item in dados]
    
    if isinstance(dados, dict):

        resultado = {}

        for chave, valor in dados.items():
            if chave == "data" and isinstance(valor, str):
                resultado[chave] = date.fromisoformat(valor)
            else:
                resultado[chave] = desserializar_json(valor)

        return resultado
    
    return dados    
def garantir_arquivo(caminho: Path):

    if not caminho.exists():
        caminho.parent.mkdir(parents = True, exist_ok = True)

        with open(caminho, "w", encoding = "utf-8") as f:
            json.dump([], f, ensure_ascii = False, indent = 4)

def ler_json(caminho: str):
    
    arquivo = Path(caminho)

    garantir_arquivo(arquivo)

    with open(arquivo, "r", encoding = "utf-8") as f:
        dados = json.load(f)
    
    return desserializar_json(dados)
    
def escrever_json(caminho: str, dados: list) -> None:

    arquivo = Path(caminho)

    garantir_arquivo(arquivo)

    arquivo_temporario = arquivo.with_suffix(arquivo.suffix + ".tmp")

    with open(arquivo_temporario, "w", encoding = "utf-8") as f:
        json.dump(dados, f, ensure_ascii = False, indent = 4, default = serializar_json)

    os.replace(arquivo_temporario, arquivo)

def limpar_json(caminho: str) -> None:
    escrever_json(caminho, [])
    