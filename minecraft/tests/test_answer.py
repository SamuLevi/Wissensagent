from house.answer import valid_answer,local_answer,NO_EVIDENCE

def test_invalid_citation():
    assert valid_answer({"insufficient":False,"parts":[{"text":"Test","sources":[2]}]},[{"text":"A"}])==(NO_EVIDENCE,[])

def test_grounded_labels():
    answer,sources=valid_answer({"insufficient":False,"parts":[{"text":"Test","sources":[1]}]},[{"text":"A"}])
    assert answer=="Test [1]" and sources[0]["citation"]==1

def test_extractive():
    answer,sources=local_answer("Welche Hotelkosten?",[{"text":"Hotelkosten maximal 150 Euro."}])
    assert "150 Euro" in answer and len(sources)==1
    assert local_answer("Katzen?",[{"text":"Hotelkosten maximal 150 Euro."}])==(NO_EVIDENCE,[])
