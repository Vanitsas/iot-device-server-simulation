import random
import time
import requests

device_status = "OFF"
SERVER_URL = "http://127.0.0.1:5000/data"

def toggle_device():
    global device_status
    device_status = "ON" if device_status == "OFF" else "OFF"

while True:
    toggle_device()
    power = random.randint(10, 150) if device_status == "ON" else 0

    payload = {
        "device_id": "smart_plug_01",
        "status": device_status,
        "power": power
    }

    response = requests.post(SERVER_URL, json=payload)

    print("Sent:", payload)
    print("Server response:", response.json())
    print("-" * 30)

    time.sleep(5)
