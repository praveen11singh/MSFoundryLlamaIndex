from llama_index.llms.azure_inference import AzureAICompletionsModel
from llama_index.embeddings.azure_inference import AzureAIEmbeddingsModel
from llama_index.core import Settings

from config import (
    FOUNDRY_INFERENCE_ENDPOINT,
    CHAT_DEPLOYMENT_NAME,
    EMBEDDING_DEPLOYMENT_NAME,
    key_credential,
)


def create_models():
    """Create and register the LLM and embedding models for LlamaIndex."""
    llm = AzureAICompletionsModel(
        endpoint=FOUNDRY_INFERENCE_ENDPOINT,
        credential=key_credential,
        model_name=CHAT_DEPLOYMENT_NAME,
        temperature=1,
        client_kwargs={"connection_timeout": 30, "read_timeout": 60},
    )

    embed_model = AzureAIEmbeddingsModel(
        endpoint=FOUNDRY_INFERENCE_ENDPOINT,
        credential=key_credential,
        model_name=EMBEDDING_DEPLOYMENT_NAME,
        client_kwargs={"connection_timeout": 30, "read_timeout": 60},
    )

    Settings.llm = llm
    Settings.embed_model = embed_model

    return llm, embed_model
