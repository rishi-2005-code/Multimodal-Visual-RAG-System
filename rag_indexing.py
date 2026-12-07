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

def document_ids(documents):
    # The ordinal distinguishes separate chunks with identical text/metadata.
    result=[]
    for ordinal, doc in enumerate(documents):
        record={"ordinal":ordinal,"text":doc.page_content,
                "metadata":{k:v for k,v in doc.metadata.items() if k!="image_path"}}
        raw=json.dumps(record,sort_keys=True,ensure_ascii=False).encode("utf-8")
        result.append(hashlib.sha256(raw).hexdigest())
    return result
