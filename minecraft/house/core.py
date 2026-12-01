"""Common document model, inventory, parser and chunker. No external model calls."""
import csv
import hashlib
import io
import json
import re
from collections import Counter
from email import policy
from email.parser import BytesParser
from pathlib import Path
import yaml

TEXT_EXT = {".md", ".txt", ".csv", ".tsv", ".json", ".jsonl", ".xml", ".log", ".yaml", ".yml", ".py", ".sql", ".js", ".ts", ".ini", ".toml"}
FORMATS = TEXT_EXT | {".eml", ".html", ".htm", ".pdf", ".docx", ".xlsx", ".pptx"}
# Conservative quarantine for the research demo, NOT a production ACL.
SENSITIVE = re.compile(r"personal|gehalt|salary|payroll|lohn|krank|private|passwort|password|credential|secret|iban|bankkonto|steuer-id|steueridentifikations|sozialversicherung", re.I)

def digest(value):
    return hashlib.sha256(value.encode("utf-8") if isinstance(value, str) else value).hexdigest()

def file_digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def inventory(root, company):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("Company directory missing")
    for p in sorted(root.rglob("*")):
        if p.is_symlink() or not p.is_file() or any(x.startswith(".") for x in p.relative_to(root).parts):
            continue
        if not p.resolve().is_relative_to(root):
            continue
        rel = p.relative_to(root).as_posix()
        st = p.stat()
        yield dict(company=company, document_id=digest(company+"|"+rel), path=rel,
                   source_system="/".join(rel.split("/")[:2]) if rel.startswith("share/") and rel.count("/")>=2 else rel.split("/")[0], format=p.suffix.lower(), size=st.st_size,
                   modified=st.st_mtime, sha=file_digest(p),
                   supported=p.suffix.lower() in FORMATS, restricted=bool(SENSITIVE.search(rel)))

def read_text(p):
    # Avoid silently replacing undecodable data.
    try:
        return p.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return p.read_text(encoding="cp1252")

def markdown(text):
    meta = {}
    if text.startswith("---\n"):
        parts = text.split("\n---", 1)
        if len(parts) == 2:
            try:
                raw = yaml.safe_load(parts[0][4:])
                if isinstance(raw, dict):
                    meta = json.loads(json.dumps(raw, default=str))
                    text = parts[1].lstrip("\n")
            except yaml.YAMLError:
                pass
    return meta, text

def parse(path):
    """Return original extracted sections with locators; preserve metadata separately."""
    p = Path(path)
    ext = p.suffix.lower()
    meta, sections = {}, []
    if ext in TEXT_EXT:
        text = read_text(p)
        if ext == ".md":
            meta, text = markdown(text)
        # Keep headings and original row order; no invented semantics.
        sections = [("text", text)]
    elif ext == ".eml":
        msg = BytesParser(policy=policy.default).parsebytes(p.read_bytes())
        meta = {k: str(msg.get(k, "")) for k in ("Subject", "From", "To", "Date", "Message-ID", "In-Reply-To", "References")}
        meta["attachments"] = [part.get_filename() for part in msg.iter_attachments()]
        body = msg.get_body(preferencelist=("plain", "html"))
        if body:
            text = body.get_content()
            if body.get_content_type() == "text/html":
                from bs4 import BeautifulSoup
                text = BeautifulSoup(text, "html.parser").get_text("\n")
            sections = [("message body", meta["Subject"]+"\n"+text)]
    elif ext in {".html", ".htm"}:
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(read_text(p), "html.parser")
        for el in soup(["script", "style", "nav", "footer"]):
            el.decompose()
        sections = [("HTML", soup.get_text("\n", strip=True))]
    elif ext == ".pdf":
        from pypdf import PdfReader
        sections = [(f"page {i+1}", page.extract_text() or "") for i, page in enumerate(PdfReader(p).pages)]
        if any(not t.strip() for _, t in sections):
            meta["ocr_needed"] = True
    elif ext == ".docx":
        from docx import Document
        doc = Document(p)
        sections = [("paragraphs", "\n".join(x.text for x in doc.paragraphs))]
        for i, table in enumerate(doc.tables):
            sections.append((f"table {i+1}", "\n".join(" | ".join(c.text for c in r.cells) for r in table.rows)))
    elif ext == ".xlsx":
        from openpyxl import load_workbook
        wb = load_workbook(p, read_only=True, data_only=True)
        try:
            for sheet in wb:
                for i, row in enumerate(sheet.values, 1):
                    sections.append((f"{sheet.title} row {i}", " | ".join("" if x is None else str(x) for x in row)))
        finally:
            wb.close()
    elif ext == ".pptx":
        from pptx import Presentation
        for i, slide in enumerate(Presentation(p).slides, 1):
            sections.append((f"slide {i}", "\n".join(s.text for s in slide.shapes if s.has_text_frame)))
    else:
        raise ValueError("Unsupported format")
    return meta, [(loc, t) for loc, t in sections if t.strip()]

def chunks(doc, sections, size=2400, overlap=240):
    if not 0 <= overlap < size:
        raise ValueError("Invalid chunk size")
    for idx, (loc, text) in enumerate(sections):
        start = 0
        while start < len(text):
            end = min(start+size, len(text))
            if end < len(text):
                cut = text.rfind("\n", start+size//2, end)
                if cut > start+overlap:
                    end = cut
            piece = text[start:end]
            if piece.strip():
                yield dict(chunk_id=digest(f"{doc['document_id']}|{doc['sha']}|{idx}|{start}"),
                           document_id=doc["document_id"], company=doc["company"],
                           version=doc["sha"], path=doc["path"], locator=loc, offset=start, text=piece)
            if end == len(text):
                break
            start = end-overlap

def heuristic_type(doc, meta):
    hint = (str(meta.get("document_type", ""))+" "+str(meta.get("title", ""))+" "+doc["path"]).lower()
    for terms, kind in [
        (("richtlinie","policy","richtlinien"), "policy"), (("faq",), "faq"),
        (("vertrag","contract"), "contract"), (("organigramm","organization"), "organization"),
        (("prozess","arbeitsanweisung","procedure"), "procedure"), (("protokoll","minutes"), "minutes"),
        (("interview",), "interview"), (("vorlage","template"), "template")]:
        if any(x in hint for x in terms):
            return kind
    return "email" if doc["format"] == ".eml" else "unknown"
