import unittest
from types import SimpleNamespace
from rag_indexing import document_ids, extraction_namespace

class ExtractionTests(unittest.TestCase):
    def test_empty_revision_and_duplicates(self):
        for ids in ([],["a","a"],[""],[None]):
            with self.assertRaises(ValueError):
                extraction_namespace("report-demo",ids,"model")
    def test_bad_chunks(self):
        for text,metadata in ((" ",{}),(None,{}),("text",[]),("text",{1:"value"})):
            with self.assertRaises(ValueError):
                document_ids([SimpleNamespace(page_content=text,metadata=metadata)])
