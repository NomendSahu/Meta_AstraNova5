from pydantic import BaseModel, Field, field_validator
from typing import Optional, Dict, Any
import math

class Observation(BaseModel):
    complaint_text: str
    phone_number: Optional[str] = None
    transaction_amount: Optional[float] = None
    upi_id: Optional[str] = None
    ip_address: Optional[str] = None
    previous_reports: int = 0
    victim_age: Optional[int] = None
    digital_literacy_level: Optional[str] = None
    
    # Environment state trackers
    tool_results: Dict[str, str] = Field(default_factory=dict)
    step_count: int = 0

class Action(BaseModel):
    action_type: str = Field(description="Must be 'tool' or 'final'")
    
    # Tool action
    tool_name: Optional[str] = Field(
        None, 
        description="lookup_phone_reputation, trace_transaction, ip_geolocation, domain_whois, check_previous_reports"
    )
    
    # Final action
    fraud_type: Optional[str] = Field(
        None, 
        description="phishing, otp_fraud, fake_loan_app, investment_scam"
    )
    risk_level: Optional[str] = Field(
        None, 
        description="low, medium, high, critical"
    )
    recommended_action: Optional[str] = Field(
        None, 
        description="freeze_account, block_phone, alert_bank, report_cybercrime, monitor"
    )

class Reward(BaseModel):
    value: float
    reason: str
    
    @field_validator('value', mode='before')
    @classmethod
    def clamp_reward_value(cls, v):
        """Clamp reward value to strictly between 0.01 and 0.99."""
        try:
            v = float(v)
        except (ValueError, TypeError):
            return 0.50
        # Handle NaN
        if v != v:
            return 0.50
        # Handle Inf
        if math.isinf(v):
            return 0.99 if v > 0 else 0.01
        # Clamp to valid range
        v = max(0.01, min(0.99, v))
        # Final guard
        if v <= 0.0:
            v = 0.01
        if v >= 1.0:
            v = 0.99
        return v
