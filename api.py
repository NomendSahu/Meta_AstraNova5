"""FastAPI REST Server for OpenEnv Cybercrime Investigation Environment"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict
from typing import Dict, Any, Optional
import os
import json
import logging
from datetime import datetime
from uuid import uuid4

from env import CyberCrimeInvestigatorEnv
from models import Action, Observation, Reward
from tasks import easy_task, medium_task, hard_task

# ============================================================================
# Configuration
# ============================================================================

app = FastAPI(
    title="Cybercrime Investigation Environment API",
    description="OpenEnv specification-compliant REST API",
    version="1.0.0"
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Middleware to log all requests
@app.middleware("http")
async def log_requests(request, call_next):
    logger.info(f"-> {request.method} {request.url.path}")
    response = await call_next(request)
    logger.info(f"<- {response.status_code} {request.method} {request.url.path}")
    return response

# Exception handlers
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    logger.error(f"HTTP Error {exc.status_code}: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": str(exc.detail)},
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    logger.error(f"Validation Error: {exc}")
    return JSONResponse(
        status_code=422,
        content={"detail": str(exc)},
    )

# Environment setup
API_BASE_URL = os.getenv("API_BASE_URL", "https://api-inference.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "meta-llama/Llama-3.1-8B-Instruct")
HF_TOKEN = os.getenv("HF_TOKEN", "")

# Task registry
TASKS = {
    "easy": easy_task.task,
    "medium": medium_task.task,
    "hard": hard_task.task,
}

# Global environment instance
env_instance = None
session_id = str(uuid4())

# ============================================================================
# Helper Functions
# ============================================================================

def serialize_to_dict(obj: Any) -> Dict[str, Any]:
    """Convert Pydantic models and other objects to JSON-serializable dicts."""
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    elif hasattr(obj, "__dict__"):
        result = {}
        for k, v in obj.__dict__.items():
            if not k.startswith('_'):
                result[k] = v
        return result
    elif isinstance(obj, dict):
        return obj
    else:
        return {"_type": str(type(obj)), "_value": str(obj)}

def safe_clamp(value: float) -> float:
    """Clamp a value to strictly within (0.01, 0.99)."""
    try:
        v = float(value)
    except (ValueError, TypeError):
        return 0.50
    if v != v:
        return 0.50
    v = max(0.01, min(0.99, v))
    if v <= 0.0:
        v = 0.01
    if v >= 1.0:
        v = 0.99
    return v

def safe_info_dict(info: dict) -> dict:
    """Validate all score fields in an info dict."""
    safe = dict(info)
    score_fields = ['final_episodic_reward', 'base_score', 'cumulative_reward', 'episode_return']
    for field in score_fields:
        if field in safe:
            try:
                val = safe[field]
                if isinstance(val, (int, float)):
                    safe[field] = safe_clamp(val)
            except Exception:
                pass
    return safe

# ============================================================================
# Request/Response Models
# ============================================================================

class ResetRequest(BaseModel):
    """Reset request payload - all fields optional for maximum compatibility"""
    task: Optional[Dict[str, Any]] = None
    task_id: Optional[str] = None
    randomize: bool = True

class ResetResponse(BaseModel):
    """Reset response payload"""
    observation: Dict[str, Any]
    info: Dict[str, Any]

class StepRequest(BaseModel):
    """Step request payload"""
    action: Dict[str, Any]

class StepResponse(BaseModel):
    """Step response payload"""
    observation: Dict[str, Any]
    reward: Dict[str, Any]
    terminated: bool
    truncated: bool
    info: Dict[str, Any]

# ============================================================================
# Health & Info Endpoints
# ============================================================================

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "cybercrime-openenv",
        "version": "1.0.0",
        "session_id": session_id,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

@app.get("/info")
async def info():
    return {
        "name": "cybercrime-openenv",
        "version": "1.0.0",
        "description": "OpenEnv cybercrime investigation environment",
        "api_version": "1.0",
        "tasks": list(TASKS.keys()),
        "model": MODEL_NAME,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

# ============================================================================
# Environment Endpoints
# ============================================================================

@app.post("/reset")
async def reset_post(request: Request):
    """
    Reset the environment via POST.
    Accepts: empty body, {}, {"task_id": "easy"}, or full task dict.
    Always returns 200 with valid observation.
    """
    global env_instance
    
    try:
        # Parse body - handle empty body, JSON, or malformed input
        task_dict = None
        randomize = True
        
        try:
            body = await request.json()
            if isinstance(body, dict):
                # Check for task_id field (OpenEnv standard)
                task_id = body.get("task_id", body.get("task_name", None))
                if task_id and task_id in TASKS:
                    task_dict = TASKS[task_id]
                elif "task" in body and isinstance(body["task"], dict):
                    task_dict = body["task"]
                    if "initial_observation" not in task_dict:
                        task_dict = None
                randomize = body.get("randomize", True)
        except Exception:
            # Empty body or invalid JSON - use defaults
            pass
        
        # Default to easy task
        if task_dict is None:
            task_dict = TASKS.get("easy", easy_task.task)
        
        # Create/reset environment
        env_instance = CyberCrimeInvestigatorEnv()
        observation, info_dict = env_instance.reset(task=task_dict, randomize=randomize)
        
        obs_dict = serialize_to_dict(observation)
        safe_info = safe_info_dict(serialize_to_dict(info_dict) if isinstance(info_dict, dict) else info_dict)
        
        logger.info(f"[RESET] task={task_dict.get('name', 'easy')} randomize={randomize}")
        
        return JSONResponse(content={
            "observation": obs_dict,
            "info": safe_info
        })
        
    except Exception as e:
        logger.error(f"Reset failed: {str(e)}", exc_info=True)
        # Return a valid response even on error
        return JSONResponse(
            status_code=200,
            content={
                "observation": {"complaint_text": "Environment reset error", "step_count": 0, "tool_results": {}},
                "info": {"error": str(e)}
            }
        )

@app.get("/reset")
async def reset_get(task: str = "easy", randomize: bool = True):
    """Reset the environment via GET"""
    global env_instance
    
    if task not in TASKS:
        task = "easy"
    
    try:
        env_instance = CyberCrimeInvestigatorEnv()
        observation, info_dict = env_instance.reset(task=TASKS[task], randomize=randomize)
        
        obs_dict = serialize_to_dict(observation)
        safe_info = safe_info_dict(serialize_to_dict(info_dict) if isinstance(info_dict, dict) else info_dict)
        
        return {"observation": obs_dict, "info": safe_info}
    except Exception as e:
        logger.error(f"Reset GET failed: {str(e)}", exc_info=True)
        return {
            "observation": {"complaint_text": "Environment reset error", "step_count": 0, "tool_results": {}},
            "info": {"error": str(e)}
        }

@app.post("/step")
async def step(request: StepRequest):
    """Step the environment with an action"""
    global env_instance
    
    if env_instance is None:
        # Auto-reset if not initialized
        env_instance = CyberCrimeInvestigatorEnv()
        env_instance.reset(task=TASKS.get("easy", easy_task.task), randomize=True)
    
    try:
        if isinstance(request.action, dict):
            action = Action(**request.action)
        else:
            action = request.action
        
        observation, reward, terminated, truncated, info_result = env_instance.step(action)
        
        obs_dict = serialize_to_dict(observation)
        reward_dict = serialize_to_dict(reward)
        # Ensure reward value is clamped
        if 'value' in reward_dict:
            reward_dict['value'] = safe_clamp(reward_dict['value'])
        info_safe = safe_info_dict(serialize_to_dict(info_result) if isinstance(info_result, dict) else info_result)
        
        return {
            "observation": obs_dict,
            "reward": reward_dict,
            "terminated": terminated,
            "truncated": truncated,
            "info": info_safe
        }
        
    except Exception as e:
        logger.error(f"Step failed: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Step failed: {str(e)}")

@app.post("/state")
async def state_post():
    """Get current environment state via POST"""
    return await _state_impl()

@app.get("/state")
async def state_get():
    """Get current environment state via GET"""
    return await _state_impl()

async def _state_impl():
    """Implementation for state"""
    global env_instance
    
    if env_instance is None:
        return {
            "observation": {"complaint_text": "Not initialized", "step_count": 0, "tool_results": {}},
            "info": {"done": False}
        }
    
    try:
        observation, info_result = env_instance.state()
        obs_dict = serialize_to_dict(observation)
        info_safe = safe_info_dict(serialize_to_dict(info_result) if isinstance(info_result, dict) else info_result)
        return {"observation": obs_dict, "info": info_safe}
    except Exception as e:
        logger.error(f"State failed: {str(e)}")
        return {
            "observation": {"complaint_text": "State error", "step_count": 0, "tool_results": {}},
            "info": {"error": str(e)}
        }

# ============================================================================
# Task Endpoints
# ============================================================================

@app.get("/tasks")
async def list_tasks():
    return {
        "tasks": list(TASKS.keys()),
        "count": len(TASKS),
    }

@app.get("/tasks/{task_name}")
async def get_task(task_name: str):
    if task_name not in TASKS:
        raise HTTPException(status_code=404, detail=f"Task '{task_name}' not found")
    task = TASKS[task_name]
    return {
        "name": task_name,
        "description": task.get("description", ""),
        "difficulty": task.get("difficulty", "unknown"),
        "has_ground_truth": "ground_truth" in task,
    }

# ============================================================================
# Root Endpoint
# ============================================================================

@app.get("/")
async def root():
    return {
        "service": "Cybercrime Investigation Environment API",
        "env": "cybercrime-openenv",
        "version": "1.0.0",
        "status": "running",
        "tasks": len(TASKS),
        "documentation": "/docs",
        "endpoints": {
            "health": "GET /health",
            "info": "GET /info",
            "reset": "POST /reset",
            "step": "POST /step",
            "state": "POST /state",
            "tasks": "GET /tasks",
            "docs": "GET /docs"
        },
    }

# ============================================================================
# Startup/Shutdown Events
# ============================================================================

@app.on_event("startup")
async def startup_event():
    logger.info(f"[START] service=cybercrime-openenv session_id={session_id}")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info(f"[END] service=cybercrime-openenv session_id={session_id}")

# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "7860"))
    host = os.getenv("HOST", "0.0.0.0")
    logger.info(f"Starting API server on {host}:{port}")
    uvicorn.run(app, host=host, port=port, log_level="info")
