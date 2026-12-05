import sqlite3

DB_PATH = "factory.db"

connection = sqlite3.connect(DB_PATH)

query = """
    SELECT o.name, SUM(p.equivalent_hours) AS total_hours
    FROM program p
    JOIN operator o ON o.id = p.operator_id
    GROUP BY o.id
    ORDER BY o.id
"""

for name, sum_hours in connection.execute(query):
    minute = (sum_hours - int(sum_hours)) * 0.6
    total_hours_corrected = int(sum_hours) + minute
    print(f"Operator {name} finished a total of {total_hours_corrected:.2f}h.")

connection.close()