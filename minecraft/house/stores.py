"""Neo4j + Chroma linked by company, document version and chunk ID."""
import json
import os
from .core import digest
from .models import PROFILE, embed
from .state import rows

class Stores:
    def __init__(self, company):
        import chromadb
        from neo4j import GraphDatabase
        self.company = company
        self.graph = GraphDatabase.driver(os.getenv("NEO4J_URI","bolt://localhost:7687"),auth=(os.getenv("NEO4J_USER","neo4j"),os.environ["NEO4J_PASSWORD"]))
        self.chroma = chromadb.HttpClient(host=os.getenv("CHROMA_HOST","localhost"),port=int(os.getenv("CHROMA_PORT","8001")))
        self.col = self.chroma.get_or_create_collection("house_"+digest(company+"|"+PROFILE)[:40], embedding_function=None)
        for label in ("Company","Source","Document","Chunk","Claim","Term"):
            self.graph.execute_query(f"CREATE CONSTRAINT house_{label.lower()} IF NOT EXISTS FOR (n:{label}) REQUIRE n.id IS UNIQUE")
    def close(self):
        self.graph.close()
    def purge(self, doc):
        self.col.delete(where={"document_id":doc})
        self.graph.execute_query("""
        MATCH (d:Document {id:$id,company:$company})
        OPTIONAL MATCH (d)-[:CONTAINS]->(k:Chunk)
        OPTIONAL MATCH (k)<-[:SUPPORTED_BY]-(c:Claim)
        WITH d,collect(DISTINCT k) AS ks,collect(DISTINCT c) AS cs
        FOREACH (c IN cs | DETACH DELETE c)
        FOREACH (k IN ks | DETACH DELETE k)
        DETACH DELETE d
        """,id=doc,company=self.company)
        self.graph.execute_query("MATCH (t:Term {company:$company}) WHERE NOT (t)--() DELETE t",company=self.company)
    def document(self, doc, meta, kind):
        self.graph.execute_query("""
        MERGE (co:Company {id:$company})
        MERGE (s:Source {id:$source_id}) SET s.company=$company,s.name=$source
        MERGE (co)-[:HAS_SOURCE]->(s)
        MERGE (d:Document {id:$id}) SET d.company=$company,d.path=$path,d.version=$version,d.kind=$kind,d.metadata=$meta
        MERGE (s)-[:HAS_DOCUMENT]->(d)
        """,company=self.company,source_id=digest(self.company+"|"+doc["source_system"]),source=doc["source_system"],id=doc["document_id"],path=doc["path"],version=doc["sha"],kind=kind,meta=json.dumps(meta,ensure_ascii=False))
    def write(self, ch, kind, claims, job):
        v = embed(ch["text"],self.company,job)
        self.col.upsert(ids=[ch["chunk_id"]],documents=[ch["text"]],embeddings=[v],metadatas=[{k:ch[k] for k in ("company","document_id","version","path","locator","offset")} | {"kind":kind}])
        self.graph.execute_query("""
        MATCH (d:Document {id:$doc,company:$company})
        MERGE (k:Chunk {id:$id}) SET k.company=$company,k.locator=$locator,k.offset=$offset,k.version=$version,k.kind=$kind
        MERGE (d)-[:CONTAINS]->(k)
        """,doc=ch["document_id"],company=self.company,id=ch["chunk_id"],locator=ch["locator"],offset=ch["offset"],version=ch["version"],kind=kind)
        for i, c in enumerate(claims):
            cid = digest(ch["chunk_id"]+"|"+str(i)+"|"+PROFILE)
            # Name matching is only a candidate connection, not proof of identity.
            sid = digest(self.company+"|"+c["subject"].casefold().strip())
            oid = digest(self.company+"|"+c["object"].casefold().strip())
            self.graph.execute_query("""
            MATCH (k:Chunk {id:$chunk,company:$company})
            MERGE (c:Claim {id:$id}) SET c += $props,c.company=$company
            MERGE (c)-[:SUPPORTED_BY]->(k)
            MERGE (s:Term {id:$sid}) SET s.company=$company,s.name=$subject
            MERGE (o:Term {id:$oid}) SET o.company=$company,o.name=$object
            MERGE (c)-[:SUBJECT]->(s)
            MERGE (c)-[:OBJECT]->(o)
            """,chunk=ch["chunk_id"],company=self.company,id=cid,props=c,sid=sid,oid=oid,subject=c["subject"],object=c["object"])
    def ready(self):
        return {r["document_id"]:r["sha"] for r in rows("SELECT document_id,sha FROM documents WHERE company=? AND status='ready' AND profile=?",(self.company,PROFILE))}
    def search(self, query, job, limit=8):
        if not self.col.count():
            return []
        r = self.col.query(query_embeddings=[embed(query,self.company,job)],n_results=min(self.col.count(),limit*5))
        ready = self.ready()
        return [dict(chunk_id=i,text=t,**m) for i,t,m in zip(r["ids"][0],r["documents"][0],r["metadatas"][0]) if ready.get(m["document_id"])==m["version"]][:limit]
    def get_chunk(self, chunk_id):
        r = self.col.get(ids=[chunk_id],include=["documents","metadatas"])
        if not r["ids"]:
            return None
        m = r["metadatas"][0]
        if self.ready().get(m["document_id"]) != m["version"]:
            return None
        return dict(chunk_id=chunk_id,text=r["documents"][0],**m)
    def claims(self, ids):
        result,_,_ = self.graph.execute_query("""
        MATCH (d:Document {company:$company})-[:CONTAINS]->(k:Chunk)<-[:SUPPORTED_BY]-(c:Claim)
        WHERE k.id IN $ids
        RETURN properties(c) AS claim,k.id AS chunk_id,d.id AS document_id,d.version AS version,d.path AS path,d.kind AS document_type
        LIMIT 150
        """,company=self.company,ids=ids)
        ready = self.ready()
        return [dict(r) for r in result if ready.get(r["document_id"])==r["version"]]
    def related(self, ids):
        result,_,_ = self.graph.execute_query("""
        MATCH (d:Document {company:$company})-[:CONTAINS]->(k:Chunk)<-[:SUPPORTED_BY]-(c:Claim)-[:SUBJECT|OBJECT]->(t:Term)
        WHERE k.id IN $ids
        MATCH (t)<-[:SUBJECT|OBJECT]-(other:Claim)-[:SUPPORTED_BY]->(ok:Chunk)<-[:CONTAINS]-(od:Document {company:$company})
        WHERE NOT ok.id IN $ids
        RETURN DISTINCT properties(other) AS claim,ok.id AS chunk_id,od.id AS document_id,od.version AS version,od.path AS path,od.kind AS document_type,t.name AS candidate_term
        LIMIT 100
        """,company=self.company,ids=ids)
        ready = self.ready()
        return [dict(r) for r in result if ready.get(r["document_id"])==r["version"]]

def open_stores(company):
    from .models import MODE, STORE_MODE
    if STORE_MODE=="sqlite":
        if MODE!="local":
            raise ValueError("SQLite preview is local-only; use STORE_MODE=dual for real knowledge graph")
        from .preview import PreviewStores
        return PreviewStores(company)
    if STORE_MODE!="dual":
        raise ValueError("Unknown STORE_MODE")
    return Stores(company)
