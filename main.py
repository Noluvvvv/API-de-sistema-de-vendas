from fastapi import FastAPI
from database import engine
import models

from routes import produtos
models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="Sistema de Vendas")
app.include_router(produtos.router)
@app.get("/")
def home():
    return {"mensagem": "API do Sistema de Vendas funcionando"}
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)