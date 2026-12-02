import sqlite3
from pathlib import Path

CAMINHO_DB = "fabrica.db"
CAMINHO_SCHEMA = "schema.sql"

# Apaga o banco antigo para recomeçar do zero
Path(CAMINHO_DB).unlink(missing_ok=True)

conexao = sqlite3.connect(CAMINHO_DB)

with open(CAMINHO_SCHEMA, "r", encoding="utf-8") as arquivo:
    comandos = arquivo.read()

conexao.executescript(comandos)
conexao.commit()
conexao.close()

print("Banco criado com sucesso.")