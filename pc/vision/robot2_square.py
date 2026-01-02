import cv2, json, time
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("test.mosquitto.org", 1883, 60)

cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    contours,_ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    h = frame.shape[0]

    correct = False
    for c in contours:
        if cv2.contourArea(c) > 1500:
            approx = cv2.approxPolyDP(c, 0.02*cv2.arcLength(c,True), True)
            if len(approx) == 4:
                x,y,w,hb = cv2.boundingRect(approx)
                if y < h//2:
                    correct = True

    msg = {
        "robot_id":"robot2",
        "task":"square",
        "result":"PASS" if correct else "FAIL",
        "position_correct":correct,
        "timestamp":int(time.time())
    }

    client.publish("robots/robot2/inspection", json.dumps(msg))
    time.sleep(1)
