from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from config import FOUNDRY_PROJECT_ENDPOINT


def create_project_client():
    """Create an AIProjectClient for project management operations."""
    return AIProjectClient(
        endpoint=FOUNDRY_PROJECT_ENDPOINT,
        credential=DefaultAzureCredential(),
    )
