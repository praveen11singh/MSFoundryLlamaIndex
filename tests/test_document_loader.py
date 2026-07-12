import os
import sys
import types

import document_loader
from llama_index.core import Document


def test_load_documents_text_and_pdf(tmp_path, monkeypatch):
    data_dir = tmp_path / "data"
    data_dir.mkdir()

    text_file = data_dir / "notes.txt"
    text_file.write_text("hello world")

    pdf_file = data_dir / "report.pdf"
    pdf_file.write_text("ignored")

    (data_dir / "nested").mkdir()

    class FakePage:
        def get_text(self):
            return "pdf page text"

    class FakePDF(list):
        def close(self):
            pass

    def fake_open(path):
        assert path == str(pdf_file)
        return FakePDF([FakePage()])

    fake_fitz = types.ModuleType("fitz")
    fake_fitz.open = fake_open
    monkeypatch.setitem(sys.modules, "fitz", fake_fitz)

    class FakeReader:
        def __init__(self, input_files):
            self.input_files = input_files

        def load_data(self):
            return [Document(text="from text file", metadata={"file_name": os.path.basename(self.input_files[0])})]

    monkeypatch.setattr(document_loader, "SimpleDirectoryReader", FakeReader)

    docs = document_loader.load_documents(str(data_dir))

    assert len(docs) == 2
    assert {doc.metadata["file_name"] for doc in docs} == {"notes.txt", "report.pdf"}
    assert any("pdf page text" in doc.text for doc in docs)
    assert any("from text file" in doc.text for doc in docs)
