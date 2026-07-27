# Sistema ERP - Documentação e Plano de Testes da API

## Visão Geral

Este projeto contém apenas o backend da aplicação ERP, implementado com FastAPI e PostgreSQL. A interface gráfica foi removida do ambiente atual para manter o repositório isolado como um serviço de API.

## Estado Atual do Projeto

- Backend ativo e funcional
- Nenhum arquivo de frontend permanece no diretório do backend
- A dependência `jinja2` foi removida de `requirements.txt`
- As seguintes pastas de frontend foram excluídas:
  - `app/static`
  - `app/templates`

## Arquitetura do Backend

### Camadas do sistema

- `app/main.py`: ponto de entrada da aplicação FastAPI. Inicializa a base de dados e registra todos os routers.
- `app/core/`
  - `config.py`: define as configurações da aplicação e as variáveis de ambiente.
  - `database.py`: cria o engine SQLAlchemy, sessão de banco e inicializa tabelas.
  - `security.py`: gera/verifica tokens JWT e criptografa senhas.
  - `exceptions.py`: define erros de domínio usados por serviços e routers.
- `app/models/`: modelos SQLAlchemy para todas as entidades (usuários, produtos, clientes, etc.).
- `app/repositories/`: acesso direto ao banco de dados e lógica de persistência.
- `app/services/`: regras de negócio e orquestração de operações.
- `app/schemas/`: definições Pydantic de payloads de entrada e resposta para a API.
- `app/routers/`: endpoints expostos pela API, separados por recurso.

## Tecnologias e Dependências

- Python 3.x
- FastAPI
- Uvicorn
- SQLAlchemy 2
- PostgreSQL
- python-jose
- bcrypt

## Estrutura do Diretório

- `app/main.py`
- `app/core/`
- `app/models/`
- `app/repositories/`
- `app/routers/`
- `app/schemas/`
- `app/services/`
- `requirements.txt`
- `compose.yaml`
- `README.md`
- `API_TESTS.md`

## Configuração e Execução

### Com Docker

No diretório do projeto:

```powershell
docker compose up --build
```

A API será exposta em `http://localhost:8000`.

### Sem Docker

1. Crie e ative um ambiente virtual Python.
2. Instale dependências:

```powershell
pip install -r requirements.txt
```

3. Configure variáveis de ambiente, por exemplo:

```powershell
$env:DATABASE_URL = "postgresql+psycopg://postgres:postgres@db:5432/erp"
$env:JWT_SECRET_KEY = "change-me"
$env:JWT_ALGORITHM = "HS256"
$env:ACCESS_TOKEN_EXPIRE_MINUTES = 60
$env:REFRESH_TOKEN_EXPIRE_DAYS = 7
```

4. Execute:

```powershell
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Banco de Dados

- O banco usa PostgreSQL.
- As tabelas são criadas automaticamente na inicialização do backend por `init_db()`.
- A string de conexão padrão no Docker é `postgresql+psycopg://postgres:postgres@db:5432/erp`.

## Autenticação

A API possui endpoints de autenticação:

- `POST /api/v1/auth/login`
- `POST /api/v1/auth/refresh`

A autenticação retorna `access_token` e `refresh_token` no formato Bearer.

> Observação: o código atual não exige autenticação JWT nas demais rotas. As rotas podem ser testadas sem header de Authorization.

## Endpoints Disponíveis

Base da API: `/api/v1`

### Auth

#### `POST /api/v1/auth/login`

Body:
```json
{
  "email": "usuario@teste.com",
  "senha": "senha123"
}
```

Response:
```json
{
  "access_token": "...",
  "refresh_token": "...",
  "token_type": "bearer"
}
```

#### `POST /api/v1/auth/refresh`

Body:
```json
{
  "token": "<refresh_token>"
}
```

### Usuários

#### `GET /api/v1/usuarios`
Lista todos os usuários.

#### `GET /api/v1/usuarios/{usuario_id}`
Busca usuário por ID.

#### `POST /api/v1/usuarios`

Body:
```json
{
  "nome": "Admin",
  "email": "admin@erp.com",
  "cargo": "Administrador",
  "senha": "senha123",
  "ativo": true
}
```

#### `PUT /api/v1/usuarios/{usuario_id}`

Body:
```json
{
  "nome": "Admin Atualizado",
  "email": "admin@erp.com",
  "cargo": "Administrador",
  "ativo": true
}
```

#### `DELETE /api/v1/usuarios/{usuario_id}`
Remove usuário por ID.

### Produtos

#### `GET /api/v1/produtos`
Lista produtos.

#### `GET /api/v1/produtos/{produto_id}`
Busca produto por ID.

#### `POST /api/v1/produtos`

Body:
```json
{
  "nome": "Caneta",
  "sku": "CAN-001",
  "codigo_barras": "1234567890123",
  "descricao": "Caneta azul",
  "preco_custo": 1.20,
  "preco_venda": 2.50,
  "categoria_id": null,
  "fornecedor_id": null,
  "estoque_minimo": 10,
  "ativo": true
}
```

#### `PUT /api/v1/produtos/{produto_id}`

Body:
```json
{
  "nome": "Caneta Azul",
  "sku": "CAN-001",
  "preco_custo": 1.20,
  "preco_venda": 2.80,
  "estoque_minimo": 10,
  "ativo": true
}
```

