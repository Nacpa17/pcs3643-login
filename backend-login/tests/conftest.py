"""Configura um banco SQLite temporário e a chave do JWT antes de importar a API."""

import os
import sys
import tempfile
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]          # backend-login/
sys.path.insert(0, str(RAIZ))

_pasta = tempfile.mkdtemp(prefix="login-testes-")
os.environ["DATABASE_URL"] = f"sqlite:///{Path(_pasta) / 'testes.db'}"
os.environ["JWT_KEY"] = "chave-de-teste"


@pytest.fixture()
def cliente():
    """Cliente HTTP da API com as tabelas recriadas a cada teste."""
    from fastapi.testclient import TestClient
    from sqlmodel import SQLModel

    from app import models  # noqa: F401  (registra as tabelas)
    from app.db import engine
    from app.main import app

    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    return TestClient(app)
