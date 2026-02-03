import random
import time

device_status = "OFF"

def toggle_device():
    global device_status
    device_status = "ON" if device_status == "OFF" else "OFF"

while True:
    toggle_device()
    power = random.randint(10, 150) if device_status == "ON" else 0

    print(f"Device Status: {device_status}")
    print(f"Power Consumption: {power}W")
    print("-" * 30)

    time.sleep(5)
