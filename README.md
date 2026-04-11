# CyberCrime Investigation Environment (cybercrime-openenv)

**An autonomous RL environment for cybercrime investigation and triage** built for the [Meta PyTorch OpenEnv Hackathon 2026](https://openenv.org).

Trains and evaluates AI agents on real-world cybercrime investigation workflows: evidence gathering, fraud classification, risk assessment, and response recommendation.

---

## Why This Environment?

India reported **31,000+ cybercrime complaints daily** in 2025 (NCRB data). Investigators are overwhelmed, and triage takes hours per case. This environment models the **complete investigation pipeline** so RL/LLM agents can learn to:

1. **Gather evidence** using realistic investigation tools
2. **Identify fraud patterns** from structured data
3. **Handle contradictory evidence** (hard tasks)
4. **Make risk-appropriate decisions** under time pressure

---

## Environment Architecture

```
 Complaint  -->  Agent  -->  Tool Actions  -->  Evidence Chain
    |              |              |                    |
    v              v              v                    v
 Observation    Decision    8 Tools (JSON)     Leads + Contradictions
                  |                                    |
                  v                                    v
            Final Verdict  <-------  Multi-Dimensional Grading
            (fraud_type,             (5 dimensions, partial credit)
             risk_level,
             action)
```

### Episode Flow

```mermaid
stateDiagram-v2
    [*] --> Reset: reset(task)
    Reset --> Investigate: observation
    Investigate --> ToolStep: action_type=tool
    ToolStep --> Investigate: evidence + leads
    ToolStep --> Investigate: contradiction detected
    Investigate --> FinalVerdict: action_type=final
    FinalVerdict --> [*]: reward + grading
```

---

## Tasks (6 scenarios, 3 difficulty levels)

| Task | Difficulty | Fraud Type | Key Challenge |
|------|-----------|------------|---------------|
| `easy_phishing_link` | Easy | Phishing | Clear evidence trail, no red herrings |
| `easy_vishing_call` | Easy | Vishing | Phone-based social engineering |
| `medium_otp_fraud` | Medium | OTP Fraud | Device compromise via WiFi attack |
| `medium_sim_swap` | Medium | SIM Swap | Telecom-level fraud, 1 red herring |
| `hard_investment_scam` | Hard | Investment Scam | Contradictory evidence, Ponzi structure |
| `hard_crypto_laundering` | Hard | Crypto Fraud | International network, money laundering |

### Difficulty Progression

- **Easy**: Linear investigation, 2-3 relevant tools, no red herrings
- **Medium**: Multiple evidence sources to correlate, 3-4 tools, 1 red herring
- **Hard**: Contradictory evidence, red herring tools, 5+ tools needed, network analysis, international scope

---

## Investigation Tools (8)

| Tool | Returns | Use Case |
|------|---------|----------|
| `lookup_phone_reputation` | Spam reports, carrier, VoIP detection | Phone-based fraud |
| `trace_transaction` | Money flow, mule accounts, structuring patterns | Financial fraud |
| `ip_geolocation` | Location, VPN/datacenter detection, threat score | Online attacks |
| `domain_whois` | Registration details, age, SSL, similar domains | Phishing/scam sites |
| `check_previous_reports` | Prior complaints, active cases, total victims | Pattern detection |
| `analyze_fraud_network` | Network size, linked entities, geographic spread | Organized crime |
| `device_fingerprint` | Installed apps, compromise indicators, root status | Device attacks |
| `bank_bin_lookup` | Account holder, merchant details, shell company indicators | Financial fraud |

All tools return **structured JSON** mimicking real investigation API responses.

---

## Grading Rubric (5 Dimensions)

| Dimension | Weight | Scoring Method |
|-----------|--------|----------------|
| **Classification Accuracy** | 35% | Exact=1.0, Similar type=0.5, Related=0.15 |
| **Risk Assessment** | 20% | Exact=1.0, Off-by-1=0.5, Off-by-2=0.2 |
| **Recommended Action** | 15% | Exact=1.0, Same severity=0.7, Adjacent=0.35 |
| **Evidence Quality** | 20% | Tool relevance, red herring avoidance, coverage |
| **Investigation Efficiency** | 10% | Fewer steps for same quality = higher score |

### Partial Credit Examples

```
Ground truth: investment_scam
  - Predicted: investment_scam  -> 1.0 (exact match)
  - Predicted: crypto_fraud     -> 0.5 (similar type)
  - Predicted: advance_fee_fraud -> 0.5 (similar type)  
  - Predicted: phishing          -> 0.15 (valid type but wrong)
  - Predicted: unknown           -> 0.0 (invalid)

Ground truth risk: critical
  - Predicted: critical -> 1.0
  - Predicted: high     -> 0.5 (off by 1)
  - Predicted: medium   -> 0.2 (off by 2)
  - Predicted: low      -> 0.05 (off by 3)
```

---

## Observation Space

```python
{
    # Case Information
    "complaint_text": str,          # Victim's narrative
    "complaint_category": str,      # Reported category
    "phone_number": str | None,     # Suspect/victim phone
    "transaction_amount": float | None,
    "upi_id": str | None,
    "ip_address": str | None,
    "email_address": str | None,
    "suspect_domain": str | None,
    "victim_age": int | None,
    "victim_location": str | None,
    "digital_literacy_level": str | None,  # low/medium/high
    "transaction_method": str | None,
    "device_type": str | None,
    
    # Investigation State (evolves during episode)
    "evidence_collected": list,      # Gathered evidence items
    "tool_results": dict,            # Raw tool outputs
    "available_leads": list,         # Leads from evidence chains
    "contradictions_found": list,    # Contradictions detected
    "confidence_score": float,       # Estimated confidence 0-1
    "step_count": int,               # Current step
    "max_steps": int,                # Episode limit
}
```

## Action Space

```python
# Investigation action (gather evidence)
{"action_type": "tool", "tool_name": "<tool_name>"}

# Final verdict (end episode)
{
    "action_type": "final",
    "fraud_type": "<type>",           # Classification
    "risk_level": "<low|medium|high|critical>",
    "recommended_action": "<action>",  # Response recommendation
    "confidence": 0.85,                # Agent's confidence
    "reasoning": "explanation"          # Brief rationale
}
```

---

## Reward Design

### Dense Reward Shaping

| Event | Reward Range | Description |
|-------|-------------|-------------|
| Relevant tool used | 0.05-0.07 | Higher for first use of relevant tool |
| Redundant tool | 0.01 | Minimal reward for re-querying |
| Red herring tool | 0.02 | Low reward for falling for misdirection |
| Irrelevant tool | 0.03 | Some reward for investigation effort |
| Final verdict | 0.01-0.09 | Multi-dimensional graded score |

### Episode Constraints
- Per-step reward: strictly in (0.01, 0.09)
- Episode total: always < 1.0
- All rewards are deterministic and reproducible

---

## Quick Start

### Local Development

```bash
pip install -r requirements.txt

# Run API server
python api.py

# Run inference (requires HF_TOKEN)
export HF_TOKEN=your_token
python inference.py

# Run validation tests
python test_validation.py
```

### Docker

```bash
docker build -t cybercrime-openenv .
docker run -p 7860:7860 -e HF_TOKEN=your_token cybercrime-openenv
```

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Service info |
| GET | `/health` | Health check |
| GET | `/info` | Detailed environment info |
| POST | `/reset` | Reset environment (accepts `{task_id: "..."}`) |
| POST | `/step` | Execute action |
| GET | `/state` | Current state |
| GET | `/tasks` | List all tasks |
| GET | `/tasks/{name}` | Task details |
| GET | `/grading-rubric` | Scoring methodology |

---

## Project Structure

```
.
|-- Dockerfile              # Container configuration
|-- api.py                  # FastAPI REST server
|-- env.py                  # Gymnasium environment
|-- inference.py            # OpenEnv inference script
|-- models.py               # Pydantic data models
|-- openenv.yaml            # OpenEnv configuration
|-- requirements.txt        # Python dependencies
|-- score_validator.py      # Score bounds enforcement
|-- test_validation.py      # Comprehensive test suite
|-- graders/
|   |-- __init__.py
|   `-- fraud_grader.py     # Multi-dimensional grading engine
|-- tasks/
|   |-- __init__.py
|   |-- easy_task.py        # Phishing link investigation
|   |-- easy_task_2.py      # Vishing call investigation
|   |-- medium_task.py      # OTP fraud with device compromise
|   |-- medium_task_2.py    # SIM swap attack
|   |-- hard_task.py        # Investment scam with contradictions
|   `-- hard_task_2.py      # Crypto fraud with network analysis
`-- baseline/
    `-- run_baseline.py     # Reproducible baseline scores
```

---

## Novel Mechanics

### Evidence Chain System
Tools don't just return data; they **unlock new leads**. Using `trace_transaction` might reveal mule account patterns that suggest using `analyze_fraud_network` next. This creates a **dynamic investigation tree** where tool order matters.

### Contradiction Detection
Hard tasks feature **contradictory evidence**: a domain might look legitimate (valid SSL, 130+ days old) while network analysis reveals it's part of a fraud cluster. Agents must resolve contradictions rather than taking evidence at face value.

### Red Herring Tools
Medium and hard tasks include tools that return valid-looking but misleading data (e.g., `ip_geolocation` returning a CDN address, or `device_fingerprint` showing a clean device when the attack is server-side). Agents are rewarded for **avoiding** these distractions.

### Fraud Type Similarity Graph
The grader uses a **similarity graph** between fraud types for partial credit. Confusing `phishing` with `vishing` (both social engineering) scores higher than confusing it with `investment_scam` (different category entirely).

---

## License

AstraNova Team
## Acknowledgments

- Meta PyTorch OpenEnv Hackathon 2026
- Scaler School of Technology
- OpenAI Gymnasium framework
