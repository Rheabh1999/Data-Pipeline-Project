from kafka import KafkaConsumer
import json
from clickhouse_driver import Client

# Kafka consumer
consumer = KafkaConsumer(
    'test-topic',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True
)

# ClickHouse client (NATIVE DRIVER)
client = Client(host='localhost', user='appuser', password='StrongPass123!',database='logs_db')

for message in consumer:
    data = message.value

    event_id = data.get('event_id')
    level = data.get('level', 'INFO')   # default if missing
    msg = data.get('message')

    print(f"Received: {data}")

    client.execute(
        'INSERT INTO logs_db.logs (event_id, level, message) VALUES',
        [(event_id, level, msg)]
    )