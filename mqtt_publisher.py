import time
import json
import paho.mqtt.client as mqtt
from sensor import read_temperature

BROKER = "localhost"
PORT = 1883
TOPIC = "iot/temperature"

client = mqtt.Client()
client.connect(BROKER, PORT)

if __name__ == "__main__":
    for i in range(10):
        temperature = read_temperature()
        payload = json.dumps({"temperature": temperature, "unit": "C"})
        client.publish(TOPIC, payload)
        print(f"publish: {payload}")
        time.sleep(2)
    client.disconnect()
    print("publish を10回終えました")
