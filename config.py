from langchain_openai import AzureChatOpenAI
import os

def get_llm():
    azure_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4.1-mini")
    api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01")
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")

    if not api_key or not azure_endpoint:
        raise ValueError(
            "Missing Azure OpenAI configuration. Set AZURE_OPENAI_API_KEY and AZURE_OPENAI_ENDPOINT."
        )

    return AzureChatOpenAI(
        azure_deployment=azure_deployment,
        api_version=api_version,
        api_key=api_key,
        azure_endpoint=azure_endpoint,
        temperature=0.8
    )