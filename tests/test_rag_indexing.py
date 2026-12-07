import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from rag_indexing import report_namespace, document_ids

class IndexingTests(unittest.TestCase):
    def test_content_namespace(self):
        with tempfile.TemporaryDirectory() as d:
            a,b=Path(d)/"a.pdf",Path(d)/"b.pdf"
            a.write_bytes(b"same"); b.write_bytes(b"same")
            self.assertEqual(report_namespace(a),report_namespace(b))
            b.write_bytes(b"changed")
            self.assertNotEqual(report_namespace(a),report_namespace(b))
    def test_document_ids(self):
        a=SimpleNamespace(page_content="chart",metadata={"page":2,"image_path":"a.png"})
        b=SimpleNamespace(page_content="chart",metadata={"image_path":"b.png","page":2})
        self.assertEqual(document_ids([a]),document_ids([b]))
        self.assertEqual(len(set(document_ids([a,a]))),2)
        self.assertNotEqual(document_ids([a]),document_ids([SimpleNamespace(page_content="other",metadata=a.metadata)]))
