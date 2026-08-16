"""
FastAPI wrapper exposing the guardrails gateway as an HTTP service.

    uvicorn app:app --reload

    curl -X POST localhost:8000/generate -H "Content-Type: application/json" \\
        -d '{"prompt": "What is the weather like today?"}'
"""

from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from guardrails_gateway import GuardrailsGateway, echo_llm

app = FastAPI(title="LLM Guardrails Gateway")
gateway = GuardrailsGateway(policies_path=Path(__file__).parent / "policies.yaml", llm_fn=echo_llm)


class GenerateRequest(BaseModel):
    prompt: str


@app.post("/generate")
def generate(req: GenerateRequest) -> dict:
    return gateway.generate(req.prompt)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "rules_loaded": len(gateway.rules)}
