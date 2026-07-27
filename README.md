# Sistema ERP - Backend API

Este repositório contém o backend do sistema ERP em FastAPI. A interface gráfica foi removida; o avaliador deve testar apenas a API via Postman ou Insomnia.

## Como rodar

### Com Docker

1. No diretório do projeto, execute:

```powershell
docker compose up --build
```

2. A API ficará disponível em:

- `http://localhost:8000`
- base da API: `http://localhost:8000/api/v1`
- health check: `http://localhost:8000/health`

O serviço `db` usa PostgreSQL 16 e o `api` usa a imagem do Python com `uvicorn`.

### Sem Docker

1. Crie e ative um ambiente virtual Python.
2. Instale dependências:

```powershell
pip install -r requirements.txt
```

3. Defina variáveis de ambiente, por exemplo:

```powershell
$env:DATABASE_URL = "postgresql+psycopg://postgres:postgres@db:5432/erp"
$env:JWT_SECRET_KEY = "change-me"
```

4. Inicie o servidor:

```powershell
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Health check

- `GET /health`
- Retorna: `{ "status": "ok" }`

## Rotas da API

A prefixação principal é `/api/v1`.

### Autenticação

#### POST /api/v1/auth/login

Corpo:
```json
{
  "email": "usuario@teste.com",
  "senha": "senha123"
}
```

Retorno:
```json
{
  "access_token": "...",
  "refresh_token": "...",
  "token_type": "bearer"
}
```

#### POST /api/v1/auth/refresh

Corpo:
```json
{
  "token": "<refresh_token>"
}
```

Retorno igual ao login.

> Observação: a API não exige autenticação para as outras rotas no código atual.

### Usuários

#### GET /api/v1/usuarios
Lista todos os usuários.

#### GET /api/v1/usuarios/{usuario_id}
Busca usuário por ID.

#### POST /api/v1/usuarios
Cria usuário.

Exemplo:
```json
{
  "nome": "Admin",
  "email": "admin@erp.com",
  "cargo": "Administrador",
  "senha": "senha123",
  "ativo": true
}
```

#### PUT /api/v1/usuarios/{usuario_id}
Atualiza usuário.

Exemplo:
```json
{
  "nome": "Admin Atualizado",
  "email": "admin@erp.com",
  "cargo": "Administrador",
  "ativo": true
}
```

#### DELETE /api/v1/usuarios/{usuario_id}
Remove usuário.

### Produtos

#### GET /api/v1/produtos
Lista todos os produtos.

#### GET /api/v1/produtos/{produto_id}
Busca produto por ID.

#### POST /api/v1/produtos
Cria produto.

Exemplo:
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

#### PUT /api/v1/produtos/{produto_id}
Atualiza produto.

Exemplo:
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

#### DELETE /api/v1/produtos/{produto_id}
Remove produto.

### Categorias

#### GET /api/v1/categorias
Lista categorias.

#### GET /api/v1/categorias/{categoria_id}
Busca categoria por ID.

#### POST /api/v1/categorias
Cria categoria.

Exemplo:
```json
{
  "nome": "Papelaria"
}
```

#### PUT /api/v1/categorias/{categoria_id}
Atualiza categoria.

Exemplo:
```json
{
  "nome": "Papelaria e Escritório"
}
```

#### DELETE /api/v1/categorias/{categoria_id}
Remove categoria.

### Clientes

#### GET /api/v1/clientes
Lista clientes.

#### GET /api/v1/clientes/{cliente_id}
Busca cliente por ID.

#### POST /api/v1/clientes
Cria cliente.

Exemplo:
```json
{
  "nome": "Empresa XYZ",
  "documento": "12345678901",
  "telefone": "(11) 99999-0000",
  "email": "contato@xyz.com",
  "endereco": "Rua Exemplo, 100"
}
```

#### PUT /api/v1/clientes/{cliente_id}
Atualiza cliente.

Exemplo:
```json
{
  "nome": "Empresa XYZ Ltda",
  "documento": "12345678901",
  "telefone": "(11) 99999-0000",
  "email": "contato@xyz.com",
  "endereco": "Rua Exemplo, 100"
}
```

#### DELETE /api/v1/clientes/{cliente_id}
Remove cliente.

### Fornecedores

#### GET /api/v1/fornecedores
Lista fornecedores.

#### GET /api/v1/fornecedores/{fornecedor_id}
Busca fornecedor por ID.

#### POST /api/v1/fornecedores
Cria fornecedor.

Exemplo:
```json
{
  "razao_social": "Fornecedor ABC",
  "cnpj": "12345678000199",
  "telefone": "(11) 98888-7777",
  "email": "vendas@abc.com"
}
```

#### PUT /api/v1/fornecedores/{fornecedor_id}
Atualiza fornecedor.

Exemplo:
```json
{
  "razao_social": "Fornecedor ABC Ltda",
  "cnpj": "12345678000199",
  "telefone": "(11) 98888-7777",
  "email": "vendas@abc.com"
}
```

#### DELETE /api/v1/fornecedores/{fornecedor_id}
Remove fornecedor.

### Estoque

#### GET /api/v1/estoque
Lista registros de estoque.

#### GET /api/v1/estoque/{produto_id}
Busca estoque por produto.

#### POST /api/v1/estoque
Cria registro de estoque.

Exemplo:
```json
{
  "produto_id": 1,
  "quantidade": 100,
  "reservado": 0,
  "localizacao": "Armazém A"
}
```

#### PATCH /api/v1/estoque/{produto_id}
Atualiza estoque de produto.

Exemplo:
```json
{
  "quantidade": 120,
  "reservado": 5,
  "localizacao": "Armazém B"
}
```

### Vendas

#### GET /api/v1/vendas
Lista vendas.

#### POST /api/v1/vendas
Cria venda.

Exemplo:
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

#### POST /api/v1/vendas/{venda_id}/cancelar
Cancela a venda informada.

### Relatórios

#### GET /api/v1/relatorios/resumo
Retorna resumo geral:
- total_produtos
- total_clientes
- total_vendas
- faturamento
- lucro_estimado

#### GET /api/v1/relatorios/estoque
Retorna relatório de estoque com lista de itens em falta ou baixo estoque.

## Roteiro de testes sugerido

1. Verificar health check:
   - `GET /health`

2. Criar um usuário:
   - `POST /api/v1/usuarios`

3. Fazer login com o usuário criado:
   - `POST /api/v1/auth/login`

4. Criar dados básicos:
   - `POST /api/v1/categorias`
   - `POST /api/v1/produtos`
   - `POST /api/v1/clientes`
   - `POST /api/v1/fornecedores`
   - `POST /api/v1/estoque`

5. Validar consultas e atualizações:
   - `GET /api/v1/produtos`
   - `GET /api/v1/clientes/{id}`
   - `PUT /api/v1/produtos/{id}`
   - `PATCH /api/v1/estoque/{produto_id}`

6. Criar e cancelar venda:
   - `POST /api/v1/vendas`
   - `POST /api/v1/vendas/{venda_id}/cancelar`

7. Verificar relatórios:
   - `GET /api/v1/relatorios/resumo`
   - `GET /api/v1/relatorios/estoque`

8. Testar exclusões:
   - `DELETE /api/v1/usuarios/{id}`
   - `DELETE /api/v1/produtos/{id}`
   - `DELETE /api/v1/categorias/{id}`
   - `DELETE /api/v1/clientes/{id}`
   - `DELETE /api/v1/fornecedores/{id}`

## Observações

- O backend inicia e cria as tabelas automaticamente com `init_db()`.
- Se o avaliador quiser usar o token retornado por `auth/login`, ele pode armazenar o `access_token` mas o código atual não usa autenticação obrigatória para as demais rotas.
- Não há interface gráfica disponibilizada; o teste deve ser feito com ferramentas de API como Postman ou Insomnia.
