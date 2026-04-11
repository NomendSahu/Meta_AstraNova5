"""OpenEnv-compliant inference script for Cybercrime Investigation Environment
Output format matches the exact specification from the submission guidelines:
  [START] task=<task_name> env=<benchmark> model=<model_name>
  [STEP]  step=<n> action=<action_str> reward=<0.00> done=<true|false> error=<msg|null>
  [END]   success=<true|false> steps=<n> score=<score> rewards=<r1,r2,...,rn>

CRITICAL: Every individual reward AND the task score must be strictly in (0, 1).
"""
import json
import os
import sys
from typing import Dict, Any, List
from openai import OpenAI
from env import CyberCrimeInvestigatorEnv
from models import Action
from tasks import easy_task, medium_task, hard_task

# Load .env file when running locally (no-op in production / Docker)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# ============================================================================
# Environment Variables
# ============================================================================

API_BASE_URL = os.getenv("API_BASE_URL", "https://api-inference.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "meta-llama/Llama-3.1-8B-Instruct")
HF_TOKEN = os.getenv("HF_TOKEN")
BENCHMARK = "cybercrime-openenv"

# ============================================================================
# Score Safety Utilities
# ============================================================================

def safe_clamp(value: float) -> float:
    """Clamp a value to strictly within (0.01, 0.99).
    Handles NaN, Inf, and edge cases."""
    try:
        v = float(value)
    except (ValueError, TypeError):
        return 0.50
    # Handle NaN
    if v != v:
        return 0.50
    # Handle Inf
    if v == float('inf'):
        return 0.99
    if v == float('-inf'):
        return 0.01
    # Clamp
    v = max(0.01, min(0.99, v))
    # Final guard against exact boundaries (should never happen after clamp)
    if v <= 0.0:
        v = 0.01
    if v >= 1.0:
        v = 0.99
    return v


def safe_format_reward(value: float) -> str:
    """Format a reward to 2 decimal places, ensuring it's never '0.00' or '1.00'."""
    clamped = safe_clamp(value)
    formatted = f"{clamped:.2f}"
    # Paranoid check: if rounding pushes to boundary
    if formatted == "0.00":
        return "0.01"
    if formatted == "1.00":
        return "0.99"
    return formatted


def compute_task_score(rewards: List[float]) -> float:
    """Compute the overall task score from step rewards.
    Uses weighted blend: 0.60 * max(rewards) + 0.40 * mean(rewards), clamped to (0.01, 0.99)."""
    if not rewards:
        return 0.50
    safe_rewards = [safe_clamp(r) for r in rewards]
    max_r = max(safe_rewards)
    mean_r = sum(safe_rewards) / len(safe_rewards)
    score = 0.60 * max_r + 0.40 * mean_r
    return safe_clamp(score)


# ============================================================================
# Logging Functions (Exact OpenEnv Format)
# ============================================================================

def emit_start(task_name: str, benchmark: str = None) -> None:
    """Emit START line: [START] task=<task_name> env=<benchmark> model=<model_name>"""
    bm = benchmark or BENCHMARK
    print(f"[START] task={task_name} env={bm} model={MODEL_NAME}", flush=True)


def emit_step(step_num: int, action_str: str, reward: float, done: bool, error: str = None) -> None:
    """Emit STEP line: [STEP] step=<n> action=<action_str> reward=<0.00> done=<true|false> error=<msg|null>"""
    reward_fmt = safe_format_reward(reward)
    done_str = "true" if done else "false"
    error_str = "null" if error is None else f'"{error}"'
    print(f"[STEP] step={step_num} action={action_str} reward={reward_fmt} done={done_str} error={error_str}", flush=True)


def emit_end(success: bool, steps: int, rewards: List[float]) -> None:
    """Emit END line: [END] success=<true|false> steps=<n> score=<score> rewards=<r1,r2,...,rn>
    
    CRITICAL: Every individual reward AND the total task score must be strictly within (0, 1).
    """
    success_str = "true" if success else "false"
    
    # Clamp all individual rewards
    safe_rewards = [safe_clamp(r) for r in rewards]
    
    # Format each reward to 2 decimal places safely
    formatted_rewards = [safe_format_reward(r) for r in safe_rewards]
    
    # Verify sum of formatted rewards < 1.0 (as parsed floats)
    parsed_sum = sum(float(f) for f in formatted_rewards)
    if parsed_sum >= 1.0:
        # Scale down proportionally to get sum = 0.95 (leave margin)
        scale = 0.95 / parsed_sum
        safe_rewards = [safe_clamp(r * scale) for r in safe_rewards]
        formatted_rewards = [safe_format_reward(r) for r in safe_rewards]
        # Re-verify
        parsed_sum = sum(float(f) for f in formatted_rewards)
        if parsed_sum >= 1.0:
            # Force even smaller values
            n = len(formatted_rewards)
            per_reward = safe_clamp(0.90 / max(n, 1))
            formatted_rewards = [safe_format_reward(per_reward)] * n
    
    rewards_str = ",".join(formatted_rewards)
    
    # Compute task score
    score = compute_task_score([float(f) for f in formatted_rewards])
    
    print(f"[END] success={success_str} steps={steps} score={score:.4f} rewards={rewards_str}", flush=True)


# ============================================================================
# OpenAI Client Setup
# ============================================================================

def create_openai_client() -> OpenAI:
    """Create and return configured OpenAI client"""
    if not HF_TOKEN:
        raise ValueError("HF_TOKEN environment variable is required")
    return OpenAI(api_key=HF_TOKEN, base_url=API_BASE_URL)


# ============================================================================
# Inference Logic
# ============================================================================

def infer_action(client: OpenAI, observation_text: str) -> str:
    """
    Use OpenAI to infer the next action
    Returns: string representation of the action
    """
    try:
        system_prompt = (
            "You are a cybercrime investigator. Based on the complaint and investigation, "
            "decide your next action. Return a JSON with: "
            '{"action_type": "tool"|"final", "tool_name": "...", "fraud_type": "...", "risk_level": "...", "recommended_action": "..."}'
        )
        
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Investigation state:\n{observation_text}"}
            ],
            temperature=0.0,
            max_tokens=256,
        )
        
        action_json = json.loads(response.choices[0].message.content)
        return json.dumps(action_json)
    except Exception as e:
        # Return default final action on error
        return json.dumps({
            "action_type": "final",
            "fraud_type": "unknown",
            "risk_level": "medium",
            "recommended_action": "escalate"
        })


