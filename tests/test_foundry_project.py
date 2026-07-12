import foundry_project


def test_create_project_client_uses_endpoint(monkeypatch):
    created = {}

    class DummyClient:
        def __init__(self, endpoint, credential):
            created["endpoint"] = endpoint
            created["credential"] = credential

    class DummyCredential:
        pass

    monkeypatch.setattr(foundry_project, "AIProjectClient", DummyClient)
    monkeypatch.setattr(foundry_project, "DefaultAzureCredential", DummyCredential)

    client = foundry_project.create_project_client()

    assert isinstance(client, DummyClient)
    assert created["endpoint"] == foundry_project.FOUNDRY_PROJECT_ENDPOINT
    assert isinstance(created["credential"], DummyCredential)
