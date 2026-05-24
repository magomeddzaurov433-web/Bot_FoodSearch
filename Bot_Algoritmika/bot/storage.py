from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(slots=True)
class SearchLogRecord:
    user_id: int
    username: str
    query_hash: str
    query_preview: str
    input_kind: str
    result_kind: str
    best_marketplace: str | None
    best_price: float | None


class SearchLogRepository:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path

    def init(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS search_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts_utc TEXT NOT NULL,
                    user_id INTEGER NOT NULL,
                    username TEXT NOT NULL,
                    query_hash TEXT NOT NULL,
                    query_preview TEXT NOT NULL,
                    input_kind TEXT NOT NULL,
                    result_kind TEXT NOT NULL,
                    best_marketplace TEXT,
                    best_price REAL
                )
                """
            )
            conn.commit()

    def save(self, record: SearchLogRecord) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO search_logs (
                    ts_utc, user_id, username, query_hash, query_preview, input_kind, result_kind, best_marketplace, best_price
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    datetime.now(tz=timezone.utc).isoformat(),
                    record.user_id,
                    record.username,
                    record.query_hash,
                    record.query_preview,
                    record.input_kind,
                    record.result_kind,
                    record.best_marketplace,
                    record.best_price,
                ),
            )
            conn.commit()
