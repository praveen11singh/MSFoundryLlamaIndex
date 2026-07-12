import importlib


def test_create_models_registers_settings(monkeypatch):
    import models

    fake_llm = object()
    fake_embed = object()
    created = []

    class FakeSettings:
        llm = None
        embed_model = None

    def fake_llm_class(**kwargs):
        created.append(("llm", kwargs))
        return fake_llm

    def fake_embed_class(**kwargs):
        created.append(("embed", kwargs))
        return fake_embed

    monkeypatch.setattr(models, "AzureAICompletionsModel", fake_llm_class)
    monkeypatch.setattr(models, "AzureAIEmbeddingsModel", fake_embed_class)
    monkeypatch.setattr(models, "Settings", FakeSettings)

    llm, embed = models.create_models()

    assert llm is fake_llm
    assert embed is fake_embed
    assert FakeSettings.llm is fake_llm
    assert FakeSettings.embed_model is fake_embed
    assert created[0][0] == "llm"
    assert created[1][0] == "embed"
