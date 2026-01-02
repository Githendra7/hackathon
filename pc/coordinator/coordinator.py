import json, time, csv
from collections import deque
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
TEMP_THRESHOLD = 40
OVERHEAT_DURATION = 5

robots = {
    "robot1": {"temps": deque(maxlen=OVERHEAT_DURATION), "state": "NORMAL", "tasks": ["circle"]},
    "robot2": {"temps": deque(maxlen=OVERHEAT_DURATION), "state": "NORMAL", "tasks": ["square"]}
}

def on_connect(client, userdata, flags, rc):
    client.subscribe("robots/+/telemetry")
    client.subscribe("robots/+/inspection")

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    if "temperature" in data:
        process_temp(data)
    if "task" in data:
        log_inspection(data)

def process_temp(data):
    r = robots[data["robot_id"]]
    r["temps"].append(data["temperature"])

    if len(r["temps"]) == OVERHEAT_DURATION and all(t > TEMP_THRESHOLD for t in r["temps"]):
        if r["state"] != "PREDICTED_FAILURE":
            r["state"] = "PREDICTED_FAILURE"
            print(f"{data['robot_id']} predicted to fail")

def log_inspection(data):
    with open("../data/inspection_log.csv", "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data.keys())
        if f.tell() == 0:
            writer.writeheader()
        writer.writerow(data)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, 1883, 60)
client.loop_forever()
