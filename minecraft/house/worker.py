"""Durable job queue: run once via cron, or run continuously during development."""
import argparse
import json
import time
import uuid
from collections import Counter
from .core import inventory,parse,chunks,heuristic_type,SENSITIVE,file_digest
from .state import company_root,rows,execute,claim_job
from .models import MODE,PROFILE,STORE_MODE,extract
from .stores import open_stores
import os
import fcntl
from .state import STATE, db

def enqueue(company, mode="inventory", max_files=None, prefix=None):
    company_root(company)
    if mode not in {"inventory","incremental","full"}:
        raise ValueError("Invalid mode")
    if mode!="inventory" and MODE not in {"local","openai","ollama"}:
        raise ValueError("Select MODEL_MODE before indexing")
    if mode!="inventory" and STORE_MODE=="sqlite" and MODE!="local":
        raise ValueError("SQLite preview needs MODEL_MODE=local")
    if mode!="inventory" and MODE=="openai" and (not os.getenv("OPENAI_API_KEY") or os.getenv("ALLOW_EXTERNAL_DATA","false").lower()!="true"):
        raise ValueError("Enable external processing and configure OPENAI_API_KEY first")
    if max_files is not None and not 1<=max_files<=100000:
        raise ValueError("Invalid file limit")
    if prefix is not None:
        prefix=prefix.strip().strip("/")
        if any(part in {"..","."} for part in prefix.split("/")) or "\\" in prefix:
            raise ValueError("Invalid folder prefix")
    job = uuid.uuid4().hex
    execute("INSERT INTO jobs(id,company,mode,status,stage,created,max_files,prefix) VALUES(?,?,?,'queued','queued',?,?,?)",(job,company,mode,time.time(),max_files,prefix))
    return job

def save(doc,status,detail="",kind="unknown",profile=""):
    execute("""INSERT OR REPLACE INTO documents(company,document_id,path,sha,format,size,status,detail,kind,modified,profile)
    VALUES(?,?,?,?,?,?,?,?,?,?,?)""",(doc["company"],doc["document_id"],doc["path"],doc["sha"],doc["format"],doc["size"],status,detail,kind,doc["modified"],profile))

