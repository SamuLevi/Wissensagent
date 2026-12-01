"""Interactive local configuration. Secrets are never printed or committed."""
import getpass
import os
import secrets
from pathlib import Path
from dotenv import dotenv_values, set_key

def main():
    path=Path(".env")
    if not path.exists():
        path.write_text(Path(".env.example").read_text(encoding="utf-8"),encoding="utf-8")
    path.chmod(0o600)
    conf=dotenv_values(path)
    if not conf.get("NEO4J_PASSWORD") or conf["NEO4J_PASSWORD"]=="replace-with-local-password":
        set_key(str(path),"NEO4J_PASSWORD",secrets.token_urlsafe(24))
    key=os.environ.get("OPENAI_API_KEY") or conf.get("OPENAI_API_KEY")
    if not key:
        key=getpass.getpass("OpenAI API-Schlüssel (Eingabe bleibt unsichtbar): ").strip()
        if not key:
            raise SystemExit("Kein API-Schlüssel eingegeben.")
        set_key(str(path),"OPENAI_API_KEY",key)
    if conf.get("ALLOW_EXTERNAL_DATA")!="true":
        print("Im KI-Modus werden ausgewählte Dokumenttexte und Chatfragen an die OpenAI API übertragen.")
        print("Nur fiktive oder ausdrücklich freigegebene Daten verwenden. Modellaufrufe verursachen Kosten.")
        if input("Einverstanden? Tippe JA: ").strip()!="JA":
            raise SystemExit("Abgebrochen; externe Verarbeitung nicht freigegeben.")
    for name,value in {"MODEL_MODE":"openai","STORE_MODE":"dual","ALLOW_EXTERNAL_DATA":"true","SRW_BRIDGE_URL":"","DATA_ROOT":"../data/companies","STATE_DIR":"../.runtime/dual"}.items():
        set_key(str(path),name,value)
    print("Lokale Konfiguration gespeichert. Der Schlüssel bleibt in .env bzw. deiner Umgebung.")

if __name__=="__main__":
    main()
