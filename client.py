import time
import requests
from sensor import read_temperature

SERVER_URL = "http://localhost:5000/data"

def send_once():
    """温度を1回計測してサーバーへ送る"""
    temperature = read_temperature()
    payload = {"temperature": temperature, "unit": "C"}
    response = requests.post(SERVER_URL, json=payload)
    print(f"送信: {payload}  ->  サーバー応答: {response.json()}")

if __name__ == "__main__":
    for i in range(10):
        send_once()
        time.sleep(2)
    print("送信を10回終えました")
