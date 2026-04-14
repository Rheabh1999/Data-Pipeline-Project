from clickhouse_driver import Client
import subprocess
import sys


client = Client(host='localhost', user='appuser', password='StrongPass123!',database='logs_db')

# 🔥 Threshold (you can tune this later)
THRESHOLD = 5

# Check error spike
result = client.execute("""
SELECT count(*) 
FROM logs_db.logs
WHERE level = 'ERROR'
AND timestamp > now() - INTERVAL 1 MINUTE
""")

error_count = result[0][0]

print(f"\n🚨 Error count (last 1 min): {error_count}")

# Trigger AI if spike detected
if error_count > THRESHOLD:
    print("⚠️ Spike detected! Running AI analyzer...\n")
    subprocess.run([sys.executable, "ai_analyzer.py"])
else:
    print("✅ System normal. No AI trigger.")