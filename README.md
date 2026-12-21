# Grand Hotel Aurora - Hotel Assistant Agent (Microsoft Foundry)

## Project description

This project is a virtual hotel assistant built in Microsoft Foundry (Azure AI). The agent, named `Agente-hotel`, answers guest questions about a fictional 5-star hotel, Grand Hotel Aurora. It answers only from an attached knowledge base, cites the section it used, and politely declines medical, legal or off-topic questions. It was built as part of the Microsoft AI Agent Fundamentals course on Coursera.

## Capabilities

**What the agent can do**

- Answer questions about check-in and check-out times, rooms, dining, spa and facilities, transport and hotel policies
- Answer in the guest's language, in a polite and concise tone
- Cite the knowledge base section behind each answer
- Refuse and redirect when a question is out of scope

**What the agent cannot do**

- Give medical or legal advice
- Answer questions unrelated to the hotel
- Provide information that is not in the knowledge base (it suggests contacting the front desk instead)
- Make real bookings or access real hotel systems: the hotel is fictional

## Setup

**Prerequisites**

- Python 3.9 or later
- Azure CLI
- Access to the deployed agent in Microsoft Foundry

**Installation**

```bash
pip install azure-identity openai
az login
```

**Run the code sample**

1. Open `src/agent_sample.py` and replace the two placeholders `PROJECT_ENDPOINT` and `AGENT_NAME` with your own values.
2. Run:

```bash
python src/agent_sample.py
```

Never commit your real endpoint or any token to a public repository.

## Repository contents

| Element | Link |
|---|---|
| Architecture documentation | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) |
| Demo recording | [Watch the demo](https://gruppogrigolin-my.sharepoint.com/:v:/r/personal/a_masci_fornacigrigolin_it/_layouts/15/stream.aspx?id=%2Fpersonal%2Fa_masci_fornacigrigolin_it%2FDocuments%2FMicrosoft%20Foundry%20-%20Google%20Chrome%202026-12-21%2011-46-30.mp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&share=cQoW5ComoE6eRL9elLOjAIFLEgUDKE269zhKjpHNMJZcQZDI9Q) |
| Code sample | [src/agent_sample.py](src/agent_sample.py) |
| Knowledge base | [knowledge/Hotel Knowledge Base.md](knowledge/Hotel%20Knowledge%20Base.md) |
