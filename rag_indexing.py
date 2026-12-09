"""Deterministic report namespaces and idempotent vector IDs."""
import hashlib
import json
from pathlib import Path

def report_namespace(path):
    digest=hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            digest.update(chunk)
    return "report-"+digest.hexdigest()[:32]

def extraction_namespace(report_id, ids, embedding_model):
    """Separate changed extraction output without deleting old vectors."""
    if not isinstance(embedding_model,str) or not embedding_model.strip():
        raise ValueError("Embedding model is required")
    ids=list(ids)
    if not ids or any(not isinstance(i,str) or not i for i in ids) or len(set(ids))!=len(ids):
        raise ValueError("Document IDs must be nonempty and unique")
    if not isinstance(report_id,str) or not report_id.strip():
        raise ValueError("Report ID is required")
    raw=json.dumps([report_id,embedding_model,ids],ensure_ascii=False,separators=(",",":")).encode("utf-8")
    return report_id+"-"+hashlib.sha256(raw).hexdigest()[:24]

def document_ids(documents):
    # The ordinal distinguishes separate chunks with identical text/metadata.
    result=[]
    for ordinal, doc in enumerate(documents):
        if not isinstance(doc.page_content,str) or not doc.page_content.strip():
            raise ValueError("Empty extracted document")
        if not isinstance(doc.metadata,dict) or any(not isinstance(k,str) for k in doc.metadata):
            raise ValueError("Invalid extracted document metadata")
        record={"ordinal":ordinal,"text":doc.page_content,
                "metadata":{k:v for k,v in doc.metadata.items() if k!="image_path"}}
        raw=json.dumps(record,sort_keys=True,ensure_ascii=False,allow_nan=False).encode("utf-8")
        result.append(hashlib.sha256(raw).hexdigest())
    return result
