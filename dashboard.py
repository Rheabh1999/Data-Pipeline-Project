import streamlit as st
from clickhouse_driver import Client
import pandas as pd

# =========================
# 📦 CLICKHOUSE CONNECTION
# =========================
client = Client(host='localhost', user='appuser', password='StrongPass123!',database='logs_db')

# =========================
# 🎯 TITLE
# =========================
st.title("📊 Log Monitoring Dashboard")

# =========================
# 📄 RAW LOGS
# =========================
st.subheader("📄 Raw Logs")

raw_query = "SELECT event_id, level, message FROM logs_db.logs ORDER BY event_id DESC LIMIT 100"
raw_result = client.execute(raw_query)

raw_data = pd.DataFrame(raw_result, columns=['event_id', 'level', 'message'])

st.dataframe(raw_data)

# =========================
# 📊 LOG LEVEL DISTRIBUTION (MATERIALIZED VIEW)
# =========================
st.subheader("📊 Log Level Distribution (Materialized View)")

agg_query = """
SELECT level, SUM(count) as total
FROM logs_db.error_count_mv
GROUP BY level
"""

agg_result = client.execute(agg_query)
agg_data = pd.DataFrame(agg_result, columns=['level', 'total'])

# Handle empty case
if not agg_data.empty:
    st.bar_chart(agg_data.set_index('level'))
else:
    st.warning("No aggregated data available yet. Run producer to generate logs.")

# =========================
# 🚨 TOP ERROR MESSAGES
# =========================
st.subheader("🚨 Top Error Messages")

error_query = """
SELECT message, count(*) as count
FROM logs_db.logs
WHERE level = 'ERROR'
GROUP BY message
ORDER BY count DESC
LIMIT 10
"""

error_result = client.execute(error_query)
error_data = pd.DataFrame(error_result, columns=['message', 'count'])

# Handle empty case
if not error_data.empty:
    st.bar_chart(error_data.set_index('message'))
else:
    st.warning("No error data available.")

# =========================
# 📌 FOOTER
# =========================
st.markdown("---")
st.markdown("✅ Real-time log monitoring | 🚀 Powered by ClickHouse + Kafka + Groq AI")