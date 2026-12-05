import sqlite3
from collections import Counter
from scanner import read_tag

DB_PATH = "factory.db"

connection = sqlite3.connect(DB_PATH)

scannings = [
    "ET-0001", "ET-0002", "ET-0003",    # P001 finished (Carlos)
    "ET-0001",                          # repeted on purpose
    "ET-0004", "ET-0005", "ET-0006",    # P002 finished (Carlos)
    "ET-0007",                          # P003, first box
    "ET-0008",                          # canceled tag
    "ET-0009",                          # P003, third box
    "ET-9999",                          # code doesn't exist
    "ET-0010", "ET-0010",               # P004 (Marina), read twice
]

connection.execute("PRAGMA foreign_keys = ON")

connection.execute("DELETE FROM scanner_reading")
connection.commit()

results = Counter()

for code in scannings:
    result = read_tag(connection, code)
    results[result] += 1
    print(f"{code} > {result}")

print()
print("Summary:", dict(results))

database_total = connection.execute("SELECT COUNT(*) FROM scanner_reading").fetchone()[0]
print("Scannings recorded on the base: ", database_total)

connection.close()