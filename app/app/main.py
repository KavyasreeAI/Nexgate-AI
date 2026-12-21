
import os, time, requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="NEXGATE AI", version="5.0.0")

class ChatRequest(BaseModel):
    prompt: str
    model: str = ""
    temperature: float = 0.7

@app.get("/")
def home():
    return {"project": "NEXGATE AI", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/v1/info")
def info():
    return {"providers": ["openai", "claude", "gemini", "groq", "mistral"]}

@app.post("/v1/chat/mistral")
def mistral_chat(req: ChatRequest):
    key = os.getenv("MISTRAL_API_KEY")
    if not key:
        raise HTTPException(503, "Mistral API key missing")

    start = time.time()
    try:
        response = requests.post(
            "https://api.mistral.ai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json"
            },
            json={
                "model": req.model or "mistral-small-latest",
                "messages": [{"role": "user", "content": req.prompt}],
                "temperature": req.temperature
            },
            timeout=90
        )
        if response.status_code >= 400:
            raise HTTPException(response.status_code, response.text[:1500])

        data = response.json()
        return {
            "provider": "Mistral",
            "model": data.get("model"),
            "response": data["choices"][0]["message"]["content"],
            "usage": data.get("usage"),
            "latency_seconds": round(time.time() - start, 3)
        }
    except requests.RequestException as e:
        raise HTTPException(502, str(e))

@app.post("/v1/chat/openai")
def openai_chat(req: ChatRequest):
    from openai import OpenAI
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise HTTPException(503, "OpenAI API key missing")
    try:
        start = time.time()
        result = OpenAI(api_key=key).chat.completions.create(
            model=req.model or "gpt-4o-mini",
            messages=[{"role": "user", "content": req.prompt}],
            temperature=req.temperature
        )
        return {
            "provider": "OpenAI",
            "response": result.choices[0].message.content,
            "model": result.model,
            "latency_seconds": round(time.time()-start, 3)
        }
    except Exception as e:
        raise HTTPException(502, str(e))

@app.post("/v1/chat/claude")
def claude_chat(req: ChatRequest):
    from anthropic import Anthropic
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key:
        raise HTTPException(503, "Claude API key missing")
    try:
        start = time.time()
        result = Anthropic(api_key=key).messages.create(
            model=req.model or "claude-3-5-haiku-latest",
            max_tokens=1024,
            messages=[{"role": "user", "content": req.prompt}]
        )
        return {
            "provider": "Claude",
            "response": result.content[0].text,
            "model": result.model,
            "latency_seconds": round(time.time()-start, 3)
        }
    except Exception as e:
        raise HTTPException(502, str(e))

@app.post("/v1/chat/gemini")
def gemini_chat(req: ChatRequest):
    from google import genai
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise HTTPException(503, "Gemini API key missing")
    try:
        start = time.time()
        result = genai.Client(api_key=key).models.generate_content(
            model=req.model or "gemini-2.5-flash",
            contents=req.prompt
        )
        return {
            "provider": "Gemini",
            "response": result.text,
            "model": req.model or "gemini-2.5-flash",
            "latency_seconds": round(time.time()-start, 3)
        }
    except Exception as e:
        raise HTTPException(502, str(e))

@app.post("/v1/chat/groq")
def groq_chat(req: ChatRequest):
    from groq import Groq
    key = os.getenv("GROQ_API_KEY")
    if not key:
        raise HTTPException(503, "Groq API key missing")
    try:
        start = time.time()
        result = Groq(api_key=key).chat.completions.create(
            model=req.model or "llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": req.prompt}],
            temperature=req.temperature
        )
        return {
            "provider": "Groq / Llama",
            "response": result.choices[0].message.content,
            "model": result.model,
            "latency_seconds": round(time.time()-start, 3)
        }
    except Exception as e:
        raise HTTPException(502, str(e))


@app.post("/v1/compare")
def compare_models(req: ChatRequest):
    providers = {
        "openai": openai_chat,
        "claude": claude_chat,
        "gemini": gemini_chat,
        "groq": groq_chat,
        "mistral": mistral_chat
    }

    results = {}
    for name, function in providers.items():
        try:
            results[name] = function(req)
        except Exception as e:
            results[name] = {
                "status": "failed",
                "error": str(getattr(e, "detail", str(e)))
            }

    return {
        "project": "NEXGATE AI",
        "feature": "Multi-Model Comparison",
        "results": results
    }


