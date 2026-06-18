from pydantic import BaseModel

class Categoria(BaseModel):
    id: str
    nome: str
    created_at: str