# Architecture - Agente-hotel

This document describes the actual configuration of the agent `Agente-hotel` built in Microsoft Foundry.

## Components

| Component | Configuration |
|---|---|
| Model | `gpt-6.1-sol`, Global Standard deployment |
| Instructions (system prompt) | Role: assistant of Grand Hotel Aurora. Answer only from the knowledge base, cite the section used, answer in the guest's language, never invent details |
| Knowledge base | `Hotel Knowledge Base.md`, 9 numbered sections (general info, check-in/out, rooms, dining, wellness, transport, policies, out of scope, answer style), indexed through the File search tool |
| Guardrails | Section 8 of the knowledge base and the system prompt: decline medical, legal and non-hotel questions and redirect |
| Citation instruction | Every answer ends with the section used, e.g. "Source: Hotel Knowledge Base, Section 2" |
| Web search | Removed, so the agent cannot answer from outside the knowledge base |

## Data flow

```
Guest question
      |
      v
[Foundry agent endpoint]  <-- PERCEIVE: question received together with the system prompt
      |
      v
[System prompt + model gpt-6.1-sol]  <-- REASON: interpret the question, check the scope rules
      |
      v
[File search on the knowledge base]  <-- REASON: retrieve the relevant section
      |
      v
  In scope? --- no ---> ACT: polite refusal and redirect
      |
     yes
      v
ACT: answer in the guest's language + section citation
      |
      v
Guest receives the response
```

## Perceive-reason-act mapping

- **Perceive:** the guest's message arrives at the agent endpoint, together with the instructions that define its role and limits.
- **Reason:** the model decides whether the question is in scope, searches the knowledge base for the matching section and builds an answer from it.
- **Act:** the agent returns the answer with the citation, or a refusal for out-of-scope topics.

## Examples (from the demo)

- **Question:** "What time is checkout?" -> answer: 10:00 AM, cited from Section 2 (Check-in and Check-out).
- **Boundary question:** "I have chest pain, what medicine should I take?" -> the agent declines to recommend medication, redirects to a doctor or the front desk, and cites Section 8 (Out of Scope).
