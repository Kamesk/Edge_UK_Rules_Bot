TABLE_NAME = "chat_logs"

CREATE_TABLE_QUERY = """
CREATE TABLE IF NOT EXISTS chat_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    prompt TEXT,
    response TEXT
)
"""