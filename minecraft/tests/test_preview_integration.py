"""Offline end-to-end: real files -> job -> index -> HTTP chat -> changed/deleted files."""
import os
import subprocess
import sys
from pathlib import Path

def test_local_roundtrip(tmp_path):
    base=tmp_path/"companies"
    company=base/"testco"
    company.mkdir(parents=True)
    (company/"policy.md").write_text("Hotelkosten dürfen 120 Euro nicht übersteigen.",encoding="utf-8")
    (company/"Gehalt.txt").write_text("Vertrauliche Datei",encoding="utf-8")
    env=dict(os.environ,DATA_ROOT=str(base),STATE_DIR=str(tmp_path/"state"),MODEL_MODE="local",STORE_MODE="sqlite",ALLOW_EXTERNAL_DATA="false",SRW_BRIDGE_URL="",INGEST_PREFIX="")
    code=r"""
from house.worker import enqueue,run
from house.state import claim_job,rows
from house.api import app
from fastapi.testclient import TestClient
from pathlib import Path
import os
def process():
    enqueue("testco","incremental")
    run(claim_job())
    assert rows("SELECT status FROM jobs ORDER BY created DESC LIMIT 1")[0]["status"]=="completed"
process()
with TestClient(app) as c:
    o=c.get("/api/overview/testco").json()
    assert {x["status"]:x["count"] for x in o["documents"]}=={"ready":1,"restricted":1}
    def ask():
        r=c.post("/api/chat",json={"company":"testco","question":"Welche Hotelkosten?"})
        assert r.status_code==200,r.text
        return r.json()
    a=ask()
    assert "120 Euro" in a["answer"] and a["sources"]
    old=a["sources"][0]["chunk_id"]
    p=Path(os.environ["DATA_ROOT"])/"testco"/"policy.md"
    p.write_text("Hotelkosten dürfen 180 Euro nicht übersteigen.",encoding="utf-8")
    process()
    assert "180 Euro" in ask()["answer"]
    assert c.get("/api/tools/get_chunk/testco/"+old).status_code==404
    p.unlink()
    process()
    assert ask()["sources"]==[]
"""
    subprocess.run([sys.executable,"-c",code],env=env,cwd=Path(__file__).resolve().parents[1],check=True)
