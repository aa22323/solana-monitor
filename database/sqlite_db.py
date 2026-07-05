import sqlite3
from pathlib import Path


class Database:

    def __init__(self):

        data_dir = Path("data")
        data_dir.mkdir(exist_ok=True)

        self.db_path = data_dir / "solana_monitor.db"

        self.conn = sqlite3.connect(self.db_path)

        self.cursor = self.conn.cursor()

        self.create_tables()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS slots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slot INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.commit()

    def insert_slot(self, slot):

        self.cursor.execute(
            "INSERT INTO slots(slot) VALUES(?)",
            (slot,)
        )

        self.conn.commit()

    def close(self):

        self.conn.close()