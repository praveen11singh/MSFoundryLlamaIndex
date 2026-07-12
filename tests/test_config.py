import importlib


def test_config_defaults(monkeypatch):
    monkeypatch.setenv(
        "FOUNDRY_PROJECT_ENDPOINT",
        "https://example.services.ai.azure.com/api/projects/proj",
    )
    monkeypatch.setenv("FOUNDRY_API_KEY", "fakekey")
    monkeypatch.delenv("FOUNDRY_INFERENCE_ENDPOINT", raising=False)
    monkeypatch.delenv("CHAT_DEPLOYMENT_NAME", raising=False)
    monkeypatch.delenv("EMBEDDING_DEPLOYMENT_NAME", raising=False)
    monkeypatch.setenv("DATA_DIR", "./data")

    import config
    importlib.reload(config)

    assert config.FOUNDRY_PROJECT_ENDPOINT == "https://example.services.ai.azure.com/api/projects/proj"
    assert config.FOUNDRY_INFERENCE_ENDPOINT == "https://example.services.ai.azure.com/models"
    assert config.CHAT_DEPLOYMENT_NAME == "gpt-4o"
    assert config.EMBEDDING_DEPLOYMENT_NAME == "text-embedding-3-large"
    assert config.DATA_DIR == "./data"
    assert config.key_credential is not None
