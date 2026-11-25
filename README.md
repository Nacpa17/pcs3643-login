# PCS3643: sistema de cadastro e login

**Aplicação completa de autenticação: API em FastAPI com SQLModel, senhas com bcrypt e tokens JWT, e interface em Next.js com formulários validados.**

[![testes](https://github.com/Nacpa17/pcs3643-login/actions/workflows/testes.yml/badge.svg)](https://github.com/Nacpa17/pcs3643-login/actions/workflows/testes.yml)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![Node 20+](https://img.shields.io/badge/node-20%2B-339933)

Projeto da disciplina PCS3643 · Escola Politécnica da USP · 2025

**English summary.** Full-stack sign-up and login: a FastAPI backend with SQLModel, bcrypt password hashing and JWT tokens, and a Next.js frontend with validated forms that checks the token in a server-side API route.

## Sumário

- [Funcionalidades](#funcionalidades)
- [Arquitetura](#arquitetura)
- [Como rodar](#como-rodar)
- [Testes](#testes)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Autores](#autores)

## Funcionalidades

- Cadastro com nome, e-mail e senha: o e-mail é validado e único, e a senha é guardada só como hash bcrypt, numa tabela separada dos dados do usuário.
- Login que devolve um JWT (HS256, validade de 15 minutos) com o nome e o e-mail do usuário.
- Interface com páginas de cadastro, login e perfil; o token recebido no login é conferido numa rota de API do próprio Next (`/api/verifyToken`).
- Migrações do banco com Alembic.

| Método | Rota | Resposta |
|---|---|---|
| `GET` | `/api/ping` | `200` com `{"message": "pong"}` |
| `POST` | `/api/auth/signup` | `201` cadastrado; `409` e-mail já cadastrado; `422` dados inválidos |
| `POST` | `/api/auth/login` | `200` com `{"token": ...}`; `401` credenciais inválidas |
| `POST` | `/api/profile/debug` | `200` com o conteúdo do token; `401` token inválido ou expirado |

## Arquitetura

```mermaid
flowchart LR
    U["Navegador"] --> F["Next.js<br/>localhost:3000"]
    F -->|cadastro e login| B["FastAPI<br/>localhost:8000"]
    F -->|confere o token| V["/api/verifyToken<br/>rota do Next"]
    B --> D[("Banco de dados<br/>SQLite ou PostgreSQL")]
```

O backend e a rota `/api/verifyToken` usam a mesma chave (`JWT_KEY`). O CORS do backend libera `http://localhost:3000`.

## Como rodar

### Backend

```bash
cd backend-login
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                 # defina DATABASE_URL e JWT_KEY

alembic -c ../alembic.ini revision --autogenerate -m "cria tabelas"
alembic -c ../alembic.ini upgrade head
uvicorn app.main:app --reload --port 8000
```

Rode os comandos de dentro de `backend-login`: com SQLite, o caminho do banco em `DATABASE_URL` é relativo à pasta atual. A documentação interativa fica em `http://localhost:8000/docs`.

### Frontend

```bash
cd frontend-login
npm ci
cp .env.example .env.local           # mesma JWT_KEY do backend
npm run dev                          # http://localhost:3000
```

## Testes

```bash
cd backend-login
pip install -r requirements-dev.txt
pytest                               # API com um banco SQLite temporário

cd ../frontend-login
npx tsc --noEmit                     # checagem de tipos
npm run build
```

No GitHub Actions, cada push roda os testes do backend (Python 3.10 e 3.12) e a checagem de tipos e o build do frontend.

## Estrutura do repositório

```
pcs3643-login/
├── backend-login/
│   ├── app/                  API: rotas, autenticação, banco e modelos
│   ├── alembic/              migrações do banco
│   ├── tests/                testes da API
│   ├── requirements.txt
│   └── .env.example
├── frontend-login/
│   ├── src/app/              páginas (login, cadastro, perfil) e a rota /api/verifyToken
│   ├── src/atoms/, molecules/, organisms/, pages/    componentes em atomic design
│   ├── src/services/         chamadas à API
│   └── .env.example
├── alembic.ini
├── .github/workflows/        testes automáticos
├── CHANGELOG.md
└── README.md
```

## Autores

| Nome | GitHub |
|---|---|
| Enzo Jojima | [@jojimaaa](https://github.com/jojimaaa) |
| Eduardo Ribeiro do Amparo Rodrigues de Souza | [@Nacpa17](https://github.com/Nacpa17) |
