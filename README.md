# Sistema ERP - Backend API

Backend de um sistema ERP desenvolvido com **FastAPI** e **PostgreSQL**, seguindo uma arquitetura em camadas (Routers, Services, Repositories e Models).

O projeto disponibiliza uma API REST para gerenciamento de usuários, produtos, categorias, clientes, fornecedores, estoque, vendas e relatórios.

## Tecnologias

- Python 3
- FastAPI
- Uvicorn
- SQLAlchemy
- PostgreSQL
- Pydantic
- JWT Authentication
- Docker
- Docker Compose

## Funcionalidades

- Autenticação JWT
- CRUD de Usuários
- CRUD de Produtos
- CRUD de Categorias
- CRUD de Clientes
- CRUD de Fornecedores
- Controle de Estoque
- Registro de Vendas
- Cancelamento de Vendas
- Relatórios Gerenciais
- Health Check

## Estrutura do Projeto

```text
app/
├── core/
├── models/
├── repositories/
├── routers/
├── schemas/
├── services/
└── main.py

compose.yaml
requirements.txt
README.md
API.md
API_TESTS.md
```

## Como executar

### Utilizando Docker

```bash
docker compose up --build
```

Após iniciar a aplicação:

| Serviço | URL |
|----------|-----|
| API | http://localhost:8000 |
| Base da API | http://localhost:8000/api/v1 |
| Swagger | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| Health Check | http://localhost:8000/health |

---

### Executando localmente

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente:

Windows

```powershell
.venv\Scripts\Activate.ps1
```

Linux/macOS

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Configure as variáveis de ambiente:

```powershell
$env:DATABASE_URL="postgresql+psycopg://postgres:postgres@db:5432/erp"
$env:JWT_SECRET_KEY="change-me"
```

Inicie o servidor:

```bash
uvicorn app.main:app --reload
```

## Documentação da API

A documentação completa dos endpoints encontra-se em:

- **API.md**
- **API_TESTS.md**

Também é possível utilizar a documentação interativa do FastAPI:

- http://localhost:8000/docs
- http://localhost:8000/redoc

## Testes

O projeto acompanha uma Collection do Postman para validação da API.

Fluxo recomendado:

1. Health Check
2. Criar Usuário
3. Login
4. Criar Categoria
5. Criar Fornecedor
6. Criar Produto
7. Criar Cliente
8. Criar Estoque
9. Criar Venda
10. Consultas
11. Atualizações
12. Relatórios
13. Exclusões

A Collection utiliza variáveis para automatizar os testes:

- base_url
- token
- refresh_token
- usuario_id
- categoria_id
- produto_id
- cliente_id
- fornecedor_id
- venda_id

## Observações

- As tabelas são criadas automaticamente na inicialização da aplicação.
- A autenticação JWT está implementada.
- Atualmente as demais rotas não exigem autenticação.
- O backend pode ser consumido por qualquer aplicação frontend compatível com HTTP/REST.

## Licença

Projeto desenvolvido para fins de estudo, demonstração técnica e composição de portfólio.