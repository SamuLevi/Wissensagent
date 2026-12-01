"""Local-only research portal. Production requires authentication and document ACLs."""
import os
import time
import uuid
from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from .state import ROOT, company_root, rows, usage
from .worker import enqueue
from .models import MODE, STORE_MODE
from .stores import open_stores
from .answer import answer_question
app=FastAPI(title="Minecraft Knowledge API")
class Job(BaseModel):
    company:str
    mode:str="inventory"
    max_files:int|None=Field(default=None,ge=1,le=100000)
    prefix:str|None=Field(default=None,max_length=500)
class Query(BaseModel):
    company:str
    question:str=Field(min_length=1,max_length=4000)
    limit:int=Field(default=8,ge=1,le=30)
    request_id:str|None=None
class GraphQuery(BaseModel):
    company:str
    chunk_ids:list[str]=Field(max_length=100)
def root(company):
    try:return company_root(company)
    except ValueError as e:raise HTTPException(404,str(e))
def stores(company):
    root(company)
    if MODE not in {"local","openai","ollama"}:raise HTTPException(409,"Indexing disabled: configure MODEL_MODE")
    return open_stores(company)
@app.get("/")
def home():
    return FileResponse(Path(__file__).parent/"portal.html")
@app.get("/api/companies")
def companies():
    return sorted(p.name for p in ROOT.iterdir() if p.is_dir() and not p.is_symlink() and not p.name.startswith(".")) if ROOT.is_dir() else []
@app.get("/api/overview/{company}")
def overview(company:str):
    root(company)
    return {"mode":MODE,"store_mode":STORE_MODE,"documents":rows("SELECT status,count(*) AS count FROM documents WHERE company=? GROUP BY status",(company,)),
            "formats":rows("SELECT format,count(*) AS count FROM documents WHERE company=? AND status!='deleted' GROUP BY format",(company,)),
            "jobs":rows("SELECT j.*, (SELECT count(*) FROM usage u WHERE u.request_id=j.id) AS calls, (SELECT sum(input_tokens) FROM usage u WHERE u.request_id=j.id) AS input_tokens, (SELECT sum(output_tokens) FROM usage u WHERE u.request_id=j.id) AS output_tokens, (SELECT sum(cost_usd) FROM usage u WHERE u.request_id=j.id) AS cost_usd, (SELECT count(*) FROM usage u WHERE u.request_id=j.id AND cost_usd IS NULL) AS unpriced FROM jobs j WHERE j.company=? ORDER BY j.created DESC LIMIT 20",(company,)),
            "usage":rows("SELECT component,model,count(*) AS calls,sum(input_tokens) AS input_tokens,sum(output_tokens) AS output_tokens,sum(cost_usd) AS cost_usd,sum(CASE WHEN cost_usd IS NULL THEN 1 ELSE 0 END) AS unpriced FROM usage WHERE company=? GROUP BY component,model",(company,))}
@app.get("/api/documents/{company}")
def documents(company:str,offset:int=0):
    root(company)
    return rows("SELECT document_id,path,format,size,status,detail,kind FROM documents WHERE company=? ORDER BY path LIMIT 100 OFFSET ?",(company,max(0,offset)))
@app.get("/api/usage/{company}")
def usage_detail(company:str,request_id:str|None=None):
    root(company)
    return rows("SELECT * FROM usage WHERE company=? AND (? IS NULL OR request_id=?) ORDER BY id DESC LIMIT 500",(company,request_id,request_id))
@app.post("/api/jobs",status_code=202)
def job(req:Job):
    try:return {"job_id":enqueue(req.company,req.mode,req.max_files,req.prefix)}
    except ValueError as e:raise HTTPException(400,str(e))
@app.post("/api/upload/{company}")
async def upload(company:str,files:list[UploadFile]=File(...)):
    directory=root(company)/"uploads"
    if directory.is_symlink():raise HTTPException(400,"Unsafe directory")
    directory.mkdir(exist_ok=True)
    names=[]
    for f in files:
        name=Path(f.filename or "file").name
        if name in {".",".."} or name.startswith("."):raise HTTPException(400,"Invalid name")
        target=directory/(uuid.uuid4().hex+"_"+name)
        try:
            with target.open("xb") as out:
                size=0
                while block:=await f.read(1024*1024):
                    size+=len(block)
                    if size>30_000_000:raise HTTPException(413,"File too large")
                    out.write(block)
        except Exception:
            target.unlink(missing_ok=True)
            raise
        finally:await f.close()
        names.append(target.name)
    jid=enqueue(company,"inventory" if MODE=="off" else "incremental",prefix="uploads")
    return {"files":names,"job_id":jid}
@app.post("/api/tools/search_chunks")
def search(req:Query):
    s=stores(req.company)
    try:return {"chunks":s.search(req.question,req.request_id or uuid.uuid4().hex,req.limit)}
    finally:s.close()
@app.get("/api/tools/get_chunk/{company}/{chunk_id}")
def get_chunk(company:str,chunk_id:str):
    s=stores(company)
    try:
        c=s.get_chunk(chunk_id)
        if c is None:raise HTTPException(404,"Not available")
        return c
    finally:s.close()
@app.post("/api/tools/search_claims")
def claims(req:GraphQuery):
    s=stores(req.company)
    try:return {"claims":s.claims(req.chunk_ids)}
    finally:s.close()
@app.post("/api/tools/get_related_knowledge")
def related(req:GraphQuery):
    s=stores(req.company)
    try:return {"claims":s.related(req.chunk_ids)}
    finally:s.close()
@app.post("/api/chat")
def chat(req:Query):
    root(req.company)
    request_id=uuid.uuid4().hex
    bridge=os.getenv("SRW_BRIDGE_URL")
    if bridge and MODE!="ollama":
        if os.getenv("ALLOW_EXTERNAL_DATA","false").lower()!="true":
            raise HTTPException(409,"External bridge not enabled")
        import httpx
        token=os.getenv("SRW_BRIDGE_TOKEN","")
        started=time.monotonic()
        try:
            response=httpx.post(bridge,json={"company":req.company,"question":req.question,"request_id":request_id},headers={"Authorization":"Bearer "+token},timeout=120)
            response.raise_for_status()
            result=response.json()
            if not isinstance(result.get("answer"),str):raise ValueError("Invalid response")
            # Verify returned evidence belongs to a currently visible chunk.
            s=stores(req.company)
            try:
                sources=[c for i in result.get("chunk_ids",[])[:30] if isinstance(i,str) and (c:=s.get_chunk(i))]
            finally:s.close()
            for u in result.get("usage",[]):
                usage(req.company,request_id,str(u["component"]),str(u["model"]),int(u["input_tokens"]),int(u["output_tokens"]),u.get("cost_usd"),time.monotonic()-started)
            return {"request_id":request_id,"mode":"srw","answer":result["answer"] if sources else "Keine überprüfbare Quelle erhalten.", "sources":sources}
        except Exception:
            raise HTTPException(502,"SRW bridge failed or returned invalid data")
    s=stores(req.company)
    try:
        return {"request_id":request_id,**answer_question(s,req.question,req.company,request_id,req.limit)}
    except Exception:
        raise HTTPException(502,"Standalone chat failed. Check model configuration and local services.")
    finally:s.close()
