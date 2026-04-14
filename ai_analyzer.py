from clickhouse_driver import Client
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# =========================
# 🔑 GROQ CLIENT SETUP
# =========================
client = Groq(
    api_key=os.environ.get('GROQ_API_KEY')
)

# =========================
# 📦 CLICKHOUSE CONNECTION
# =========================
client_db = Client(
    host='localhost',
    user='myuser'
)

# =========================
# 📥 FETCH LOGS
# =========================
rows = client_db.execute(
    "SELECT level, message FROM logs_db.logs ORDER BY event_id DESC LIMIT 50"
)

log_text = "\n".join([f"{lvl}: {msg}" for lvl, msg in rows])

# =========================
# 🧠 PROMPT
# =========================
prompt = f"""
You are a senior Site Reliability Engineer.

Analyze the following logs and produce a SEMANTIC INCIDENT REPORT.

Your output MUST include:

1. Root Cause (single main issue)
2. Impact (affected component + user impact only if clearly supported)
3. Evidence (log-based reasoning)
4. Recommended Fix (immediate, short-term, long-term)
5. Severity (Low / Medium / High / Critical)

Rules:
- Correlate events into ONE incident
- Do NOT list multiple unrelated problems
- Do NOT assume facts not present in logs
- Do NOT interpret contradictory logs incorrectly
- Use precise component names where possible
- Use CRITICAL if core services are failing

Logs:
{log_text}
"""

# =========================
# 🚀 GROQ AI GENERATION
# =========================
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",   # 🔥 Groq LLaMA 70B
    messages=[
        {"role": "system", "content": "You are an expert SRE engineer analyzing system logs."},
        {"role": "user", "content": prompt}
    ],
    temperature=0.3,
    max_tokens=500
)

# =========================
# 📊 OUTPUT
# =========================
print("\n🤖 AI INCIDENT REPORT\n")
print(response.choices[0].message.content)