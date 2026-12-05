import sqlite3
from pathlib import Path

DB_PATH = "factory.db"
SCHEMA_PATH = "schema.sql"

# Erases the old base to start from zero
Path(DB_PATH).unlink(missing_ok=True)

connection = sqlite3.connect(DB_PATH)

with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    commands = file.read()

connection.executescript(commands)
connection.commit()
connection.close()

print("Datebase created successfully.")