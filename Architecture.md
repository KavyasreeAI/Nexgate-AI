# NEXGATE AI – System Architecture

## 1. Overview

NEXGATE AI is a centralized API gateway prototype that connects multiple Large Language Model providers through a unified FastAPI backend.

## 2. System Workflow

1. The client submits a prompt through the Streamlit dashboard.
2. The FastAPI gateway receives the request.
3. API authentication validates the gateway key.
4. Rate limiting controls incoming requests.
5. The provider router selects the requested AI provider.
6. The selected provider processes the prompt.
7. The gateway returns the response to the client.
8. Request metadata is stored in SQLite.
9. The Streamlit dashboard displays analytics.

## 3. Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Streamlit Dashboard]
    B --> C[FastAPI Gateway]
    C --> D[API Authentication]
    D --> E[Rate Limiting]
    E --> F[LLM Provider Router]
    F --> G[OpenAI]
    F --> H[Anthropic Claude]
    F --> I[Google Gemini]
    F --> J[Groq Llama]
    F --> K[Mistral]
    C --> L[SQLite Database]
    L --> M[Analytics Dashboard]
    G --> C
    H --> C
    I --> C
    J --> C
    K --> C
    C --> B
```

## 4. Core Components

### FastAPI Backend
Handles incoming requests, provider communication, routing, authentication, and fallback logic.

### AI Provider Integrations
Connects to OpenAI, Anthropic, Google Gemini, Groq, and Mistral APIs.

### Authentication and Rate Limiting
Provides gateway API-key verification and basic request limits.

### SQLite Database
Stores request metadata for monitoring and analytics.

### Streamlit Dashboard
Provides an interactive interface for AI requests, model comparison, fallback testing, and analytics.

## 5. Design Goals

- Centralized AI provider access
- Simplified model integration
- Flexible provider selection
- Basic fault-tolerant fallback
- Request visibility and analytics
- Extensible backend architecture

## 6. Limitations

This is a portfolio prototype. Production deployment would require stronger authentication, persistent database infrastructure, distributed rate limiting, monitoring, and secure secret management.
