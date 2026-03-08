from sqlalchemy import Column,  Integer, string, float
from database import Base
class Produto(Base):
    _tablename_="produtos"
    id = C0lumn(Integer, primaty_key=True, index=True)
    nome = Column(String)
    preco = Column(Float)
    estoque = Column(Integer)
    
