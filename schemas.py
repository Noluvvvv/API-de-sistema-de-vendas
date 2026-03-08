from pydantic import BaseModel
class ProdutoCreate(BaseModel):
    nome: str
    preco: float
    estoque: int
#Estrutura de resposta para a API
class Produto(BaseModel):
    id:int
    nome: str
    preco: float
    estoque: int
    
    class Config:
        orm_mode = True