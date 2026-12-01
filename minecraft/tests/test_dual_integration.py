"""Real Neo4j + Chroma services, deterministic test embeddings and fixture claims."""
import os
import subprocess
import sys
from pathlib import Path
import pytest

@pytest.mark.skipif(os.getenv("RUN_DUAL_TEST")!="1",reason="requires local Docker services")
def test_dual_roundtrip(tmp_path):
    base=tmp_path/"companies"
    company=base/"dualtest"
    company.mkdir(parents=True)
    (company/"policy.md").write_text("Hotelkosten dürfen 120 Euro nicht übersteigen.",encoding="utf-8")
    (company/"faq.md").write_text("Hotelkosten sind bei Dienstreisen abzurechnen.",encoding="utf-8")
    env=dict(os.environ,DATA_ROOT=str(base),STATE_DIR=str(tmp_path/"state"),MODEL_MODE="local",STORE_MODE="dual",ALLOW_EXTERNAL_DATA="false",SRW_BRIDGE_URL="",INGEST_PREFIX="")
    code=r"""
from house.worker import enqueue,run
from house.state import claim_job,rows
import house.worker as worker
from house.stores import Stores
from house.api import app
from fastapi.testclient import TestClient
from pathlib import Path
import os

def fake_extract(ch,meta,kind,job):
    return "policy",[{"subject":"Hotelkosten","predicate":"Regel","object":ch["text"],"claim_type":"rule","evidence":ch["text"]}]
worker.extract=fake_extract
def process():
    enqueue("dualtest","incremental")
    run(claim_job())
    j=rows("SELECT * FROM jobs ORDER BY created DESC LIMIT 1")[0]
    assert j["status"]=="completed",j
try:
    process()
    with TestClient(app) as c:
        r=c.post("/api/tools/search_chunks",json={"company":"dualtest","question":"Hotelkosten"})
        assert r.status_code==200,r.text
        found=r.json()["chunks"]
        assert len(found)==2,found
        policy=next(x for x in found if x["path"]=="policy.md")
        ids=[policy["chunk_id"]]
        r=c.post("/api/tools/search_claims",json={"company":"dualtest","chunk_ids":ids})
        assert r.status_code==200,r.text
        assert r.json()["claims"][0]["claim"]["subject"]=="Hotelkosten"
        r=c.post("/api/tools/get_related_knowledge",json={"company":"dualtest","chunk_ids":ids})
        assert r.status_code==200,r.text
        assert any(x["path"]=="faq.md" for x in r.json()["claims"])
        r=c.post("/api/chat",json={"company":"dualtest","question":"Welche Hotelkosten?"})
        assert r.status_code==200,r.text
        assert "120 Euro" in r.json()["answer"]
        (Path(os.environ["DATA_ROOT"])/"dualtest"/"policy.md").unlink()
        process()
        assert c.get("/api/tools/get_chunk/dualtest/"+ids[0]).status_code==404
finally:
    s=Stores("dualtest")
    try:
        for d in rows("SELECT document_id FROM documents WHERE company='dualtest'"):
            s.purge(d["document_id"])
    finally:
        s.close()
"""
    subprocess.run([sys.executable,"-c",code],env=env,cwd=Path(__file__).resolve().parents[1],check=True)
