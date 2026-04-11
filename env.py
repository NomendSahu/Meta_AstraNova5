import random
import copy
import gymnasium as gym
from gymnasium import spaces
from models import Observation, Action, Reward
from graders.fraud_grader import grade_final_decision
from typing import Tuple, Dict, Any, Union


def safe_clamp(value: float) -> float:
    """Clamp a value to strictly within (0.01, 0.99).
    Handles NaN, Inf, and edge cases."""
    try:
        v = float(value)
    except (ValueError, TypeError):
        return 0.50
    if v != v:  # NaN
        return 0.50
    if v == float('inf'):
        return 0.99
    if v == float('-inf'):
        return 0.01
    v = max(0.01, min(0.99, v))
    if v <= 0.0:
        v = 0.01
    if v >= 1.0:
        v = 0.99
    return v


class CyberCrimeInvestigatorEnv(gym.Env):
    metadata = {"render_modes": ["human"]}
    # Tool rewards are small so the total episode return stays strictly in (0, 1).
    # With max 5 tool steps the worst-case cumulative is 5 x 0.04 = 0.20.
    TOOL_COSTS = {
        "lookup_phone_reputation": 0.04,
        "trace_transaction": 0.03,
        "ip_geolocation": 0.04,
        "domain_whois": 0.04,
        "check_previous_reports": 0.04,
        "detect_fraud_network": 0.03,
    }

    def _randomize_task_data(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Procedurally manipulates the task data every episode to prevent memorization."""
        obs = task["initial_observation"]
        gt  = task["ground_truth"]

        if obs.get("transaction_amount") is not None:
            multiplier = random.uniform(0.4, 3.5)
            obs["transaction_amount"] = round(obs["transaction_amount"] * multiplier, 2)

            if obs["transaction_amount"] > 100000.0:
                gt["risk_level"] = "critical"
            elif obs["transaction_amount"] < 10000.0 and gt["risk_level"] in ["critical", "high"]:
                gt["risk_level"] = "medium"
            elif 10000.0 <= obs["transaction_amount"] <= 40000.0:
                if random.random() < 0.4:
                    gt["risk_level"] = "high"

        if obs.get("victim_age") is not None:
            obs["victim_age"] = max(18, min(80, obs["victim_age"] + random.randint(-12, 12)))

        if obs.get("phone_number") is not None:
            prefix = obs["phone_number"][:-4]
            obs["phone_number"] = f"{prefix}{random.randint(1000, 9999)}"

        if obs.get("ip_address") is not None:
            parts = obs["ip_address"].split(".")
            if len(parts) == 4:
                parts[2] = str(random.randint(0, 254))
                parts[3] = str(random.randint(1, 254))
                obs["ip_address"] = ".".join(parts)

        if "previous_reports" in obs:
            obs["previous_reports"] = random.choice([0, 0, 1, 2, 3, 5, 8, 12])

        if obs.get("digital_literacy_level") is not None and random.random() < 0.35:
            obs["digital_literacy_level"] = random.choice(["low", "medium", "high"])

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

    def __init__(self):
        super(CyberCrimeInvestigatorEnv, self).__init__()
        self.current_task = None
        self._observation = None
        self.done = False
        self.max_steps = 5
        self.cumulative_step_rewards = 0.0
        
        self.action_space = spaces.Dict({
            "action_type": spaces.Discrete(2),
            "tool_name": spaces.Text(max_length=100),
            "fraud_type": spaces.Text(max_length=100),
            "risk_level": spaces.Text(max_length=100),
            "recommended_action": spaces.Text(max_length=100)
        })
        
        self.observation_space = spaces.Dict({
            "complaint_text": spaces.Text(max_length=5000),
            "phone_number": spaces.Text(max_length=20),
            "ip_address": spaces.Text(max_length=45),
            "step_count": spaces.Discrete(10)
        })

    def reset(self, task: Dict[str, Any] = None, randomize: bool = True) -> Tuple[Observation, Dict[str, Any]]:
        """Resets the environment with a new task."""
        if task is None:
            # Default task for parameterless reset
            from tasks import easy_task
            task = easy_task.task
        
        self.current_task = copy.deepcopy(task)

        if randomize:
            self.current_task = self._randomize_task_data(self.current_task)
        else:
            noise_phrases = [
                " Please help me quickly.",
                " I am very stressed about this.",
                " Do I need to contact the police?",
                " They sounded extremely convincing.",
                " I replied before I realized what was happening.",
                " My bank has not responded to my complaint yet.",
                " This happened very late at night.",
                " Several of my contacts received the same message.",
            ]
            obs = self.current_task["initial_observation"]
            obs["complaint_text"] += random.choice(noise_phrases)

        self.done = False
        self.cumulative_step_rewards = 0.0

        obs_data = self.current_task["initial_observation"]
        self._observation = Observation(**obs_data)
        
        return self._observation, {}

    def state(self) -> Tuple[Observation, Dict[str, Any]]:
        """Returns the current observation and environment state metadata."""
        if self._observation is None:
            raise RuntimeError("Environment has not been reset yet. Call reset() before state().")

        return self._observation, {
            "step_count": self._observation.step_count,
            "done": self.done,
            "tool_results": self._observation.tool_results.copy()
        }

    def step(self, action: Union[Action, dict]) -> Tuple[Observation, Reward, bool, bool, Dict[str, Any]]:
        if self.done:
            raise RuntimeError("Episode is already done. Call reset().")
            
        if isinstance(action, dict):
            action = Action(**action)
            
        self._observation.step_count += 1
        info = {}
        
        if action.action_type == "tool":
            tool = action.tool_name
            hidden_evidence = self.current_task.get("hidden_evidence", {})
            
            if tool in self._observation.tool_results:
                step_reward_val = 0.02
                reason = f"Redundant tool usage: {tool} already queried."
            elif tool in hidden_evidence:
                self._observation.tool_results[tool] = hidden_evidence[tool]
                step_reward_val = self.TOOL_COSTS.get(tool, 0.03)
                reason = f"Evidence gathered using {tool}."
            else:
                step_reward_val = 0.02
                reason = f"Invalid tool or no evidence available for {tool}."
            
            # Clamp step reward
            step_reward_val = safe_clamp(step_reward_val)
            self.cumulative_step_rewards += step_reward_val
            reward = Reward(value=step_reward_val, reason=reason)
            
            if self._observation.step_count >= self.max_steps:
                self.done = True
                info["termination"] = "max_steps_reached"
                min_reward = Reward(value=0.01, reason="Max steps reached without final decision.")
                return self._observation, min_reward, False, True, info
                
            return self._observation, reward, False, False, info

        elif action.action_type == "final":
            ground_truth = self.current_task["ground_truth"]
            base_score = grade_final_decision(action, ground_truth)
            
            # Bonus for fraud network detection (capped)
            if "detect_fraud_network" in self._observation.tool_results and base_score >= 0.60:
                base_score = min(0.95, base_score + 0.08)
            
            # Penalty for bad classification
            if base_score < 0.50:
                base_score = max(0.01, base_score * 0.5)
                reason = "Incorrect classification or false accusation."
            else:
                reason = "Investigation concluded successfully."
                
            # Bound total episodic reward strictly between (0.01, 0.95)
            expected_total = base_score + self.cumulative_step_rewards
            bounded_total = safe_clamp(min(0.95, expected_total))
            
            step_reward_val = bounded_total - self.cumulative_step_rewards
            # Ensure step reward itself is valid
            step_reward_val = safe_clamp(step_reward_val)
            self.cumulative_step_rewards += step_reward_val
            
            self.done = True
            final_reward = safe_clamp(self.cumulative_step_rewards)
            base_bounded = safe_clamp(base_score)
            info["final_episodic_reward"] = final_reward
            info["base_score"] = base_bounded
            
            return self._observation, Reward(value=step_reward_val, reason=reason), True, False, info
            
        else:
            raise ValueError("Invalid action_type. Must be 'tool' or 'final'.")
