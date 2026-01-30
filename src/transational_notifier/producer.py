from aiokafka import AIOKafkaProducer
import json
import os

class NotificationProducer:
    def __init__(self):
        # Configuração via variável de ambiente para ser Cloud-Native
        self.bootstrap_servers = os.getenv("KAFKA_BROKERS", "localhost:9092")
        self.producer = None

    async def start(self):
        self.producer = AIOKafkaProducer(bootstrap_servers=self.bootstrap_servers)
        await self.producer.start()

    async def stop(self):
        if self.producer: await self.producer.stop()

    async def send_to_kafka(self, topic: str, message: dict):
        # Serialização em bytes (padrão Kafka)
        payload = json.dumps(message).encode("utf-8")
        await self.producer.send_and_wait(topic, payload)