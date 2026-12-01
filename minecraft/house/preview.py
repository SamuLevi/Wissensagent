"""Small, dependency-light lexical preview store. No Neo4j or Chroma emulation."""
import json
import sqlite3
from .state import STATE, rows
from .models import PROFILE, lexical

class PreviewStores:
    def __init__(self,company):
        self.company=company
        self.con=sqlite3.connect(STATE/"preview.sqlite",timeout=30)
        self.con.execute("PRAGMA journal_mode=WAL")
        self.con.execute("""CREATE TABLE IF NOT EXISTS chunks(
            company TEXT, document_id TEXT, id TEXT PRIMARY KEY, version TEXT, payload TEXT, vector TEXT)""")
        self.con.execute("CREATE INDEX IF NOT EXISTS preview_doc ON chunks(company,document_id)")
        self.con.commit()
    def close(self):self.con.close()
    def purge(self,doc):
        self.con.execute("DELETE FROM chunks WHERE company=? AND document_id=?",(self.company,doc))
        self.con.commit()
    def document(self,doc,meta,kind):
        pass
    def write(self,ch,kind,claims,job):
        p=dict(ch,kind=kind)
        self.con.execute("INSERT OR REPLACE INTO chunks VALUES(?,?,?,?,?,?)",(self.company,ch["document_id"],ch["chunk_id"],ch["version"],json.dumps(p,ensure_ascii=False),json.dumps(lexical(ch["text"]))))
        self.con.commit()
    def ready(self):
        return {r["document_id"]:r["sha"] for r in rows("SELECT document_id,sha FROM documents WHERE company=? AND status='ready' AND profile=?",(self.company,PROFILE))}
    def search(self,query,job,limit=8):
        v=lexical(query);ready=self.ready();results=[]
        for doc,version,payload,vector in self.con.execute("SELECT document_id,version,payload,vector FROM chunks WHERE company=?",(self.company,)):
            if ready.get(doc)!=version:continue
            score=sum(a*b for a,b in zip(v,json.loads(vector)))
            if score>0.05:results.append((score,json.loads(payload)))
        results.sort(key=lambda r:(-r[0],r[1]["chunk_id"]))
        return [p for _,p in results[:limit]]
    def get_chunk(self,chunk_id):
        row=self.con.execute("SELECT document_id,version,payload FROM chunks WHERE company=? AND id=?",(self.company,chunk_id)).fetchone()
        return json.loads(row[2]) if row and self.ready().get(row[0])==row[1] else None
    def claims(self,ids):return []
    def related(self,ids):return []
