from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

log_types = ["INFO", "WARNING", "ERROR"]

messages = [
    "User login successful",
    "Database connection failed",
    "High CPU usage detected",
    "Disk space running low",
    "Service restarted"
]

for i in range(50):
    log = {
        "event_id": i,
        "level": random.choice(log_types),
        "message": random.choice(messages)
    }

    producer.send('test-topic', value=log)
    print(f"Sent: {log}")
    time.sleep(1)

producer.flush()