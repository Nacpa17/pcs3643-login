# Histórico de versões

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), e as versões seguem o [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [1.1.0] - 2026-11-25

### Adicionado

- README com funcionalidades, rotas, arquitetura e como rodar.
- `requirements.txt` do backend com as versões testadas, e exemplos de `.env` para o backend e o frontend.
- Testes da API com um banco SQLite temporário.
- GitHub Actions: testes do backend e checagem de tipos e build do frontend.

### Corrigido

- O template das migrações do Alembic passou a importar o `sqlmodel`; antes, as migrações geradas falhavam com `NameError`.
- A pasta `alembic/versions`, que o Alembic exige, passou a existir no repositório.
- O `bcrypt` ficou fixo na versão 4.0.1, porque o `passlib` 1.7.4 não funciona com o `bcrypt` 5.

## [1.0.0] - 2025-09-16

API de cadastro e login (FastAPI, SQLModel e JWT) e interface em Next.js.
