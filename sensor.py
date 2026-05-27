import random

def read_temperature():
    """センサーの代わりに、20〜30度くらいの温度値を返す"""
    base = 25.0
    noise = random.uniform(-5.0, 5.0)
    return round(base + noise, 1)

if __name__ == "__main__":
    for i in range(5):
        temp = read_temperature()
        print(f"計測 {i + 1} 回目: {temp} 度")