"""
OpenEnv-Compliant Inference Script for Cybercrime Investigation Environment

Agent strategy:
  1. Analyze complaint to identify likely fraud type
  2. Select relevant investigation tools based on case indicators
  3. Gather evidence systematically, following evidence chains
  4. Make final verdict based on accumulated evidence

Output format (strict OpenEnv spec):
  [START] task=<name> env=cybercrime-openenv model=<model>
  [STEP]  step=<n> action=<action> reward=<r> done=<true|false> error=<null|msg>
  [END]   success=<true|false> steps=<n> score=<s> rewards=<r1,r2,...,rn>

All rewards clamped to max 0.09, episode sum < 1.0.
"""
import json
import os
import sys
from typing import Dict, Any, List
from openai import OpenAI
from env import CyberCrimeInvestigatorEnv
from models import Action, MIN_REWARD, MAX_REWARD, INVESTIGATION_TOOLS
from score_validator import ensure_score_bounds, safe_format_reward, validate_episode_rewards
from tasks import easy_task, easy_task_2, medium_task, medium_task_2, hard_task, hard_task_2

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# ============================================================================
# Configuration
# ============================================================================

API_BASE_URL = os.getenv("API_BASE_URL", "https://api-inference.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "meta-llama/Llama-3.1-8B-Instruct")
HF_TOKEN = os.getenv("HF_TOKEN")
BENCHMARK = "cybercrime-openenv"

# ============================================================================
# Score Safety
# ============================================================================

def compute_task_score(rewards: List[float]) -> float:
    """Compute overall task score from step rewards.
    Weighted: 0.60 * max + 0.40 * mean, clamped to (0.01, 0.09)."""
    if not rewards:
        return 0.05
    safe = [ensure_score_bounds(r) for r in rewards]
    score = 0.60 * max(safe) + 0.40 * (sum(safe) / len(safe))
    return ensure_score_bounds(score)

# ============================================================================
# Logging (Strict OpenEnv Format)
# ============================================================================

def emit_start(task_name: str) -> None:
    print(f"[START] task={task_name} env={BENCHMARK} model={MODEL_NAME}", flush=True)

def emit_step(step_num: int, action_str: str, reward: float, done: bool, error: str = None) -> None:
    reward_fmt = safe_format_reward(reward)
    done_str = "true" if done else "false"
    error_str = "null" if error is None else f'"{error}"'
    print(f"[STEP] step={step_num} action={action_str} reward={reward_fmt} done={done_str} error={error_str}", flush=True)

def emit_end(success: bool, steps: int, rewards: List[float]) -> None:
    success_str = "true" if success else "false"
    safe_rewards, _ = validate_episode_rewards(rewards)
    formatted = [safe_format_reward(r) for r in safe_rewards]
    rewards_str = ",".join(formatted)
    score = compute_task_score(safe_rewards)
    print(f"[END] success={success_str} steps={steps} score={score:.4f} rewards={rewards_str}", flush=True)

# ============================================================================
# LLM Agent
# ============================================================================

def create_client() -> OpenAI:
    if not HF_TOKEN:
        raise ValueError("HF_TOKEN required")
    return OpenAI(api_key=HF_TOKEN, base_url=API_BASE_URL)

SYSTEM_PROMPT = """You are an expert cybercrime investigator AI agent. You must analyze complaints and make investigation decisions.

Available investigation tools:
- lookup_phone_reputation: Check if phone number is linked to fraud
- trace_transaction: Trace money flow and identify mule accounts
- ip_geolocation: Geolocate IP addresses
- domain_whois: Check domain registration and legitimacy
- check_previous_reports: Check for prior complaints and active cases
- analyze_fraud_network: Detect fraud ring patterns and connected entities
- device_fingerprint: Analyze device for compromise indicators
- bank_bin_lookup: Check bank account/card details and merchant info

Fraud types: phishing, vishing, otp_fraud, sim_swap, investment_scam, crypto_fraud, fake_loan_app, identity_theft, advance_fee_fraud, romance_scam
Risk levels: low, medium, high, critical
Actions: monitor, alert_bank, block_phone, freeze_account, report_cybercrime, seize_assets, arrest_warrant

You MUST respond with ONLY a valid JSON object (no markdown, no explanation).

For investigation steps, respond:
{"action_type": "tool", "tool_name": "<tool_name>"}

For final verdict (after gathering enough evidence), respond:
{"action_type": "final", "fraud_type": "<type>", "risk_level": "<level>", "recommended_action": "<action>", "confidence": 0.85, "reasoning": "Brief explanation"}

Strategy:
1. First analyze the complaint to identify fraud indicators
2. Use 2-4 relevant tools to gather evidence
3. When you have enough evidence, make your final verdict
4. Consider contradictions in evidence before deciding"""

def infer_action(client: OpenAI, observation_text: str, step_num: int, max_steps: int) -> str:
    """Use LLM to infer next investigation action."""
    try:
        user_msg = f"""Investigation state (step {step_num}/{max_steps}):
{observation_text}

Decide your next action. If you have gathered enough evidence (usually after 2-4 tools), make your final verdict."""
        
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_msg}
            ],
            temperature=0.0,
            max_tokens=300,
        )
        
        content = response.choices[0].message.content.strip()
        # Try to extract JSON from response
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()
        
        action_dict = json.loads(content)
        return json.dumps(action_dict)
    except Exception:
        # Fallback: rule-based action selection
        return get_fallback_action(observation_text, step_num, max_steps)

