"""Testes da API de cadastro e login."""

USUARIO = {"name": "Ana", "email": "ana@exemplo.com", "password": "segredo123"}


def test_ping(cliente):
    resposta = cliente.get("/api/ping")
    assert resposta.status_code == 200
    assert resposta.json() == {"message": "pong"}


def test_cadastro_login_e_token(cliente):
    assert cliente.post("/api/auth/signup", json=USUARIO).status_code == 201

    resposta = cliente.post("/api/auth/login", json={"email": USUARIO["email"], "password": USUARIO["password"]})
    assert resposta.status_code == 200
    token = resposta.json()["token"]

    payload = cliente.post("/api/profile/debug", json={"token": token}).json()["payload"]
    assert payload["username"] == USUARIO["name"]
    assert payload["email"] == USUARIO["email"]


def test_email_ja_cadastrado(cliente):
    cliente.post("/api/auth/signup", json=USUARIO)
    resposta = cliente.post("/api/auth/signup", json=USUARIO)
    assert resposta.status_code == 409


def test_senha_errada(cliente):
    cliente.post("/api/auth/signup", json=USUARIO)
    resposta = cliente.post("/api/auth/login", json={"email": USUARIO["email"], "password": "errada"})
    assert resposta.status_code == 401


def test_usuario_inexistente(cliente):
    resposta = cliente.post("/api/auth/login", json={"email": "ninguem@exemplo.com", "password": "x"})
    assert resposta.status_code == 401


def test_email_invalido(cliente):
    resposta = cliente.post("/api/auth/signup", json={**USUARIO, "email": "sem-arroba"})
    assert resposta.status_code == 422


def test_token_invalido(cliente):
    resposta = cliente.post("/api/profile/debug", json={"token": "nao-e-um-token"})
    assert resposta.status_code == 401
