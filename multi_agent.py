"\"\"\"
Multi-Agent Collaboration Mode
Allows 2+ RL agents to collaborate on complex investigations:
- Agent 1: Financial Analyst (focuses on transaction tracing, blockchain analysis)
- Agent 2: Cyber Forensics Expert (focuses on malware analysis, network forensics)

Features:
- Shared observation space with role-specific perspectives
- Collaborative reward splitting based on contribution
- Turn-based or simultaneous action modes
- Evidence sharing between agents
\"\"\"

from typing import List, Dict, Any, Tuple, Optional
from pydantic import BaseModel, Field
from models import Action, Observation, Reward
from env import CyberCrimeInvestigatorEnv
import copy


class AgentRole(BaseModel):
    \"\"\"Define an agent's role and specialization\"\"\"
    agent_id: int
    role: str = Field(description=\"financial_analyst or cyber_forensics or legal_coordinator\")
    specializations: List[str] = Field(default_factory=list, description=\"Tools this agent is expert in\")
    contribution_score: float = 0.0


class MultiAgentAction(BaseModel):
    \"\"\"Action from multiple agents in collaboration mode\"\"\"
    agent_id: int
    action: Action


class MultiAgentObservation(BaseModel):
    \"\"\"Extended observation with multi-agent context\"\"\"
    base_observation: Dict[str, Any]
    agent_perspectives: Dict[int, Dict[str, Any]] = Field(default_factory=dict)
    shared_evidence: List[Dict[str, Any]] = Field(default_factory=list)
    agent_contributions: Dict[int, float] = Field(default_factory=dict)


# ============================================================================
# Role Definitions
# ============================================================================

AGENT_ROLES = {
    \"financial_analyst\": {
        \"description\": \"Expert in financial forensics, transaction tracing, blockchain analysis\",
        \"expert_tools\": [
            \"trace_transaction\",
            \"trace_crypto_transaction\",
            \"analyze_blockchain\",
            \"check_shell_company\",
            \"bank_bin_lookup\"
        ],
        \"skill_bonus\": 1.2  # 20% better performance with specialized tools
    },
    
    \"cyber_forensics\": {
        \"description\": \"Expert in malware analysis, network forensics, C2 infrastructure\",
        \"expert_tools\": [
            \"analyze_malware_sample\",
            \"trace_c2_infrastructure\",
            \"ip_geolocation\",
            \"domain_whois\",
            \"analyze_lateral_movement\",
            \"threat_intelligence_lookup\"
        ],
        \"skill_bonus\": 1.2
    },
    
    \"legal_coordinator\": {
        \"description\": \"Expert in law enforcement coordination, international cooperation\",
        \"expert_tools\": [
            \"check_previous_reports\",
            \"international_cooperation_check\",
            \"detect_fraud_network\"
        ],
        \"skill_bonus\": 1.15
    }
}