#### `DELETE /api/v1/produtos/{produto_id}`
Remove produto.

### Categorias

#### `GET /api/v1/categorias`
Lista categorias.

#### `GET /api/v1/categorias/{categoria_id}`
Busca categoria por ID.

#### `POST /api/v1/categorias`

Body:
```json
{
  "nome": "Papelaria"
}
```

#### `PUT /api/v1/categorias/{categoria_id}`

Body:
```json
{
  "nome": "Papelaria e Escritório"
}
```

#### `DELETE /api/v1/categorias/{categoria_id}`
Remove categoria.

### Clientes

#### `GET /api/v1/clientes`
Lista clientes.

#### `GET /api/v1/clientes/{cliente_id}`
Busca cliente por ID.

#### `POST /api/v1/clientes`

Body:
```json
{
  "nome": "Empresa XYZ",
  "documento": "12345678901",
  "telefone": "(11) 99999-0000",
  "email": "contato@xyz.com",
  "endereco": "Rua Exemplo, 100"
}
```

#### `PUT /api/v1/clientes/{cliente_id}`

Body:
```json
{
  "nome": "Empresa XYZ Ltda",
  "documento": "12345678901",
  "telefone": "(11) 99999-0000",
  "email": "contato@xyz.com",
  "endereco": "Rua Exemplo, 100"
}
```

#### `DELETE /api/v1/clientes/{cliente_id}`
Remove cliente.

### Fornecedores

#### `GET /api/v1/fornecedores`
Lista fornecedores.

#### `GET /api/v1/fornecedores/{fornecedor_id}`
Busca fornecedor por ID.

#### `POST /api/v1/fornecedores`

Body:
```json
{
  "razao_social": "Fornecedor ABC",
  "cnpj": "12345678000199",
  "telefone": "(11) 98888-7777",
  "email": "vendas@abc.com"
}
```

#### `PUT /api/v1/fornecedores/{fornecedor_id}`

Body:
```json
{
  "razao_social": "Fornecedor ABC Ltda",
  "cnpj": "12345678000199",
  "telefone": "(11) 98888-7777",
  "email": "vendas@abc.com"
}
```

#### `DELETE /api/v1/fornecedores/{fornecedor_id}`
Remove fornecedor.

### Estoque

#### `GET /api/v1/estoque`
Lista todos os registros de estoque.

#### `GET /api/v1/estoque/{produto_id}`
Busca estoque do produto.

#### `POST /api/v1/estoque`

Body:
```json
{
  "produto_id": 1,
  "quantidade": 100,
  "reservado": 0,
  "localizacao": "Armazém A"
}
```

#### `PATCH /api/v1/estoque/{produto_id}`

Body:
```json
{
  "quantidade": 120,
  "reservado": 5,
  "localizacao": "Armazém B"
}
```

### Vendas

#### `GET /api/v1/vendas`
Lista vendas.

#### `POST /api/v1/vendas`

Body:
```json
{
  "cliente_id": 1,
  "desconto": 0,
  "itens": [
    {
      "produto_id": 1,
      "quantidade": 2,
      "preco_unitario": 2.50
    }
  ]
}
```

#### `POST /api/v1/vendas/{venda_id}/cancelar`
Cancela uma venda.

### Relatórios

#### `GET /api/v1/relatorios/resumo`
Retorna estatísticas gerais:
- total_produtos
- total_clientes
- total_vendas
- faturamento
- lucro_estimado

#### `GET /api/v1/relatorios/estoque`
Retorna relatório de estoque com itens e quantidades.

## Plano de Testes no Postman ou Insomnia

1. Health check:
   - `GET /health`
   - Esperado: `{"status":"ok"}`

2. Criar um usuário:
   - `POST /api/v1/usuarios`
   - Verificar retorno 201 e campos do usuário.

3. Fazer login:
   - `POST /api/v1/auth/login`
   - Verificar `access_token` e `refresh_token`.

4. Criar dados de suporte:
   - `POST /api/v1/categorias`
   - `POST /api/v1/produtos`
   - `POST /api/v1/clientes`
   - `POST /api/v1/fornecedores`
   - `POST /api/v1/estoque`

5. Consultas e atualizações:
   - `GET /api/v1/produtos`
   - `GET /api/v1/clientes/{id}`
   - `PUT /api/v1/produtos/{id}`
   - `PATCH /api/v1/estoque/{produto_id}`

6. Criar e cancelar venda:
   - `POST /api/v1/vendas`
   - `POST /api/v1/vendas/{venda_id}/cancelar`

7. Relatórios:
   - `GET /api/v1/relatorios/resumo`
   - `GET /api/v1/relatorios/estoque`

8. Exclusões:
   - `DELETE /api/v1/usuarios/{id}`
   - `DELETE /api/v1/produtos/{id}`
   - `DELETE /api/v1/categorias/{id}`
   - `DELETE /api/v1/clientes/{id}`
   - `DELETE /api/v1/fornecedores/{id}`

## Observações Finais

- O backend está isolado e não contém frontend.
- Caso queira montar o frontend separadamente, este backend serve como API consumível.
- A autenticação existe, mas atualmente não é exigida nas outras rotas.
- Use o arquivo `compose.yaml` para levantar o ambiente completo com PostgreSQL.
