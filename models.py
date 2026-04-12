"""
CyberCrime Investigation Environment - Data Models
"""

from pydantic import BaseModel, Field, field_validator
from typing import Optional, Dict, Any, List
import math

# ============================================================================
# Constants
# ============================================================================

MIN_REWARD = 0.01
MAX_REWARD = 0.09  # Hard cap per step (validator requirement)

# Fraud type taxonomy
FRAUD_TYPES = [
    \"phishing\", \"vishing\", \"otp_fraud\", \"sim_swap\",
    \"investment_scam\", \"crypto_fraud\", \"fake_loan_app\",
    \"identity_theft\", \"advance_fee_fraud\", \"romance_scam\",
    \"crypto_money_laundering\", \"ransomware_attack\"  # Expert-level types
]

# Risk levels (ordered for adjacent scoring)
RISK_LEVELS = ["low", "medium", "high", "critical"]

# Recommended actions
RECOMMENDED_ACTIONS = [
    \"monitor\", \"alert_bank\", \"block_phone\", \"freeze_account\",
    \"report_cybercrime\", \"seize_assets\", \"arrest_warrant\",
    \"international_law_enforcement\"  # Expert-level action
]

# Available investigation tools
INVESTIGATION_TOOLS = [
    \"lookup_phone_reputation\",
    \"trace_transaction\",
    \"ip_geolocation\",
    \"domain_whois\",
    \"check_previous_reports\",
    \"analyze_fraud_network\",
    \"device_fingerprint\",
    \"bank_bin_lookup\",
    # Expert-level tools
    \"trace_crypto_transaction\",
    \"analyze_blockchain\",
    \"check_shell_company\",
    \"trace_ransomware_connection\",
    \"international_cooperation_check\",
    \"analyze_malware_sample\",
    \"trace_c2_infrastructure\",
    \"analyze_spearphishing_email\",
    \"check_data_exfiltration\",
    \"analyze_lateral_movement\",
    \"threat_intelligence_lookup\"
]

# Fraud type similarity groups for partial credit
FRAUD_TYPE_SIMILARITY = {
    \"phishing\": [\"vishing\", \"identity_theft\"],
    \"vishing\": [\"phishing\", \"identity_theft\"],
    \"otp_fraud\": [\"sim_swap\", \"identity_theft\"],
    \"sim_swap\": [\"otp_fraud\", \"identity_theft\"],
    \"investment_scam\": [\"advance_fee_fraud\", \"crypto_fraud\"],
    \"crypto_fraud\": [\"investment_scam\", \"advance_fee_fraud\", \"crypto_money_laundering\"],
    \"fake_loan_app\": [\"advance_fee_fraud\", \"phishing\"],
    \"identity_theft\": [\"phishing\", \"sim_swap\"],
    \"advance_fee_fraud\": [\"investment_scam\", \"fake_loan_app\"],
    \"romance_scam\": [\"advance_fee_fraud\", \"investment_scam\"],
    \"crypto_money_laundering\": [\"crypto_fraud\", \"investment_scam\"],
    \"ransomware_attack\": [\"identity_theft\", \"crypto_fraud\"],
}

# ============================================================================
# Evidence Model
# ============================================================================

class EvidenceItem(BaseModel):
    """A single piece of gathered evidence."""
    tool_used: str
    result: Dict[str, Any]
    relevance: str = Field(default="unknown", description="high, medium, low, or red_herring")
    timestamp_step: int = 0

# ============================================================================
# Observation Model
# ============================================================================

class Observation(BaseModel):
    """Rich observation space for cybercrime investigation."""
    # Case information
    complaint_text: str = Field(description="The victim's complaint narrative")
    complaint_category: str = Field(default="unknown", description="Reported category of complaint")
    phone_number: Optional[str] = None
    transaction_amount: Optional[float] = None
    upi_id: Optional[str] = None
    ip_address: Optional[str] = None
    email_address: Optional[str] = None
    suspect_domain: Optional[str] = None
    previous_reports: int = 0
    victim_age: Optional[int] = None
    victim_location: Optional[str] = None
    digital_literacy_level: Optional[str] = None
    reported_timestamp: Optional[str] = None
    transaction_method: Optional[str] = None
    device_type: Optional[str] = None

    # Investigation state
    evidence_collected: List[Dict[str, Any]] = Field(default_factory=list)
    tool_results: Dict[str, Any] = Field(default_factory=dict)
    available_leads: List[str] = Field(default_factory=list)
    contradictions_found: List[str] = Field(default_factory=list)
    confidence_score: float = Field(default=0.0, description="Agent's estimated confidence 0-1")
    step_count: int = 0
    max_steps: int = 10

# ============================================================================
# Action Model
# ============================================================================

class Action(BaseModel):
    """Action space for the investigation agent."""
    action_type: str = Field(description="'tool' for investigation or 'final' for verdict")

    # Tool action fields
    tool_name: Optional[str] = Field(None, description="One of the 8 investigation tools")

    # Final verdict fields
    fraud_type: Optional[str] = Field(None, description="Classification of the fraud")
    risk_level: Optional[str] = Field(None, description="low, medium, high, critical")
    recommended_action: Optional[str] = Field(None, description="Recommended response action")
    confidence: Optional[float] = Field(None, description="Agent's confidence in verdict 0-1")
    reasoning: Optional[str] = Field(None, description="Brief explanation of the verdict")

# ============================================================================
# Reward Model
# ============================================================================

class Reward(BaseModel):
    """Reward signal with strict bounds."""
    value: float
    reason: str
    components: Dict[str, float] = Field(default_factory=dict)

    @field_validator('value', mode='before')
    @classmethod
    def clamp_reward_value(cls, v):
        """Clamp reward strictly to [MIN_REWARD, MAX_REWARD]."""
        try:
            v = float(v)
        except (ValueError, TypeError):
            return 0.05
        if v != v:  # NaN
            return 0.05
        if math.isinf(v):
            return MAX_REWARD if v > 0 else MIN_REWARD
        v = max(MIN_REWARD, min(MAX_REWARD, v))
        if v <= 0.0:
            v = MIN_REWARD
        if v >= 1.0:
            v = MAX_REWARD
        return round(v, 4)

