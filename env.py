"""
Features:
  - Evidence chain mechanics (tools unlock new leads)
  - Dense reward shaping (relevance, redundancy, efficiency)
  - Contradiction detection for hard tasks
  - Per-step reward cap: 0.09
  - Episode reward sum: always < 1.0
"""

import random
import copy
import gymnasium as gym
from gymnasium import spaces
from models import (
    Observation, Action, Reward, MIN_REWARD, MAX_REWARD,
    INVESTIGATION_TOOLS
)
from graders.fraud_grader import grade_final_decision, grade_tool_step, safe_clamp
from typing import Tuple, Dict, Any, Union, List


class CyberCrimeInvestigatorEnv(gym.Env):
    """
    Autonomous cybercrime investigation environment.
    
    The agent receives a complaint and must:
    1. Gather evidence using investigation tools
    2. Build an evidence chain
    3. Classify the fraud type, assess risk, and recommend action
    
    Reward shaping:
    - Relevant tool usage: higher reward
    - Redundant tool usage: minimal reward
    - Red herring tools: low reward
    - Efficient investigation: bonus in final score
    - Evidence-based verdict: higher final score
    """
    
    metadata = {"render_modes": ["human"]}

    def __init__(self):
        super(CyberCrimeInvestigatorEnv, self).__init__()
        self.current_task = None
        self._observation = None
        self.done = False
        self.max_steps = 10
        self.cumulative_step_rewards = 0.0
        self.tools_used = []
        self.evidence_chain = []
        
        self.action_space = spaces.Dict({
            "action_type": spaces.Discrete(2),
            "tool_name": spaces.Text(max_length=100),
            "fraud_type": spaces.Text(max_length=100),
            "risk_level": spaces.Text(max_length=20),
            "recommended_action": spaces.Text(max_length=100),
            "confidence": spaces.Box(low=0.0, high=1.0, shape=()),
            "reasoning": spaces.Text(max_length=500),
        })
        
        self.observation_space = spaces.Dict({
            "complaint_text": spaces.Text(max_length=5000),
            "phone_number": spaces.Text(max_length=20),
            "ip_address": spaces.Text(max_length=45),
            "step_count": spaces.Discrete(11),
            "evidence_collected": spaces.Sequence(spaces.Text(max_length=1000)),
            "available_leads": spaces.Sequence(spaces.Text(max_length=200)),
            "contradictions_found": spaces.Sequence(spaces.Text(max_length=200)),
        })

    # ========================================================================
    # Task Randomization (prevents memorization)
    # ========================================================================
    
    def _randomize_task_data(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Procedurally manipulates task data every episode."""
        obs = task["initial_observation"]
        gt = task["ground_truth"]

        # Randomize financial amounts
        if obs.get("transaction_amount") is not None:
            multiplier = random.uniform(0.4, 3.5)
            obs["transaction_amount"] = round(obs["transaction_amount"] * multiplier, 2)
            if obs["transaction_amount"] > 100000.0:
                gt["risk_level"] = "critical"
            elif obs["transaction_amount"] < 10000.0 and gt["risk_level"] in ["critical", "high"]:
                gt["risk_level"] = "medium"

        # Randomize victim age
        if obs.get("victim_age") is not None:
            obs["victim_age"] = max(18, min(80, obs["victim_age"] + random.randint(-12, 12)))

        # Randomize phone number
        if obs.get("phone_number") is not None:
            prefix = obs["phone_number"][:-4]
            obs["phone_number"] = f"{prefix}{random.randint(1000, 9999)}"

        # Randomize IP address
        if obs.get("ip_address") is not None:
            parts = obs["ip_address"].split(".")
            if len(parts) == 4:
                parts[2] = str(random.randint(0, 254))
                parts[3] = str(random.randint(1, 254))
                obs["ip_address"] = ".".join(parts)

        # Randomize previous reports count
        if "previous_reports" in obs:
            obs["previous_reports"] = random.choice([0, 0, 1, 2, 3, 5, 8, 12])

        # Randomize digital literacy
        if obs.get("digital_literacy_level") is not None and random.random() < 0.35:
            obs["digital_literacy_level"] = random.choice(["low", "medium", "high"])

        # Add noise to complaint text
        noise_phrases = [
            " Please help me quickly.",
            " I am very stressed about this.",
            " Do I need to contact the police?",
            " They sounded extremely convincing.",
            " I replied before I realized what was happening.",
            " My bank has not responded to my complaint yet.",
            " This happened very late at night.",
            " I have never experienced anything like this before.",
            " I am not sure if I made a mistake.",
            " Several of my contacts received the same message.",
        ]
        obs["complaint_text"] += random.choice(noise_phrases)
        return task

    # ========================================================================
    # Tool Execution Engine
    # ========================================================================
    
    def _execute_tool(self, tool_name: str) -> Dict[str, Any]:
        """Execute an investigation tool and return structured JSON evidence."""
        hidden_evidence = self.current_task.get("hidden_evidence", {})
        
        if tool_name in hidden_evidence:
            result = hidden_evidence[tool_name]
            # Check for evidence chain unlocks
            leads = self.current_task.get("evidence_chains", {}).get(tool_name, [])
            return {
                "status": "found",
                "data": result,
                "new_leads": leads
            }
        else:
            return {
                "status": "no_data",
                "data": {"message": f"No records found for {tool_name}"},
                "new_leads": []
            }

    # ========================================================================
    # Core Gymnasium Methods
    # ========================================================================
    
    def reset(self, task: Dict[str, Any] = None, randomize: bool = True) -> Tuple[Observation, Dict[str, Any]]:
        """Resets the environment with a new task."""
        if task is None:
            from tasks import easy_task
            task = easy_task.task
        
        self.current_task = copy.deepcopy(task)

        if randomize:
            self.current_task = self._randomize_task_data(self.current_task)
        else:
            noise = random.choice([
                " Please help me.", " I am worried.", " What should I do?",
                " This is urgent.", " I need assistance.",
            ])
            self.current_task["initial_observation"]["complaint_text"] += noise

        self.done = False
        self.cumulative_step_rewards = 0.0
        self.tools_used = []
        self.evidence_chain = []

        obs_data = self.current_task["initial_observation"]
        
        # Add initial leads from task
        initial_leads = self.current_task.get("initial_leads", [])
        obs_data["available_leads"] = initial_leads
        obs_data["evidence_collected"] = []
        obs_data["contradictions_found"] = []
        obs_data["confidence_score"] = 0.0
        obs_data["step_count"] = 0
        obs_data["max_steps"] = self.max_steps
        
        self._observation = Observation(**obs_data)
        return self._observation, {"task_name": self.current_task.get("name", "unknown")}

    def state(self) -> Tuple[Observation, Dict[str, Any]]:
        """Returns current observation and metadata."""
        if self._observation is None:
            raise RuntimeError("Environment not reset. Call reset() first.")
        return self._observation, {
            "step_count": self._observation.step_count,
            "done": self.done,
            "tools_used": self.tools_used.copy(),
            "evidence_count": len(self.evidence_chain),
            "cumulative_reward": self.cumulative_step_rewards
        }

    def step(self, action: Union[Action, dict]) -> Tuple[Observation, Reward, bool, bool, Dict[str, Any]]:
        """Execute one investigation step."""
        if self.done:
            raise RuntimeError("Episode done. Call reset().")
            
        if isinstance(action, dict):
            action = Action(**action)
            
        self._observation.step_count += 1
        info = {}
        
        gt = self.current_task.get("ground_truth", {})
        relevant_tools = gt.get("relevant_tools", [])
        red_herring_tools = gt.get("red_herring_tools", [])
        
        if action.action_type == "tool":
            return self._handle_tool_action(action, info, relevant_tools, red_herring_tools)
        elif action.action_type == "final":
            return self._handle_final_action(action, info)
        else:
            raise ValueError("Invalid action_type. Must be 'tool' or 'final'.")

    # ========================================================================
    # Action Handlers
    # ========================================================================
    
    def _handle_tool_action(
        self, action: Action, info: Dict,
        relevant_tools: List[str], red_herring_tools: List[str]
    ) -> Tuple[Observation, Reward, bool, bool, Dict]:
        """Handle a tool investigation action."""
        tool = action.tool_name or ""
        
        # Grade tool step
        step_reward = grade_tool_step(
            tool, relevant_tools, self.tools_used, red_herring_tools
        )
        
        # Execute tool
        tool_result = self._execute_tool(tool)
        
        # Store evidence
        if tool_result["status"] == "found":
            evidence_entry = {
                "tool": tool,
                "data": tool_result["data"],
                "step": self._observation.step_count
            }
            self.evidence_chain.append(evidence_entry)
            self._observation.evidence_collected.append(evidence_entry)
            
            # Process new leads from evidence chain
            for lead in tool_result.get("new_leads", []):
                if lead not in self._observation.available_leads:
                    self._observation.available_leads.append(lead)
        
        # Store tool result in observation
        self._observation.tool_results[tool] = tool_result["data"]
        
        # Track tool usage
        if tool not in self.tools_used:
            self.tools_used.append(tool)
        
        # Check for contradictions (hard tasks)
        contradictions = self.current_task.get("contradictions", {})
        if tool in contradictions:
            for c in contradictions[tool]:
                if c not in self._observation.contradictions_found:
                    self._observation.contradictions_found.append(c)
        
        # Update confidence estimate
        relevant_found = len([t for t in self.tools_used if t in relevant_tools])
        self._observation.confidence_score = min(0.95, relevant_found * 0.2)
        
        # Accumulate reward
        self.cumulative_step_rewards += step_reward
        
        reward = Reward(
            value=step_reward,
            reason=f"Tool '{tool}': {tool_result['status']}",
            components={"tool_relevance": step_reward}
        )
        
        # Check max steps
        if self._observation.step_count >= self.max_steps:
            self.done = True
            info["termination"] = "max_steps_reached"
            return self._observation, reward, False, True, info
            
        return self._observation, reward, False, False, info

    def _handle_final_action(
        self, action: Action, info: Dict
    ) -> Tuple[Observation, Reward, bool, bool, Dict]:
        """Handle the final verdict action."""
        gt = self.current_task.get("ground_truth", {})
        
        # Multi-dimensional grading
        final_score = grade_final_decision(
            action=action,
            ground_truth=gt,
            tools_used=self.tools_used,
            steps_taken=self._observation.step_count,
            evidence_collected=self.evidence_chain
        )
        
        # Ensure total doesn't exceed safety limit
        remaining_budget = 0.90 - self.cumulative_step_rewards
        step_reward = safe_clamp(min(final_score, remaining_budget))
        
        self.cumulative_step_rewards += step_reward
        self.done = True
        
        # Rich info for analysis
        info["grader_score"] = safe_clamp(final_score)
        info["final_episodic_reward"] = safe_clamp(self.cumulative_step_rewards)
        info["tools_used"] = self.tools_used
        info["evidence_count"] = len(self.evidence_chain)
        info["steps_taken"] = self._observation.step_count
        
        reason = "Investigation concluded."
        if final_score >= 0.07:
            reason = "Excellent investigation with accurate verdict."
        elif final_score >= 0.05:
            reason = "Good investigation, mostly correct verdict."
        elif final_score >= 0.03:
            reason = "Partial investigation, some errors in verdict."
        else:
            reason = "Poor investigation or incorrect verdict."
        
        reward = Reward(
            value=step_reward,
            reason=reason,
            components={
                "grader_score": final_score,
                "efficiency_bonus": safe_clamp(0.01 if self._observation.step_count <= 4 else 0.0)
            }
        )
        
        return self._observation, reward, True, False, info
