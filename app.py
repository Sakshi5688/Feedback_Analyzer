import csv, io, json, sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel, Field

from analyzer import analyze

BASE = Path(__file__).parent
DB = BASE / "feedback.db"
app = FastAPI(title="Feedback Analyzer")


def query(sql, args=()):
    with closing(sqlite3.connect(DB)) as con, con:
        con.row_factory = sqlite3.Row
        return [dict(r) for r in con.execute(sql, args).fetchall()]


query("CREATE TABLE IF NOT EXISTS feedback (id INTEGER PRIMARY KEY, created TEXT, text TEXT, result TEXT)")


class Request(BaseModel):
    feedback: str = Field(min_length=1, max_length=4000)


def rows():
    return [{"id": r["id"], "created": r["created"], "text": r["text"], **json.loads(r["result"])}
            for r in query("SELECT * FROM feedback ORDER BY id DESC")]


@app.get("/")
def home():
    return FileResponse(BASE / "static" / "index.html")


@app.post("/api/analyze")
def run(req: Request):
    text = req.feedback.strip()
    if not text:
        raise HTTPException(422, "Feedback is empty.")
    try:
        result = analyze(text)
    except Exception as e:
        raise HTTPException(502, f"Analysis failed. Check your Groq API key and internet, or that Ollama is running. ({e})")
    query("INSERT INTO feedback (created, text, result) VALUES (?,?,?)",
          (datetime.now().isoformat(timespec="seconds"), text, result.model_dump_json()))
    return rows()[0]


@app.get("/api/history")
def history():
    return rows()


@app.delete("/api/history")
def clear():
    query("DELETE FROM feedback")
    return {"ok": True}


@app.get("/api/export")
def export():
    cols = ["created", "text", "sentiment", "score", "emotion", "urgency", "category",
            "summary", "key_issues", "action_items", "suggested_reply"]
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(cols)
    for r in rows():
        vals = ["; ".join(r[c]) if isinstance(r[c], list) else str(r[c]) for c in cols]
        # stop spreadsheet formula injection
        w.writerow(["'" + v if v.startswith(("=", "+", "-", "@")) else v for v in vals])
    return Response("\ufeff" + out.getvalue(), media_type="text/csv",
                    headers={"Content-Disposition": "attachment; filename=feedback.csv"})
