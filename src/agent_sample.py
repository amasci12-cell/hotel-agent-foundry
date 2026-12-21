"""
Sample client for the deployed Foundry agent "Agente-hotel".

Prerequisites:
    pip install azure-identity openai
    az login
"""

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

# --- Configuration (placeholders: replace with your own values) ---
# Never commit real endpoints or tokens to a public repository.
PROJECT_ENDPOINT = "https://<your-resource>.services.ai.azure.com/api/projects/<your-project>"
AGENT_NAME = "<your-agent-name>"  # e.g. the name of the hotel agent

# --- 1. Authentication ---
# DefaultAzureCredential reuses the session created by `az login`,
# so no secret is stored in the code.
credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(
    credential, "https://ai.azure.com/.default"
)

# --- 2. Client setup ---
# The OpenAI client points to the project's OpenAI-compatible endpoint
# and uses the Azure token as its API key.
client = OpenAI(
    base_url=f"{PROJECT_ENDPOINT}/openai/v1",
    api_key=token_provider,
)

# --- 3. The request ---
# A guest question is sent to the agent by reference to its name.
guest_question = "What time is check-out?"

response = client.responses.create(
    input=guest_question,
    extra_body={"agent": {"name": AGENT_NAME, "type": "agent_reference"}},
)

# --- 4. Reading the response ---
# output_text contains the final answer, including the knowledge base citation.
print(f"Guest: {guest_question}")
print(f"Agent: {response.output_text}")
