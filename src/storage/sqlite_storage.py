# src/storage/sqlite_storage.py
import sqlite3
from .base_storage import BaseStorage

class SQLiteStorage(BaseStorage):
    def __init__(self, db_file="osint.db"):
        self.conn = sqlite3.connect(db_file)

    def save(self, data):
        cursor = self.conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS github (repo TEXT, owner TEXT)")
        cursor.execute("INSERT INTO github (repo, owner) VALUES (?, ?)", (data["repo"], data["owner"]))
        self.conn.commit()
