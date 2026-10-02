import sqlite3
from datetime import datetime
from ..config.configuration import DB_PATH
from ..constants.db.db_constants import CREATE_TABLE_QUERY

class SQLiteLogger:

    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute(CREATE_TABLE_QUERY)
        self.conn.commit()

    def log(self, prompt: str, response: str):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO chat_logs (timestamp, prompt, response) VALUES (?, ?, ?)",
            (datetime.utcnow().isoformat(), prompt, response)
        )
        self.conn.commit()