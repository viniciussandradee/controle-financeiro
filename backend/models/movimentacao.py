from datetime import date

from pydantic import BaseModel

from enums.tipo_movimentacao import TipoMovimentacao

class Movimentacao(BaseModel):
    id: str
    descricao: str
    valor: float
    tipo: TipoMovimentacao
    categoria_id: str
    data: date
    observacao: str | None = None
    created_at: str
    