def get_fallback_action(obs_text: str, step: int, max_steps: int) -> str:
    """Rule-based fallback when LLM fails."""
    obs_lower = obs_text.lower()
    
    # Determine which tools to use based on complaint keywords
    tool_priority = []
    
    if "domain" in obs_lower or "website" in obs_lower or "link" in obs_lower or ".com" in obs_lower or ".xyz" in obs_lower or ".io" in obs_lower:
        tool_priority.append("domain_whois")
    if "phone" in obs_lower or "call" in obs_lower or "sms" in obs_lower:
        tool_priority.append("lookup_phone_reputation")
    if "transaction" in obs_lower or "transfer" in obs_lower or "upi" in obs_lower or "neft" in obs_lower:
        tool_priority.append("trace_transaction")
    if "invest" in obs_lower or "crypto" in obs_lower or "network" in obs_lower:
        tool_priority.append("analyze_fraud_network")
    if "report" in obs_lower or "victim" in obs_lower:
        tool_priority.append("check_previous_reports")
    if "sim" in obs_lower or "device" in obs_lower or "app" in obs_lower:
        tool_priority.append("device_fingerprint")
    if "ip" in obs_lower or "vpn" in obs_lower:
        tool_priority.append("ip_geolocation")
    if "bank" in obs_lower or "account" in obs_lower or "card" in obs_lower:
        tool_priority.append("bank_bin_lookup")
    
    # Add any missing tools
    for tool in INVESTIGATION_TOOLS:
        if tool not in tool_priority:
            tool_priority.append(tool)
    
    # Use tools for first N steps, then make final decision
    if step <= min(4, max_steps - 1) and step <= len(tool_priority):
        tool = tool_priority[step - 1]
        return json.dumps({"action_type": "tool", "tool_name": tool})
    
    # Determine fraud type from keywords
    fraud_type = "phishing"
    risk_level = "high"
    action = "freeze_account"
    
    if "vishing" in obs_lower or "call" in obs_lower and "bank" in obs_lower:
        fraud_type = "vishing"
        action = "block_phone"
    elif "otp" in obs_lower and ("wifi" in obs_lower or "sms forwarder" in obs_lower):
        fraud_type = "otp_fraud"
        risk_level = "critical"
    elif "sim" in obs_lower and "swap" in obs_lower:
        fraud_type = "sim_swap"
        risk_level = "critical"
    elif "invest" in obs_lower or "ponzi" in obs_lower or "return" in obs_lower:
        fraud_type = "investment_scam"
        risk_level = "critical"
        action = "seize_assets"
    elif "crypto" in obs_lower or "blockchain" in obs_lower or "exchange" in obs_lower:
        fraud_type = "crypto_fraud"
        risk_level = "critical"
        action = "seize_assets"
    elif "link" in obs_lower or "sms" in obs_lower and "click" in obs_lower:
        fraud_type = "phishing"
    
    return json.dumps({
        "action_type": "final",
        "fraud_type": fraud_type,
        "risk_level": risk_level,
        "recommended_action": action,
        "confidence": 0.75,
        "reasoning": "Evidence-based classification from gathered investigation data."
    })

# ============================================================================
# Task Runner
# ============================================================================

def run_task(client: OpenAI, task: Dict[str, Any]) -> Dict[str, Any]:
    """Execute a single investigation task."""
    task_name = task.get("name", "unknown")
    env = CyberCrimeInvestigatorEnv()
    
    obs, info = env.reset(task=task, randomize=False)
    emit_start(task_name)
    
    step_num = 0
    rewards = []
    max_steps = 10
    error_msg = None
    
    while step_num < max_steps:
        step_num += 1
        
        obs_text = obs.model_dump_json() if hasattr(obs, 'model_dump_json') else str(obs)
        action_str = infer_action(client, obs_text, step_num, max_steps)
        
        try:
            action_dict = json.loads(action_str)
            action = Action(**action_dict)
            obs, reward, terminated, truncated, info = env.step(action)
            
            step_reward = ensure_score_bounds(reward.value)
            emit_step(step_num, action_str, step_reward, terminated or truncated, error=None)
            rewards.append(step_reward)
            
            if terminated or truncated:
                break
                
        except Exception as e:
            error_msg = str(e)[:100]
            emit_step(step_num, action_str, MIN_REWARD, True, error=error_msg)
            rewards.append(MIN_REWARD)
            break
    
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
# Main
# ============================================================================

def main():
    if not HF_TOKEN:
        print("ERROR: Set HF_TOKEN environment variable.", flush=True)
        return
    
    client = create_client()
    
    tasks = [
        easy_task.task,
        easy_task_2.task,
        medium_task.task,
        medium_task_2.task,
        hard_task.task,
        hard_task_2.task,
    ]
    
    scores = {}
    for task in tasks:
        try:
            result = run_task(client, task)
            scores[result["task_name"]] = compute_task_score(result["rewards"])
        except Exception as e:
            task_name = task.get("name", "unknown")
            print(f"[START] task={task_name} env={BENCHMARK} model={MODEL_NAME}", flush=True)
            print(f"[END] success=false steps=0 score=0.0100 rewards=0.01", flush=True)
            scores[task_name] = 0.01
    
    avg = sum(scores.values()) / max(len(scores), 1)
    print(f"\nAll tasks complete! Average: {avg:.4f}", flush=True)
    print(json.dumps({"final_scores": scores}), flush=True)

if __name__ == "__main__":
    main()
