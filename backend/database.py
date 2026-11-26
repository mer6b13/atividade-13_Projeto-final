import sqlite3
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Caminho do banco de dados
DATABASE = Path(
    os.environ.get("DATABASE_PATH", BASE_DIR / "estoque.db")
)


def conectar():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)

    conexao = sqlite3.connect(DATABASE)
    conexao.row_factory = sqlite3.Row

    return conexao


def criar_tabela():
    conexao = conectar()

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            quantidade INTEGER NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()