"""Wait for actual database connections; no model calls."""
import os
import time
from dotenv import load_dotenv
load_dotenv()
from neo4j import GraphDatabase
import chromadb

def main():
    deadline=time.monotonic()+120
    last=None
    while time.monotonic()<deadline:
        try:
            with GraphDatabase.driver(os.getenv("NEO4J_URI","bolt://localhost:7687"),auth=(os.getenv("NEO4J_USER","neo4j"),os.environ["NEO4J_PASSWORD"])) as driver:
                driver.verify_connectivity()
            chromadb.HttpClient(host=os.getenv("CHROMA_HOST","localhost"),port=int(os.getenv("CHROMA_PORT","8001"))).heartbeat()
            print("Neo4j und ChromaDB erreichbar.")
            return
        except Exception as e:
            last=type(e).__name__
            time.sleep(3)
    raise SystemExit("Datenbanken nicht erreichbar: "+str(last)+". Prüfe Docker und bestehendes Neo4j-Passwort.")

if __name__=="__main__":
    main()
