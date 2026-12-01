from house import models

def test_local_json_and_token_usage(monkeypatch):
    log=[]
    monkeypatch.setattr(models,"MODE","ollama")
    monkeypatch.setattr(models,"LLM","qwen3:4b-instruct")
    monkeypatch.setattr(models,"usage",lambda *a:log.append(a))
    def fake(path,payload):
        assert path=="/api/chat" and payload["stream"] is False
        assert payload["options"]["num_ctx"]==8192
        return {"message":{"content":"{\"ok\":true}"},"prompt_eval_count":10,"eval_count":3,"done_reason":"stop"}
    monkeypatch.setattr(models,"ollama_request",fake)
    assert models.generate_json("prompt",{},"co","job","Steve",120)=={"ok":True}
    assert log[0][4:7]==(10,3,0.0)

def test_local_embedding(monkeypatch):
    log=[]
    monkeypatch.setattr(models,"MODE","ollama")
    monkeypatch.setattr(models,"EMBED","bge-m3")
    monkeypatch.setattr(models,"usage",lambda *a:log.append(a))
    def fake(path,payload):
        assert path=="/api/embed" and payload["truncate"] is False
        return {"embeddings":[[0.1,0.2]],"prompt_eval_count":4}
    monkeypatch.setattr(models,"ollama_request",fake)
    assert models.embed("test","co","job")==[0.1,0.2]
    assert log[0][4:7]==(4,0,0.0)
