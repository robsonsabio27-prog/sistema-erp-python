from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.database import init_db

# Import models so SQLAlchemy metadata is populated before create_all()
from app.models import categoria, cliente, estoque, fornecedor, item_venda, movimentacao, produto, usuario, venda
from app.routers import auth, categorias, clientes, estoque, fornecedores, produtos, relatorios, usuarios, vendas

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")


@app.on_event('startup')
def startup_event() -> None:
    init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix=settings.api_v1_prefix)
app.include_router(usuarios.router, prefix=settings.api_v1_prefix)
app.include_router(produtos.router, prefix=settings.api_v1_prefix)
app.include_router(categorias.router, prefix=settings.api_v1_prefix)
app.include_router(clientes.router, prefix=settings.api_v1_prefix)
app.include_router(fornecedores.router, prefix=settings.api_v1_prefix)
app.include_router(estoque.router, prefix=settings.api_v1_prefix)
app.include_router(vendas.router, prefix=settings.api_v1_prefix)
app.include_router(relatorios.router, prefix=settings.api_v1_prefix)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
