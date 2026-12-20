import os
import threading
import tomllib
from datetime import datetime, timezone
from pathlib import Path

import trino
from fastapi import FastAPI, HTTPException

QUESTIONS = tomllib.loads(Path(os.environ["QUESTIONS_FILE"]).read_text())

app = FastAPI(title="eventify")
cache: dict[str, dict] = {}
lock = threading.Lock()


def run_query(sql: str) -> list[dict]:
    connection = trino.dbapi.connect(
        host=os.environ["TRINO_HOST"],
        port=int(os.environ["TRINO_PORT"]),
        user=os.environ["TRINO_USER"],
        catalog=os.environ["TRINO_CATALOG"],
        schema=os.environ["TRINO_SCHEMA"],
    )
    try:
        cursor = connection.cursor()
        cursor.execute(sql)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/batch")
def list_questions():
    return {
        name: {
            "description": question.get("description", ""),
            "cached_at": cache.get(name, {}).get("cached_at"),
        }
        for name, question in QUESTIONS.items()
    }


@app.get("/api/batch/{name}")
def answer(name: str):
    if name not in QUESTIONS:
        raise HTTPException(status_code=404, detail=f"Unknown question: {name}")
    with lock:
        if name not in cache:
            cache[name] = {
                "cached_at": datetime.now(timezone.utc).isoformat(),
                "rows": run_query(QUESTIONS[name]["sql"]),
            }
        return cache[name]

# todo streaming stuff


@app.post("/internal/gold-refreshed")
def gold_refreshed():
    with lock:
        cleared = sorted(cache)
        cache.clear()
    return {"cleared": cleared}