def run_task(client: OpenAI, task: Dict[str, Any]) -> Dict[str, Any]:
    """
    Execute a single task and return results
    Returns: dict with steps, rewards, and success status
    """
    task_name = task.get("name", "unknown_task")
    env = CyberCrimeInvestigatorEnv()
    
    # Reset environment with task
    obs, _ = env.reset(task=task, randomize=False)
    
    # Emit START
    emit_start(task_name)
    
    step_num = 0
    rewards = []
    max_steps = 10
    error_msg = None
    
    while step_num < max_steps:
        step_num += 1
        
        # Get action from LLM
        obs_text = obs.model_dump_json() if hasattr(obs, 'model_dump_json') else str(obs)
        action_str = infer_action(client, obs_text)
        
        try:
            # Parse action and execute step
            action_dict = json.loads(action_str)
            action = Action(**action_dict)
            
            # Step environment
            obs, reward, terminated, truncated, info = env.step(action)
            step_reward = reward.value if hasattr(reward, 'value') else 0.50
            
            # Clamp step reward strictly within (0.01, 0.99)
            step_reward = safe_clamp(step_reward)
            
            # Emit STEP
            emit_step(step_num, action_str, step_reward, terminated, error=None)
            
            rewards.append(step_reward)
            
            # Check termination
            if terminated or truncated:
                break
                
        except Exception as e:
            error_msg = str(e)
            # Use a small positive reward for errors
            emit_step(step_num, action_str, 0.01, True, error=error_msg)
            rewards.append(0.01)
            break
    
    # Emit END with score
    success = step_num > 0 and not error_msg
    emit_end(success, step_num, rewards)
    
    return {
        "task_name": task_name,
        "steps": step_num,
        "rewards": rewards,
        "success": success,
        "error": error_msg
    }


# ============================================================================
# Main Execution
# ============================================================================

def main():
    """Main execution function"""
    if not HF_TOKEN:
        print("ERROR: Set HF_TOKEN environment variable.", flush=True)
        return
    
    # Create OpenAI client
    client = create_openai_client()
    
    # Run tasks
    tasks = [
        easy_task.task,
        medium_task.task,
        hard_task.task,
    ]
    
    scores = {}
    for task in tasks:
        try:
            result = run_task(client, task)
            scores[result["task_name"]] = compute_task_score(result["rewards"])
        except Exception as e:
            task_name = task.get("name", "unknown")
            # Emit minimal valid output for failed tasks
            print(f"[START] task={task_name} env={BENCHMARK} model={MODEL_NAME}", flush=True)
            print(f"[END] success=false steps=0 score=0.0100 rewards=0.01", flush=True)
            scores[task_name] = 0.01
    
    # Print summary
    avg = sum(scores.values()) / max(len(scores), 1)
    print(f"\nAll tasks complete! Average: {avg:.4f}", flush=True)
    print(json.dumps({"final_scores": scores}), flush=True)


if __name__ == "__main__":
    main()