def run(job):
    jid, company = job["id"],job["company"]
    root = company_root(company)
    store = None
    try:
        docs = list(inventory(root,company))
        previous = {r["document_id"]:r for r in rows("SELECT * FROM documents WHERE company=?",(company,))}
        seen = {d["document_id"] for d in docs}
        for old in previous.values():
            if old["document_id"] not in seen:
                execute("UPDATE documents SET status='deleted' WHERE document_id=?",(old["document_id"],))
        # Invalidate all changed/restricted documents before exposing results or processing a limited batch.
        for d in docs:
            old=previous.get(d["document_id"])
            if d["restricted"]:
                save(d,"restricted","path quarantine")
            elif not d["supported"]:
                save(d,"unsupported","parser not supported")
            elif not old or old["sha"]!=d["sha"] or old["status"]=="deleted":
                save(d,"inventoried")
        if job["mode"]=="inventory":
            execute("UPDATE jobs SET total=?,done=?,stage='inventory complete',status='completed',finished=? WHERE id=?",(len(docs),len(docs),time.time(),jid))
            return
        store = open_stores(company)
        active = {r["document_id"]:r for r in rows("SELECT * FROM documents WHERE company=?",(company,))}
        # Purge non-queryable records from the current store where possible.
        for old in active.values():
            if old["status"] in {"deleted","restricted","unsupported"}:
                store.purge(old["document_id"])
        todo = [d for d in docs if d["supported"] and not d["restricted"] and (job["mode"]=="full" or active[d["document_id"]]["status"]!="ready" or active[d["document_id"]]["profile"]!=PROFILE)]
        prefix=(job.get("prefix") if job.get("prefix") is not None else os.getenv("INGEST_PREFIX","")).strip().strip("/")
        if prefix:
            todo=[d for d in todo if d["path"]==prefix or d["path"].startswith(prefix+"/")]
        if job["max_files"]:
            todo=todo[:job["max_files"]]
        execute("UPDATE jobs SET total=?,stage='processing' WHERE id=?",(len(todo),jid))
        failures=0
        max_calls=int(os.getenv("MAX_MODEL_CALLS_PER_JOB","400"))
        max_chunks=int(os.getenv("MAX_CHUNKS_PER_DOCUMENT","80"))
        for i,d in enumerate(todo,1):
            kind="unknown"
            try:
                save(d,"processing")
                store.purge(d["document_id"])
                p=root/d["path"]
                if p.stat().st_size>30_000_000:
                    raise ValueError("file exceeds prototype limit")
                meta,sections=parse(p)
                if meta.get("ocr_needed") or not sections:
                    raise ValueError("empty or scan needs OCR")
                if SENSITIVE.search(json.dumps(meta,ensure_ascii=False)) or any(SENSITIVE.search(t) for _,t in sections):
                    raise PermissionError("content quarantine")
                kind=heuristic_type(d,meta)
                parts=list(chunks(d,sections))
                if len(parts)>max_chunks:
                    raise ValueError("document exceeds chunk limit")
                if MODE in {"openai","ollama"}:
                    used=rows("SELECT count(*) AS n FROM usage WHERE request_id=?",(jid,))[0]["n"]
                    if used+2*len(parts)>max_calls:
                        save(d,"inventoried","model call limit reached; resume with incremental job")
                        execute("UPDATE jobs SET status='paused',stage='model call limit',finished=? WHERE id=?",(time.time(),jid))
                        return
                store.document(d,meta,kind)
                kinds=Counter()
                for ch in parts:
                    ctype,claims=extract(ch,meta,kind,jid)
                    kinds[ctype]+=1
                    store.write(ch,ctype,claims,jid)
                known=[(k,n) for k,n in kinds.items() if k!="unknown"]
                if known:
                    kind=max(known,key=lambda x:x[1])[0]
                store.document(d,meta,kind)
                if file_digest(p)!=d["sha"]:
                    raise ValueError("file changed during processing")
                save(d,"ready",kind=kind,profile=PROFILE)
            except Exception as e:
                failures+=1
                save(d,"restricted" if isinstance(e,PermissionError) else "error",type(e).__name__)
                try:
                    store.purge(d["document_id"])
                except Exception:
                    pass
            execute("UPDATE jobs SET done=?,failed=? WHERE id=?",(i,failures,jid))
        execute("UPDATE jobs SET status=?,stage='finished',finished=? WHERE id=?",("partial" if failures else "completed",time.time(),jid))
    except Exception as e:
        execute("UPDATE jobs SET status='failed',error=?,finished=? WHERE id=?",(type(e).__name__,time.time(),jid))
    finally:
        if store:
            store.close()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--once",action="store_true")
    parser.add_argument("--enqueue",metavar="COMPANY")
    parser.add_argument("--mode",choices=["inventory","incremental","full"],default="inventory")
    parser.add_argument("--limit",type=int)
    parser.add_argument("--prefix")
    parser.add_argument("--queue-only",action="store_true")
    args=parser.parse_args()
    if args.enqueue:
        print(enqueue(args.enqueue,args.mode,args.limit,args.prefix))
    if args.queue_only:
        return
    with (STATE/"worker.lock").open("a") as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise SystemExit("A worker is already running")
        with db() as c:
            c.execute("UPDATE jobs SET status='interrupted',stage='worker restarted',finished=? WHERE status='running'",(time.time(),))
            c.execute("UPDATE documents SET status='inventoried' WHERE status='processing'")
        while True:
            job=claim_job()
            if job:
                run(job)
            if args.once:
                return
            if not job:
                time.sleep(2)

if __name__=="__main__":
    main()
