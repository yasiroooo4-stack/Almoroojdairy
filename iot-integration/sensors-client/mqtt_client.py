import os
import json
import paho.mqtt.client as mqtt


class AlmoroojMQTTClient:
    def __init__(self):
        self.host = os.getenv("MQTT_BROKER_HOST", "localhost")
        self.port = int(os.getenv("MQTT_BROKER_PORT", "1883"))
        self.client = mqtt.Client()

    def connect(self):
        self.client.connect(self.host, self.port, 60)

    def publish_weight_data(self, farmer_code: str, weight: float):
        payload = {"farmer_code": farmer_code, "weight": weight}
        self.client.publish("almorooj/weight", json.dumps(payload))

    def publish_quality_data(self, farmer_code: str, fat: float, quality: float, temperature: float):
        payload = {
            "farmer_code": farmer_code,
            "fat_percentage": fat,
            "quality_score": quality,
            "temperature": temperature,
        }
        self.client.publish("almorooj/quality", json.dumps(payload))
