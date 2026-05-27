from flask import Flask, request, jsonify

app = Flask(__name__)

# 受け取った温度データをここに溜めていく(プログラムを止めると消える)
data_store = []

@app.route("/data", methods=["POST"])
def receive_data():
    """センサーからのデータを受け取って溜める窓口"""
    received = request.get_json()
    data_store.append(received)
    print(f"受信: {received}")
    return jsonify({"status": "ok", "count": len(data_store)})

@app.route("/")
def show_data():
    """溜まったデータを一覧表示する窓口"""
    return jsonify(data_store)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
