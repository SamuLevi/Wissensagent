from house.core import inventory,parse,chunks,digest,heuristic_type
from house.models import lexical

def test_inventory_and_markdown(tmp_path):
    p=tmp_path/"Richtlinie.md"
    p.write_text("---\ntitle: Test\n---\nHotelkosten maximal 150 Euro.",encoding="utf-8")
    a=list(inventory(tmp_path,"a"))[0]
    b=list(inventory(tmp_path,"b"))[0]
    assert a["sha"]==b["sha"] and a["document_id"]!=b["document_id"]
    meta,sections=parse(p)
    assert meta["title"]=="Test"
    assert heuristic_type(a,meta)=="policy"
    cs=list(chunks(a,sections))
    assert cs[0]["text"]=="Hotelkosten maximal 150 Euro."
    p.write_text("changed")
    assert list(inventory(tmp_path,"a"))[0]["sha"]!=a["sha"]

def test_chunk_overlap():
    d={"document_id":"doc","sha":"v","company":"a","path":"p"}
    text="a"*10000
    c=list(chunks(d,[("page 1",text)]))
    assert len({x["chunk_id"] for x in c})==len(c)
    assert c[-1]["offset"]+len(c[-1]["text"])==len(text)

def test_sensitive_path(tmp_path):
    (tmp_path/"Gehalt.txt").write_text("test")
    assert list(inventory(tmp_path,"a"))[0]["restricted"]

def test_local_vector():
    assert lexical("hotel hotel")==lexical("hotel hotel")
    assert len(lexical("hotel"))==384