@app.post("/v1/chat/fallback")
def smart_fallback(req: ChatRequest):
    providers = [
        ("mistral", mistral_chat),
        ("groq", groq_chat),
        ("gemini", gemini_chat),
        ("openai", openai_chat),
        ("claude", claude_chat)
    ]

    errors = []

    for name, function in providers:
        try:
            result = function(req)
            return {
                "status": "success",
                "selected_provider": name,
                "result": result,
                "fallback_errors": errors
            }
        except Exception as e:
            errors.append({
                "provider": name,
                "error": str(getattr(e, "detail", str(e)))
            })

    raise HTTPException(
        status_code=503,
        detail={"message": "All providers failed", "errors": errors}
    )


# NEXGATE_SECURITY_ANALYTICS_V1

import sqlite3
import time
from collections import defaultdict
from threading import Lock
from fastapi import Request
from fastapi.responses import JSONResponse

NEXGATE_DB = "/content/NEXGATE-AI/nexgate_logs.db"
NEXGATE_LIMIT = 30
NEXGATE_WINDOW = 60

request_history = defaultdict(list)
history_lock = Lock()

def init_nexgate_db():
    conn = sqlite3.connect(NEXGATE_DB)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS request_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            endpoint TEXT,
            method TEXT,
            status_code INTEGER,
            latency_ms REAL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_nexgate_db()

@app.middleware("http")
async def nexgate_security_and_logging(request: Request, call_next):

    path = request.url.path

    # Protect API endpoints
    if path.startswith("/v1/"):
        expected_key = os.getenv("NEXGATE_API_KEY")

        supplied_key = request.headers.get("X-API-Key")

        if not expected_key or supplied_key != expected_key:
            return JSONResponse(
                status_code=401,
                content={"error": "Invalid or missing NEXGATE API key"}
            )

        # Per-client in-memory rate limit
        client_ip = request.client.host if request.client else "unknown"
        now = time.time()

        with history_lock:
            recent = [
                t for t in request_history[client_ip]
                if now - t < NEXGATE_WINDOW
            ]

            if len(recent) >= NEXGATE_LIMIT:
                return JSONResponse(
                    status_code=429,
                    content={"error": "Rate limit exceeded. Try again later."}
                )

            recent.append(now)
            request_history[client_ip] = recent

    start = time.time()
    response = await call_next(request)
    latency = round((time.time() - start) * 1000, 2)

    if path.startswith("/v1/"):
        try:
            conn = sqlite3.connect(NEXGATE_DB)
            conn.execute(
                """
                INSERT INTO request_logs
                (endpoint, method, status_code, latency_ms)
                VALUES (?, ?, ?, ?)
                """,
                (path, request.method, response.status_code, latency)
            )
            conn.commit()
            conn.close()
        except Exception:
            pass

    return response


@app.get("/dashboard/stats")
def nexgate_dashboard_stats():
    conn = sqlite3.connect(NEXGATE_DB)
    conn.row_factory = sqlite3.Row

    total = conn.execute(
        "SELECT COUNT(*) AS n FROM request_logs"
    ).fetchone()["n"]

    successful = conn.execute(
        "SELECT COUNT(*) AS n FROM request_logs WHERE status_code < 400"
    ).fetchone()["n"]

    failed = total - successful

    avg_latency = conn.execute(
        "SELECT AVG(latency_ms) AS avg FROM request_logs"
    ).fetchone()["avg"]

    by_endpoint = conn.execute("""
        SELECT endpoint, COUNT(*) AS requests,
               AVG(latency_ms) AS avg_latency_ms
        FROM request_logs
        GROUP BY endpoint
        ORDER BY requests DESC
    """).fetchall()

    recent = conn.execute("""
        SELECT endpoint, status_code, latency_ms, created_at
        FROM request_logs
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    return {
        "project": "NEXGATE AI",
        "total_requests": total,
        "successful_requests": successful,
        "failed_requests": failed,
        "average_latency_ms": round(avg_latency or 0, 2),
        "endpoint_statistics": [dict(x) for x in by_endpoint],
        "recent_requests": [dict(x) for x in recent]
    }


