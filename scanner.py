import sqlite3

def read_tag(connection, tag_code):
    row_info = connection.execute("SELECT id, status FROM tag WHERE code = ?", (tag_code,)).fetchone()

    if row_info is None:
        return "unknown"
    
    tag_id, status = row_info

    if status == "canceled":
        return "canceled"
    
    try:
        connection.execute("INSERT INTO scanner_reading (tag_id) VALUES (?)", (tag_id,))
        connection.commit()
    except sqlite3.IntegrityError:
        return "duplicated"
    
    return "registered"
    