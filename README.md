---
title: CyberCrime Investigator AI
emoji: 🛡️
colorFrom: indigo
colorTo: blue
sdk: docker
app_port: 7860
pinned: false
---

# 🛡️ CyberCrime Investigator AI
**Meta PyTorch OpenEnv Hackathon 2026 Official Submission**

> CyberCrime Investigator AI is a full-fledged Reinforcement Learning (RL) application designed as an autonomous digital forensic analyst. Powered by a Meta OpenEnv / Gymnasium standardized environment, it dynamically investigates digital fraud, limits token costs, and autonomously discovers ground truth.

---

## 🖥️ Run Locally

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set environment variables
Copy the example file and fill in your credentials:
```bash
cp .env.example .env
```

Edit `.env`:
```
HF_TOKEN=hf_your_token_here
API_BASE_URL=https://api-inference.huggingface.co/v1
MODEL_NAME=meta-llama/Llama-3.1-8B-Instruct
```

> **Note:** `HF_TOKEN` is required. `API_BASE_URL` and `MODEL_NAME` have defaults and are optional.

### 3. Launch the app
```bash
streamlit run app.py
```

The app opens at **http://localhost:8501** in your browser.

### 4. Run inference script directly
```bash
python inference.py
```

---

## 🚀 Deploy on Hugging Face Spaces

1. Fork / push this repo to a new HuggingFace Space
2. Go to **Settings → Secrets** and add:
   - `HF_TOKEN`: Your HuggingFace API token
   - `API_BASE_URL`: API endpoint (e.g. `https://api-inference.huggingface.co/v1`)
   - `MODEL_NAME`: Model to use (e.g. `meta-llama/Llama-3.1-8B-Instruct`)

---

## 🏆 Why this project stands out

We built more than just a chatbot wrapper — we engineered a fully compliant computational RL environment designed around rigorous agentic reasoning.

### 1. Native Gymnasium Compliance
The core intelligence sits atop a `gymnasium.Env` subclass (`env.py`) with formal observation/action spaces.

### 2. Dynamic Live Instantiation
- Users input real scam complaints
- LLM extracts entities (IP, UPI, phone, amounts)
- Generates a fresh RL environment dynamically

### 3. Strictly Bounded Rewards
- Every step reward is strictly in (0, 1)
- Episode totals are always < 1.0 — OpenEnv compliant

### 4. Dual-Inference Failsafe
- Primary: any OpenAI-compatible endpoint (HuggingFace / OpenAI)
- Fallback: HuggingFace Inference API (`gemma-2-2b-it`)

---

## 🧠 System Architecture

```mermaid
graph TD
    A[Complaint] --> B[LLM Parser]
    B --> C[Gym Env Reset]
    C --> D[Observation]
    D --> E[Agent Decision]
    E --> F[Tool Use]
    F --> G[Env Step]
    G --> D
    E --> H[Final Verdict]
    H --> I[Grader Score]
```

---

## 📂 Project Structure

```
├── app.py              # Streamlit UI
├── inference.py        # OpenEnv-compliant inference script
├── env.py              # Gymnasium RL environment
├── models.py           # Pydantic schemas
├── graders/
│   └── fraud_grader.py # Task scoring (strictly bounded 0–1)
├── tasks/
│   ├── easy_task.py
│   ├── medium_task.py
│   └── hard_task.py
├── baseline/           # HuggingFace fallback inference
├── requirements.txt
└── .env.example        # Environment variable template
```
