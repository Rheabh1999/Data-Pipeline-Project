# 🚀 AI-Powered Real-Time Log Monitoring System

> A production-style system that ingests logs in real-time, detects anomalies, and generates **AI-driven incident reports automatically**.

---

## 🧠 Project Overview

Modern systems generate millions of logs, making manual debugging slow and inefficient.

This project builds an **automated AI-powered "Investigator"** that:

- 📥 Ingests logs in real-time using Kafka
- ⚡ Stores and queries logs efficiently using ClickHouse
- 📊 Visualizes system behavior via Streamlit dashboard
- 🤖 Uses LLM (Groq LLaMA 70B) to generate **semantic incident reports**
- 🚨 Automatically triggers AI when error spikes occur

---

## 🧱 Architecture
Producer → Kafka → Consumer → ClickHouse → AI Analyzer → Dashboard


### Flow:
1. Producer generates logs
2. Kafka streams logs
3. Consumer inserts into ClickHouse
4. Trigger system detects anomalies
5. AI analyzes logs
6. Dashboard visualizes everything

---

## ⚙️ Tech Stack

| Component        | Technology |
|----------------|-----------|
| Messaging       | Kafka / Redpanda |
| Database        | ClickHouse |
| Backend         | Python |
| AI Model        | Groq (LLaMA 70B) |
| Dashboard       | Streamlit |
| Containerization| Docker |

---

## 🐳 Docker Setup

### 🔹 1. Install Docker
👉 https://www.docker.com/products/docker-desktop/

---

### 🔹 2. Start Services

Run ClickHouse:

```bash
docker run -d --name clickhouse-server \
  -p 9000:9000 -p 8123:8123 \
  clickhouse/clickhouse-server

Run Kafka (Redpanda recommended):

docker run -d --name redpanda \
  -p 9092:9092 \
  vectorized/redpanda
  
🐍 Python Environment Setup
🔹 1. Create Virtual Environment
python -m venv venv
🔹 2. Activate Environment
Windows:
venv\Scripts\activate
Linux/Mac:
source venv/bin/activate
🔹 3. Install Dependencies
pip install -r requirements.txt
📂 Project Structure
data-pipeline/
│
├── producer.py        # Generates fake logs
├── consumer.py        # Reads logs from Kafka → stores in ClickHouse
├── ai_analyzer.py     # Sends logs to AI (Groq)
├── trigger_ai.py      # Detects spikes → triggers AI
├── dashboard.py       # Streamlit dashboard
🗄️ Database Setup (ClickHouse)
Create Table:
CREATE DATABASE logs_db;

CREATE TABLE logs_db.logs (
    event_id UInt32,
    level String,
    message String,
    timestamp DateTime DEFAULT now()
) ENGINE = MergeTree()
ORDER BY event_id;

📊 Materialized View (Optimization)
CREATE MATERIALIZED VIEW logs_db.error_count_mv
ENGINE = SummingMergeTree()
ORDER BY level
AS
SELECT
    level,
    count() as count
FROM logs_db.logs
GROUP BY level;

🔐 Permissions Fix
GRANT SELECT ON logs_db.* TO myuser;

▶️ How to Run the Project

1️⃣ Start Consumer
python consumer.py

2️⃣ Start Producer
python producer.py

👉 This generates logs in real-time

3️⃣ Run AI Trigger System
python trigger_ai.py

👉 Automatically:

Detects error spike
Runs AI analyzer

4️⃣ Run Dashboard
streamlit run dashboard.py

👉 Open in browser:

http://localhost:8501

🤖 AI Analyzer (Groq Integration)
🔹 IMPORTANT (API Key Setup)

⚠️ Never hardcode your API key.

Create a `.env` file in the project root with:
```
GROQ_API_KEY=your_api_key_here
```

The code automatically loads the API key from the `.env` file using `python-dotenv`.

🔒 Security Note: The `.env` file is already in `.gitignore` to prevent accidental commits.

🧠 How AI Analyzer Works
Fetches recent logs from ClickHouse
Sends logs to LLaMA 70B (Groq)
AI performs:
Root cause detection
Correlation analysis
Impact analysis
Outputs structured Incident Report

⚡ Spike Detection Logic
SELECT count(*)
FROM logs_db.logs
WHERE level = 'ERROR'
AND timestamp > now() - INTERVAL 1 MINUTE;

👉 If count > threshold → trigger AI

📊 Dashboard Features
📄 Raw Logs Viewer
📊 Log Level Distribution (Materialized View)
🚨 Top Error Messages
⚡ Real-time updates
💡 Example AI Output
Root Cause:
Disk space exhaustion

Impact:
Database service failure → user login issues

Severity:
CRITICAL

Recommended Fix:
Increase disk capacity and implement monitoring


🎯 Key Features
Real-time log ingestion
High-performance querying (ClickHouse)
AI-powered incident analysis
Automatic anomaly detection
Production-style architecture


🧠 Resume Bullet (Use This)

Built a real-time log monitoring system using Kafka, ClickHouse, and LLMs (Groq LLaMA 70B) to automatically detect anomalies and generate AI-driven incident reports.

🚀 Future Improvements
Alert system (Slack/Email)
Kubernetes deployment
Multi-service log analysis
Advanced anomaly detection (ML)


This project demonstrates:

Distributed systems knowledge
Data engineering pipeline design
AI integration in real-world workflows

A strong portfolio project for backend/data/AI roles.






