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
from tasks import easy_task, easy_task_2, medium_task, medium_task_2, hard_task, hard_task_2

try:
    from tasks import expert_task_1, expert_task_2
    EXPERT_TASKS_AVAILABLE = True
except ImportError:
    EXPERT_TASKS_AVAILABLE = False

from score_validator import ensure_score_bounds, validate_info_dict

app = FastAPI(title="Cybercrime Investigation Environment API", version="2.0.0")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MODEL_NAME = os.getenv("MODEL_NAME", "meta-llama/Llama-3.1-8B-Instruct")

TASKS = {
    "easy_phishing_link": easy_task.task,
    "easy_vishing_call": easy_task_2.task,
    "medium_otp_fraud": medium_task.task,
    "medium_sim_swap": medium_task_2.task,
    "hard_investment_scam": hard_task.task,
    "hard_crypto_laundering": hard_task_2.task,
    "easy": easy_task.task,
    "medium": medium_task.task,
    "hard": hard_task.task,
}

if EXPERT_TASKS_AVAILABLE:
    try:
        TASKS["expert_crypto_laundering"] = expert_task_1.task
        TASKS["expert_ransomware_attribution"] = expert_task_2.task
    except:
        pass

env_instance = None
session_id = str(uuid4())

def serialize(obj):
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    return obj if isinstance(obj, dict) else {"value": str(obj)}

class StepRequest(BaseModel):
    action: Dict[str, Any]

@app.get("/")
async def root():
    return {
        "service": "Cybercrime Investigation Environment API",
        "version": "2.0.0",
        "status": "running",
        "tasks": len([k for k in TASKS if k not in ["easy", "medium", "hard"]]),
        "tools": len(INVESTIGATION_TOOLS),
        "fraud_types": len(FRAUD_TYPES),
        "documentation": "/docs"
    }

@app.post("/reset")
async def reset_post(request: Request):
    global env_instance
    try:
        body = await request.json()
        task_id = body.get("task_id", "easy")
        task_dict = TASKS.get(task_id, TASKS["easy"])
        env_instance = CyberCrimeInvestigatorEnv()
        obs, info_dict = env_instance.reset(task=task_dict, randomize=body.get("randomize", True))
        return {"observation": serialize(obs), "info": info_dict}
    except Exception as e:
        logger.error(f"Reset failed: {e}")
        return {"observation": {"complaint_text": "Reset error"}, "info": {"error": str(e)}}

@app.get("/reset")
async def reset_get(task: str = "easy"):
    global env_instance
    task_dict = TASKS.get(task, TASKS["easy"])
    env_instance = CyberCrimeInvestigatorEnv()
    obs, info_dict = env_instance.reset(task=task_dict, randomize=True)
    return {"observation": serialize(obs), "info": info_dict}

@app.post("/step")
async def step(request: StepRequest):
    global env_instance
    if env_instance is None:
        env_instance = CyberCrimeInvestigatorEnv()
        env_instance.reset(task=TASKS["easy"])
    action = Action(**request.action)
    obs, reward, terminated, truncated, info = env_instance.step(action)
    reward_dict = serialize(reward)
    if 'value' in reward_dict:
        reward_dict['value'] = ensure_score_bounds(reward_dict['value'])
    return {"observation": serialize(obs), "reward": reward_dict, 
            "terminated": terminated, "truncated": truncated, "info": validate_info_dict(info)}

@app.get("/tasks")
async def list_tasks():
    return {"tasks": [{"name": k, "difficulty": v.get("difficulty"), "category": v.get("category")} 
                     for k, v in TASKS.items() if k not in ["easy", "medium", "hard"]]}

@app.get("/grading-rubric")
async def grading_rubric():
    return {"dimensions": {
        "classification_accuracy": {"weight": 0.35},
        "risk_assessment": {"weight": 0.20},
        "recommended_action": {"weight": 0.15},
        "evidence_quality": {"weight": 0.20},
        "investigation_efficiency": {"weight": 0.10}},
        "reward_bounds": {"min": 0.01, "max": 0.09, "episode_max": 0.90}}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "7860")))
