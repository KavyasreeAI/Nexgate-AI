# ⚡ NEXGATE AI
### Universal Multi-Provider LLM Gateway

NEXGATE AI is a portfolio prototype that provides a unified API gateway for interacting with multiple Large Language Model (LLM) providers through a centralized backend.

It demonstrates AI provider integration, model routing, multi-model comparison, smart fallback, API authentication, request monitoring, and analytics.

## 🚀 Key Features

- Unified FastAPI backend
- OpenAI API integration
- Anthropic Claude integration
- Google Gemini integration
- Groq-hosted Llama integration
- Mistral API integration
- Multi-provider model comparison
- Smart provider fallback
- API key authentication
- Basic request rate limiting
- SQLite request logging
- Streamlit analytics dashboard
- CSV request-log export
- Interactive Swagger API documentation

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Client Application] --> B[NEXGATE AI Gateway]
    B --> C[Authentication]
    C --> D[Rate Limiting]
    D --> E[Provider Router]
    E --> F[OpenAI]
    E --> G[Claude]
    E --> H[Gemini]
    E --> I[Groq Llama]
    E --> J[Mistral]
    B --> K[SQLite Logs]
    K --> L[Streamlit Dashboard]
```

## 📁 Project Structure

```text
NEXGATE-AI/
├── app/
│   └── main.py
├── dashboard.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── ARCHITECTURE.md
└── LICENSE
```

## 🛠️ Technology Stack

- **Language:** Python
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Database:** SQLite
- **API Documentation:** Swagger / OpenAPI
- **AI Providers:** OpenAI, Anthropic, Google Gemini, Groq, Mistral

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Gateway information |
| GET | `/health` | Health check |
| GET | `/v1/info` | Provider information |
| POST | `/v1/chat/openai` | OpenAI requests |
| POST | `/v1/chat/claude` | Claude requests |
| POST | `/v1/chat/gemini` | Gemini requests |
| POST | `/v1/chat/groq` | Groq requests |
| POST | `/v1/chat/mistral` | Mistral requests |
| POST | `/v1/compare` | Compare AI models |
| POST | `/v1/chat/fallback` | Smart fallback |
| GET | `/dashboard/stats` | Request analytics |

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/KavyasreeAI/NEXGATE-AI.git
cd NEXGATE-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your API credentials using environment variables. Refer to `.env.example` for the required variable names.

Never upload real API keys to GitHub.

Start the backend:

```bash
uvicorn main:app --app-dir app --host 0.0.0.0 --port 8001
```

Start the Streamlit dashboard in another terminal:

```bash
streamlit run dashboard.py
```

Open API documentation:

```text
http://localhost:8001/docs
```

## 🔐 Security

- Provider API keys are stored outside the source code.
- Gateway authentication uses an environment variable.
- Basic in-memory rate limiting is implemented.
- SQLite stores request metadata.
- This project is a learning and portfolio prototype, not a production-hardened gateway.

## 📊 Project Status

**Portfolio Prototype – Development and Testing**

Provider integrations require valid API credentials, supported models, and available provider quotas. Individual integrations should be verified before being considered fully operational.

## 👩‍💻 Author

Developed as an AI Engineering Portfolio Project.

**NEXGATE AI – One Gateway. Multiple AI Models.**
## 🚀 Latest Update – AI Playground

NEXGATE AI now includes a working Google Gemini-powered AI Playground.

### Current Features
- Interactive AI prompt interface
- Google Gemini integration
- Automatic retry for temporary API errors
- Response generation and timing
- Streamlit dashboard interface

### Technology Stack
- Python
- Streamlit
- FastAPI
- Google Gemini API
- Requests
- SQLite

### Project Status
NEXGATE AI is an evolving portfolio prototype. Google Gemini integration has been tested successfully. Other provider integrations are under development and testing.

### Run the Dashboard

```bash
pip install -r requirements.txt
streamlit run dashboard.py
```# NEXGATE AI Screenshots

<img width="1217" height="432" alt="Screenshot (326)" src="https://github.com/user-attachments/assets/59f9937b-5e4f-4a14-bc9c-e6a96fdbdd75" />


<img width="1216" height="421" alt="Screenshot (327)" src="https://github.com/user-attachments/assets/344dc290-c406-4d03-ae48-723e09d8c89b" />


<img width="1216" height="424" alt="Screenshot (328)" src="https://github.com/user-attachments/assets/c9b3d09a-4072-437c-a5b6-bebdaa05bc86" />


<img width="1208" height="399" alt="Screenshot (329)" src="https://github.com/user-attachments/assets/c706669e-e315-4615-a6d1-a19036f13c16" />

## 📸 Project Screenshots

### AI Dashboard
![NEXGATE AI Dashboard](screenshots/dashboard.png)

### Gemini AI Response
![Gemini AI Response](screenshots/gemini-response.png)








Project dashboard and AI response screenshots will be added here.

**Note:** Add your Gemini API key securely when prompted. Never upload API keys or `.env` secrets to GitHub.
