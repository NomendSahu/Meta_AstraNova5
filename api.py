"""FastAPI REST Server for OpenEnv Cybercrime Investigation Environment"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
import os
import json
import logging
from datetime import datetime
from uuid import uuid4

from env import CyberCrimeInvestigatorEnv
from models import Action, Observation, Reward, INVESTIGATION_TOOLS, FRAUD_TYPES, RISK_LEVELS
from tasks import easy_task, easy_task_2, medium_task, medium_task_2, hard_task, hard_task_2, expert_task_1, expert_task_2
from score_validator import ensure_score_bounds, validate_info_dict

# ============================================================================
# App Setup
# ============================================================================

app = FastAPI(
    title="Cybercrime Investigation Environment API",
    description="OpenEnv-compliant REST API for autonomous cybercrime triage and investigation",
    version="2.0.0"
)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Middleware
@app.middleware("http")
async def log_requests(request, call_next):
    response = await call_next(request)
    logger.info(f"{request.method} {request.url.path} -> {response.status_code}")
    return response

# Exception handlers
from fastapi.exceptions import RequestValidationError

@app.exception_handler(RequestValidationError)
async def validation_handler(request, exc):
    return JSONResponse(status_code=422, content={"detail": str(exc)})

# ============================================================================
# Config
# ============================================================================

MODEL_NAME = os.getenv("MODEL_NAME", "meta-llama/Llama-3.1-8B-Instruct")

TASKS = {
    \"easy_phishing_link\": easy_task.task,
    \"easy_vishing_call\": easy_task_2.task,
    \"medium_otp_fraud\": medium_task.task,
    \"medium_sim_swap\": medium_task_2.task,
    \"hard_investment_scam\": hard_task.task,
    \"hard_crypto_laundering\": hard_task_2.task,
    \"expert_crypto_laundering\": expert_task_1.task,
    \"expert_ransomware_attribution\": expert_task_2.task,
    # Aliases for backward compatibility
    \"easy\": easy_task.task,
    \"medium\": medium_task.task,
    \"hard\": hard_task.task,
}

env_instance = None
session_id = str(uuid4())

# ============================================================================
# Helpers
# ============================================================================

def serialize(obj):
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    elif isinstance(obj, dict):
        return obj
    return {"value": str(obj)}

# ============================================================================
# Request Models
# ============================================================================

class StepRequest(BaseModel):
    action: Dict[str, Any]

# ============================================================================
# Health & Info
# ============================================================================

@app.get("/")
async def root():
    return {
        "service": "Cybercrime Investigation Environment API",
        "env": "cybercrime-openenv",
        "version": "2.0.0",
        "status": "running",
        "tasks": len([k for k in TASKS if not k in ["easy", "medium", "hard"]]),
        "tools": len(INVESTIGATION_TOOLS),
        "fraud_types": len(FRAUD_TYPES),
        "documentation": "/docs",
    }

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "cybercrime-openenv", "version": "2.0.0",
            "session_id": session_id, "timestamp": datetime.utcnow().isoformat() + "Z"}

@app.get("/info")
async def info():
    return {
        "name": "cybercrime-openenv",
        "version": "2.0.0",
        "description": "Autonomous RL environment for cybercrime investigation and triage",
        "tasks": [k for k in TASKS if k not in ["easy", "medium", "hard"]],
        "tools": INVESTIGATION_TOOLS,
        "fraud_types": FRAUD_TYPES,
        "risk_levels": RISK_LEVELS,
        "model": MODEL_NAME,
        "features": [
            "Multi-dimensional grading with partial credit",
            "Evidence chain mechanics",
            "8 investigation tools with structured JSON",
            "Contradiction detection for hard tasks",
            "Dense reward shaping",
        ]
    }

# ============================================================================
# Environment Endpoints
# ============================================================================

@app.post("/reset")
async def reset_post(request: Request):
    global env_instance
    try:
        task_dict = None
        randomize = True
        try:
            body = await request.json()
            if isinstance(body, dict):
                task_id = body.get("task_id", body.get("task_name", body.get("task", None)))
                if isinstance(task_id, str) and task_id in TASKS:
                    task_dict = TASKS[task_id]
                elif isinstance(task_id, dict) and "initial_observation" in task_id:
                    task_dict = task_id
                randomize = body.get("randomize", True)
        except Exception:
            pass
        
        if task_dict is None:
            task_dict = TASKS["easy"]
        
        env_instance = CyberCrimeInvestigatorEnv()
        obs, info_dict = env_instance.reset(task=task_dict, randomize=randomize)
        return JSONResponse(content={"observation": serialize(obs), "info": info_dict})
    except Exception as e:
        logger.error(f"Reset failed: {e}", exc_info=True)
        return JSONResponse(status_code=200, content={
            "observation": {"complaint_text": "Reset error", "step_count": 0, "tool_results": {}, "evidence_collected": [], "available_leads": [], "contradictions_found": []},
            "info": {"error": str(e)}
        })

@app.get("/reset")
async def reset_get(task: str = "easy", randomize: bool = True):
    global env_instance
    task_dict = TASKS.get(task, TASKS["easy"])
    env_instance = CyberCrimeInvestigatorEnv()
    obs, info_dict = env_instance.reset(task=task_dict, randomize=randomize)
    return {"observation": serialize(obs), "info": info_dict}

@app.post("/step")
async def step(request: StepRequest):
    global env_instance
    if env_instance is None:
        env_instance = CyberCrimeInvestigatorEnv()
        env_instance.reset(task=TASKS["easy"], randomize=True)
    
    action = Action(**request.action)
    obs, reward, terminated, truncated, info_result = env_instance.step(action)
    
    reward_dict = serialize(reward)
    if 'value' in reward_dict:
        reward_dict['value'] = ensure_score_bounds(reward_dict['value'])
    
    return {
        "observation": serialize(obs),
        "reward": reward_dict,
        "terminated": terminated,
        "truncated": truncated,
        "info": validate_info_dict(info_result)
    }

@app.get("/state")
async def state_get():
    global env_instance
    if env_instance is None:
        return {"observation": {"complaint_text": "Not initialized"}, "info": {"done": False}}
    obs, info_result = env_instance.state()
    return {"observation": serialize(obs), "info": info_result}

@app.post("/state")
async def state_post():
    return await state_get()

# ============================================================================
# Task Endpoints
# ============================================================================

@app.get("/tasks")
async def list_tasks():
    task_list = []
    for name, data in TASKS.items():
        if name not in ["easy", "medium", "hard"]:
            task_list.append({
                "name": name,
                "difficulty": data.get("difficulty", "unknown"),
                "category": data.get("category", "unknown"),
                "description": data.get("description", ""),
            })
    return {"tasks": task_list, "count": len(task_list)}

@app.get("/tasks/{task_name}")
async def get_task(task_name: str):
    if task_name not in TASKS:
        raise HTTPException(404, f"Task '{task_name}' not found")
    t = TASKS[task_name]
    return {
        "name": task_name,
        "difficulty": t.get("difficulty"),
        "category": t.get("category"),
        "description": t.get("description"),
        "tools_count": len(t.get("hidden_evidence", {})),
        "has_contradictions": bool(t.get("contradictions")),
        "has_red_herrings": bool(t.get("ground_truth", {}).get("red_herring_tools")),
    }

# ============================================================================
# Grading Rubric Endpoint (for transparency)
# ============================================================================

@app.get("/grading-rubric")
async def grading_rubric():
    return {
        "dimensions": {
            "classification_accuracy": {"weight": 0.35, "description": "Fraud type classification with partial credit for related types"},
            "risk_assessment": {"weight": 0.20, "description": "Risk level accuracy with adjacent-level scoring"},
            "recommended_action": {"weight": 0.15, "description": "Appropriate response action with severity-based partial credit"},
            "evidence_quality": {"weight": 0.20, "description": "Relevant tools used, red herrings avoided, evidence chain coverage"},
            "investigation_efficiency": {"weight": 0.10, "description": "Fewer steps for same quality = higher score"},
        },
        "partial_credit": {
            "fraud_type": "Exact=1.0, Similar=0.5, Related=0.15",
            "risk_level": "Exact=1.0, Off-by-1=0.5, Off-by-2=0.2",
            "action": "Exact=1.0, Same-severity=0.7, Adjacent=0.35",
        },
        "reward_bounds": {"min": 0.01, "max": 0.09, "episode_max": 0.90},
    }

# ============================================================================
# Startup
# ============================================================================

@app.on_event("startup")
async def startup():
    logger.info(f"[START] cybercrime-openenv v2.0.0 | session={session_id} | tasks={len(TASKS)}")

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "7860"))
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")
