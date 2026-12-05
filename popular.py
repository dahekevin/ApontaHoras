import sqlite3

DB_PATH = "factory.db"

operators = [
    ("Carlos",),
    ("Mariana",),
    ("Lucia",),
    ("Jason",),
    ("Kevin",),
]

machines = [
    ("INJ-01",),
    ("INJ-02",),
    ("INJ-03",),
    ("INJ-04",),
]


# (code, operator_id, machine_id, equivalent_hours, scheduled_date)
programs = [
    ("P001", 1, 1, 3.50, "2026-12-02"),
    ("P002", 1, 1, 2.75, "2026-12-02"),
    ("P003", 1, 1, 3.25, "2026-12-02"),
    ("P004", 2, 2, 4.00, "2026-12-02"),
    ("P005", 2, 2, 2.50, "2026-12-02"),
    ("P006", 2, 2, 1.75, "2026-12-02"),
    ("P007", 3, 3, 5.00, "2026-12-02"),
    ("P008", 3, 3, 4.00, "2026-12-02"),
    ("P009", 4, 4, 3.00, "2026-12-02"),
    ("P010", 4, 4, 2.00, "2026-12-02"),
    ("P011", 4, 4, 2.75, "2026-12-02"),
    ("P012", 5, 1, 4.50, "2026-12-02"),
    ("P013", 5, 1, 3.50, "2026-12-02"),
    ("P014", 5, 1, 2.25, "2026-12-02"),
]

TAGS_BY_SCHEDULE = 3
CANCELED_TAGS = {"ET-0008"}

connection = sqlite3.connect(DB_PATH)
connection.execute("PRAGMA foreign_keys = ON")

connection.executemany("INSERT INTO operator (name) VALUES (?)", operators)
connection.executemany("INSERT INTO machine (code) VALUES (?)", machines)
connection.executemany(
    """
    INSERT INTO program
    (code, operator_id, machine_id, equivalent_hours, date_program)
    VALUES (?, ?, ?, ?, ?)
    """,
    programs
)

# Creates the tags: 3 by schedule, with codification ET-0001, ET-0002...
tags = []
count = 1
for program_id in range(1, len(programs) + 1):
    for _ in range(TAGS_BY_SCHEDULE):
        code = f"ET-{count:04d}"
        status = "canceled" if code in CANCELED_TAGS else "active"
        tags.append((code, program_id, status))
        count += 1

connection.executemany(
    "INSERT INTO tag (code, program_id, status) VALUES (?, ?, ?)",
    tags
)

connection.commit()
connection.close()

print(f"{len(operators)} operators, {len(machines)} machines, "
      f"{len(programs)} programs e {len(tags)} tags created.")