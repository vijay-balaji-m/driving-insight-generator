# 🚗 Driving Insight AI

An AI-powered system that converts raw vehicle telemetry data into **human-readable driving insights** using a combination of rule-based reasoning and local LLMs.

---

## 🚀 Why This Project?

Most AI systems rely purely on LLMs.

This project demonstrates a **hybrid AI architecture**:

* Deterministic rule-based decision making
* LLM-based explanation generation
* Fully local execution (no external APIs)

---

## 🧠 Key Features

* 📊 Processes vehicle telemetry (CSV / JSON)
* ⚙️ Rule-based risk analysis engine
* 🤖 LLM-generated insights using Ollama
* ⚡ FastAPI backend for real-time usage
* 📦 Batch processing support
* 🔍 Scenario classification (Normal / Aggressive / Collision Risk)

---

## 🏗️ Architecture

Input Data
→ Rule Engine (risk + factors)
→ LLM (insight generation)
→ Structured Output

---

## 🛠️ Tech Stack

* Python
* FastAPI
* Ollama (local LLM)
* Pandas

---

## 📁 Project Structure

```
app/
  ├── main.py          # FastAPI API
  ├── pipeline.py      # End-to-end pipeline
  ├── rule_engine.py   # Risk logic
  ├── llm_engine.py    # LLM integration

generate_data.py       # Synthetic dataset generator
run_pipeline.py        # Testing script
```

---

## ⚙️ Setup

### 1. Clone the repo

```
git clone https://github.com/your-username/driving-insight-ai.git
cd driving-insight-ai
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 3. Run Ollama

```
ollama run phi3
```

---

### 4. Run API

```
uvicorn app.main:app --reload
```

Open:
👉 http://127.0.0.1:8000/docs

---

## 🧪 Example Input

```json
{
  "speed": 52,
  "ttc": 0.9,
  "brake_force": 0.2,
  "steering_angle": 5,
  "lane_position": "center",
  "weather": "fog",
  "fcw": 0,
  "fca": 0
}
```

---

## 📤 Example Output

```json
{
  "risk_level": "High",
  "scenario": "Collision Risk",
  "factors": ["Critical TTC", "High speed"],
  "insight": "Vehicle is traveling at high speed with critically low TTC...",
  "recommendation": "Immediate braking required",
  "confidence": "High"
}
```

---

## ⚠️ Challenges & Learnings

* Ensuring consistent JSON output from LLM
* Balancing rule-based logic vs LLM flexibility
* Handling performance for batch processing

---

## 🚀 Future Improvements

* Real-time streaming data processing
* Time-series trend analysis
* Visualization dashboard
* Hybrid ML + LLM models

---

## 💬 Author

Built as part of an AI engineering transition journey.
