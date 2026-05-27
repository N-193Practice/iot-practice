import json
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "iot/temperature"

data_store = []

def on_connect(client, userdata, flags, rc):
    """ブローカーに接続できたときに呼ばれる"""
    print(f"ブローカーに接続しました (結果コード: {rc})")
    client.subscribe(TOPIC)
    print(f"トピックを購読開始: {TOPIC}")

def on_message(client, userdata, msg):
    """購読中のトピックにメッセージが届くたびに呼ばれる"""
    payload = json.loads(msg.payload.decode())
    data_store.append(payload)
    print(f"受信: {payload}  (累計 {len(data_store)} 件)")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

if __name__ == "__main__":
    client.connect(BROKER, PORT)
    print("メッセージを待機中... (止めるには Ctrl+C)")
    client.loop_forever()
