"""Persistent job/manifest/usage store for a single local operator."""
import os
import sqlite3
import time
from pathlib import Path
from contextlib import contextmanager
from dotenv import load_dotenv
load_dotenv()
ROOT = Path(os.getenv("DATA_ROOT", "../data/companies")).resolve()
STATE = Path(os.getenv("STATE_DIR", "../.runtime")).resolve()
STATE.mkdir(parents=True, exist_ok=True)

@contextmanager
def db():
    con = sqlite3.connect(STATE/"house.sqlite", timeout=30)
    con.row_factory = sqlite3.Row
    try:
        con.execute("PRAGMA journal_mode=WAL")
        con.executescript("""
        CREATE TABLE IF NOT EXISTS documents(
          company TEXT, document_id TEXT PRIMARY KEY, path TEXT, sha TEXT, format TEXT,
          size INTEGER, status TEXT, detail TEXT, kind TEXT, modified REAL, profile TEXT);
        CREATE TABLE IF NOT EXISTS jobs(
          id TEXT PRIMARY KEY, company TEXT, mode TEXT, status TEXT,
          total INTEGER DEFAULT 0, done INTEGER DEFAULT 0, failed INTEGER DEFAULT 0,
          stage TEXT, error TEXT, created REAL, finished REAL, max_files INTEGER);
        CREATE TABLE IF NOT EXISTS usage(
          id INTEGER PRIMARY KEY, company TEXT, request_id TEXT, component TEXT, model TEXT,
          input_tokens INTEGER, output_tokens INTEGER, cost_usd REAL, duration REAL, created REAL);
        """)
        cols={r[1] for r in con.execute("PRAGMA table_info(jobs)")}
        if "prefix" not in cols:
            try:con.execute("ALTER TABLE jobs ADD COLUMN prefix TEXT")
            except sqlite3.OperationalError:
                if "prefix" not in {r[1] for r in con.execute("PRAGMA table_info(jobs)")}:raise
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()

def rows(sql, params=()):
    with db() as c:
        return [dict(r) for r in c.execute(sql, params)]

def execute(sql, params=()):
    with db() as c:
        c.execute(sql, params)

def usage(company, request_id, component, model, input_tokens, output_tokens, cost, duration):
    execute("INSERT INTO usage(company,request_id,component,model,input_tokens,output_tokens,cost_usd,duration,created) VALUES(?,?,?,?,?,?,?,?,?)",
            (company, request_id, component, model, input_tokens, output_tokens, cost, duration, time.time()))

def company_root(company):
    if not company or company in {".",".."} or "/" in company or "\\" in company:
        raise ValueError("Invalid company")
    p = (ROOT/company).resolve()
    if p.parent != ROOT or not p.is_dir():
        raise ValueError("Unknown company")
    return p

def claim_job():
    with db() as c:
        c.execute("BEGIN IMMEDIATE")
        if c.execute("SELECT 1 FROM jobs WHERE status='running'").fetchone():
            return None
        row = c.execute("SELECT * FROM jobs WHERE status='queued' ORDER BY created LIMIT 1").fetchone()
        if row:
            c.execute("UPDATE jobs SET status='running', stage='inventory' WHERE id=?", (row["id"],))
            return dict(row)
        return None