class MultiAgentEnv(CyberCrimeInvestigatorEnv):
    \"\"\"
    Multi-Agent Collaborative Investigation Environment
    
    Extends the base environment to support multiple agents working together.
    \"\"\"
    
    def __init__(self, num_agents: int = 2, collaboration_mode: str = \"turn_based\"):
        super().__init__()
        self.num_agents = num_agents
        self.collaboration_mode = collaboration_mode  # \"turn_based\" or \"simultaneous\"
        self.agents: List[AgentRole] = []
        self.current_turn = 0
        self.agent_histories: Dict[int, List[Dict]] = {}
        self.shared_evidence_pool: List[Dict] = []
        
    def reset_multi_agent(
        self, 
        task: Dict[str, Any], 
        agent_roles: List[str],
        randomize: bool = True
    ) -> Tuple[MultiAgentObservation, Dict[str, Any]]:
        \"\"\"
        Reset environment for multi-agent collaboration
        
        Args:
            task: Task dictionary
            agent_roles: List of role names for each agent (e.g., ['financial_analyst', 'cyber_forensics'])
            randomize: Whether to randomize task data
        \"\"\"
        # Reset base environment
        base_obs, info = self.reset(task, randomize)
        
        # Initialize agents
        self.agents = []
        self.agent_histories = {}
        for i, role_name in enumerate(agent_roles):
            role_config = AGENT_ROLES.get(role_name, AGENT_ROLES[\"cyber_forensics\"])
            agent = AgentRole(
                agent_id=i,
                role=role_name,
                specializations=role_config[\"expert_tools\"],
                contribution_score=0.0
            )
            self.agents.append(agent)
            self.agent_histories[i] = []
        
        self.shared_evidence_pool = []
        self.current_turn = 0
        
        # Create multi-agent observation
        multi_obs = MultiAgentObservation(
            base_observation=base_obs.model_dump(),
            agent_perspectives={},
            shared_evidence=[],
            agent_contributions={i: 0.0 for i in range(len(self.agents))}
        )
        
        # Generate role-specific perspectives
        for agent in self.agents:
            multi_obs.agent_perspectives[agent.agent_id] = self._get_agent_perspective(agent, base_obs)
        
        info[\"multi_agent_mode\"] = True
        info[\"num_agents\"] = self.num_agents
        info[\"agent_roles\"] = [a.role for a in self.agents]
        
        return multi_obs, info
    
    def _get_agent_perspective(self, agent: AgentRole, observation: Observation) -> Dict[str, Any]:
        \"\"\"Generate role-specific perspective for an agent\"\"\"
        perspective = {
            \"agent_id\": agent.agent_id,
            \"role\": agent.role,
            \"recommended_tools\": agent.specializations,
            \"skill_bonus\": AGENT_ROLES[agent.role][\"skill_bonus\"]
        }
        
        # Highlight relevant information based on role
        if agent.role == \"financial_analyst\":
            perspective[\"focus_areas\"] = [
                f\"Transaction Amount: {observation.transaction_amount}\",
                f\"UPI ID: {observation.upi_id}\",
                \"Suggested action: Trace financial flows\"
            ]
        elif agent.role == \"cyber_forensics\":
            perspective[\"focus_areas\"] = [
                f\"IP Address: {observation.ip_address}\",
                f\"Suspect Domain: {observation.suspect_domain}\",
                \"Suggested action: Analyze technical artifacts\"
            ]
        elif agent.role == \"legal_coordinator\":
            perspective[\"focus_areas\"] = [
                f\"Previous Reports: {observation.previous_reports}\",
                f\"Victim Location: {observation.victim_location}\",
                \"Suggested action: Check law enforcement databases\"
            ]
        
        return perspective
    
    def step_multi_agent(
        self, 
        actions: List[MultiAgentAction]
    ) -> Tuple[MultiAgentObservation, Dict[int, Reward], bool, bool, Dict[str, Any]]:
        \"\"\"
        Execute multi-agent step
        
        Args:
            actions: List of actions from each agent
        
        Returns:
            (multi_agent_observation, agent_rewards_dict, terminated, truncated, info)
        \"\"\"
        agent_rewards = {}
        total_step_reward = 0.0
        
        # Process each agent's action
        for multi_action in actions:
            agent_id = multi_action.agent_id
            action = multi_action.action
            agent = self.agents[agent_id]
            
            # Execute action in base environment
            obs, reward, terminated, truncated, info = self.step(action)
            
            # Apply skill bonus if using specialized tool
            if action.action_type == \"tool\" and action.tool_name in agent.specializations:
                skill_bonus = AGENT_ROLES[agent.role][\"skill_bonus\"]
                boosted_reward = reward.value * skill_bonus
                boosted_reward = max(0.01, min(0.09, boosted_reward))  # Clamp
                reward.value = boosted_reward
                reward.reason += f\" (Specialist bonus: +{int((skill_bonus-1)*100)}%)\"
            
            # Track contribution
            agent.contribution_score += reward.value
            agent_rewards[agent_id] = reward
            total_step_reward += reward.value
            
            # Store action in history
            self.agent_histories[agent_id].append({
                \"action\": action.model_dump(),
                \"reward\": reward.value,
                \"reason\": reward.reason
            })
            
            # Add evidence to shared pool
            if action.action_type == \"tool\" and action.tool_name in obs.tool_results:
                self.shared_evidence_pool.append({
                    \"discovered_by_agent\": agent_id,
                    \"agent_role\": agent.role,
                    \"tool\": action.tool_name,
                    \"result\": obs.tool_results[action.tool_name]
                })
        
        # Create multi-agent observation
        multi_obs = MultiAgentObservation(
            base_observation=obs.model_dump(),
            agent_perspectives={},
            shared_evidence=self.shared_evidence_pool,
            agent_contributions={a.agent_id: a.contribution_score for a in self.agents}
        )
        
        # Update perspectives
        for agent in self.agents:
            multi_obs.agent_perspectives[agent.agent_id] = self._get_agent_perspective(agent, obs)
        
        # Add collaboration metrics to info
        info[\"collaboration_metrics\"] = {
            \"total_team_reward\": sum(r.value for r in agent_rewards.values()),
            \"agent_contributions\": {a.agent_id: a.contribution_score for a in self.agents},
            \"shared_evidence_count\": len(self.shared_evidence_pool),
            \"collaboration_efficiency\": self._calculate_collaboration_efficiency()
        }
        
        return multi_obs, agent_rewards, terminated, truncated, info
    
    def _calculate_collaboration_efficiency(self) -> float:
        \"\"\"
        Calculate how well agents are collaborating
        
        Higher score if:
        - Agents use complementary tools (not duplicating work)
        - Both agents contribute roughly equally
        - Evidence is shared and built upon
        \"\"\"
        if not self.agents or not self.agent_histories:
            return 0.0
        
        # Check tool diversity (agents using different tools)
        all_tools_used = set()
        agent_tool_sets = []
        for agent_id, history in self.agent_histories.items():
            tools = {entry[\"action\"].get(\"tool_name\") for entry in history if entry[\"action\"].get(\"tool_name\")}
            agent_tool_sets.append(tools)
            all_tools_used.update(tools)
        
        # Calculate overlap (lower is better for collaboration)
        if len(agent_tool_sets) >= 2:
            overlap = len(agent_tool_sets[0].intersection(agent_tool_sets[1]))
            diversity_score = 1.0 - (overlap / max(1, len(all_tools_used)))
        else:
            diversity_score = 0.5
        
        # Check contribution balance (closer to 50/50 is better)
        contributions = [a.contribution_score for a in self.agents]
        if sum(contributions) > 0:
            balance = 1.0 - abs(contributions[0] - contributions[1]) / sum(contributions)
        else:
            balance = 0.5
        
        # Combined efficiency score
        efficiency = (diversity_score * 0.6 + balance * 0.4)
        return round(efficiency, 3)


def create_multi_agent_team(roles: List[str]) -> List[AgentRole]:
    \"\"\"
    Helper function to create a team of agents
    
    Args:
        roles: List of role names
    
    Returns:
        List of configured AgentRole objects
    \"\"\"
    team = []
    for i, role_name in enumerate(roles):
        role_config = AGENT_ROLES.get(role_name, AGENT_ROLES[\"cyber_forensics\"])
        agent = AgentRole(
            agent_id=i,
            role=role_name,
            specializations=role_config[\"expert_tools\"],
            contribution_score=0.0
        )
        team.append(agent)
    return team
"
