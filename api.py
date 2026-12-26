from fastapi import FastAPI,HTTPException
from database import ver_saldo,listar_transacoes,nova_transacao,deletar_transacao,balanco_geral
from pydantic import BaseModel,Field
from fastapi.middleware.cors import CORSMiddleware
from datetime import date

app = FastAPI(title="Gerenciador Financeiro")

origins = [
    
    "https://devdavifreitas.github.io",
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:3000",
    "http://localhost:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
    )

@app.get("/")
def home():
    return {"status": "API rodando"}

@app.get("/saldo")
def consultar_saldo():
    saldo_atual = ver_saldo()
    return {"saldo": saldo_atual}

@app.get("/transacoes")
def ver_transacoes():
    transacoes = listar_transacoes()
    return {"transacoes": transacoes}


class TransacaoCreate(BaseModel):
    descricao:str = Field(min_length=1)
    valor:float = Field(gt=0)
    tipo:str
    categoria:str
    data: date
    
@app.post("/transacoes",status_code=201)
def criar_transacao(dados:TransacaoCreate):
    tipo_limpo = dados.tipo.strip().lower()
    if tipo_limpo not in ("entrada","saida"):
        raise HTTPException(
            status_code=400, detail="O tipo deve ser 'entrada' ou 'saida' "
        )
        
    nova_transacao(
        dados.descricao,dados.valor,dados.tipo,dados.categoria,dados.data
    )
    
    return {
        "mensagem": "Transação criada com sucesso",
        "transação": {
            "descricao": dados.descricao,
            "valor": dados.valor,
            "tipo": dados.tipo,
            "categoria":dados.categoria,
            "data":dados.data
        },
    }
    
@app.delete("/transacoes/{transacao_id}")
def excluir_transacao(transacao_id:int):
   
    
    resultado = deletar_transacao(transacao_id)
    
    if resultado:
        return {"Resultado":"Transação deletada com sucesso"}
    
    raise HTTPException(
        status_code=404, detail="Transação não encontrada"
        )
    
    
@app.get("/balanco")
def ver_balanco_geral():
    
    return balanco_geral()
    
    