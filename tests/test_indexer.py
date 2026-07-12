import indexer


def test_build_index_invokes_from_documents(monkeypatch):
    called = []

    class FakeVectorStoreIndex:
        @staticmethod
        def from_documents(documents, show_progress=True):
            called.append((documents, show_progress))
            return "fake_index"

    monkeypatch.setattr(indexer, "VectorStoreIndex", FakeVectorStoreIndex)

    result = indexer.build_index(["doc"])

    assert result == "fake_index"
    assert called == [(["doc"], True)]


def test_make_query_engine_forwarded():
    class DummyIndex:
        def as_query_engine(self, similarity_top_k=4):
            return ("engine", similarity_top_k)

    result = indexer.make_query_engine(DummyIndex(), similarity_top_k=7)

    assert result == ("engine", 7)
