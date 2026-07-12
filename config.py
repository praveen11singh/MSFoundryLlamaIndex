import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential

load_dotenv()

FOUNDRY_PROJECT_ENDPOINT = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
FOUNDRY_API_KEY = os.environ["FOUNDRY_API_KEY"]
FOUNDRY_INFERENCE_ENDPOINT = os.environ.get(
    "FOUNDRY_INFERENCE_ENDPOINT",
    FOUNDRY_PROJECT_ENDPOINT.split("/api/projects")[0] + "/models",
)
CHAT_DEPLOYMENT_NAME = os.environ.get("CHAT_DEPLOYMENT_NAME", "gpt-4o")
EMBEDDING_DEPLOYMENT_NAME = os.environ.get(
    "EMBEDDING_DEPLOYMENT_NAME", "text-embedding-3-large"
)
DATA_DIR = os.environ.get("DATA_DIR", "./data")

key_credential = AzureKeyCredential(FOUNDRY_API_KEY)
