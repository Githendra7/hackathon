import cv2, json, time
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("test.mosquitto.org", 1883, 60)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (9,9), 1.5)

    circles = cv2.HoughCircles(blur, cv2.HOUGH_GRADIENT, 1.2, 100)
    h = frame.shape[0]

    correct = False
    if circles is not None:
        for x,y,r in circles[0]:
            if y > h//2:
                correct = True

    msg = {
        "robot_id":"robot1",
        "task":"circle",
        "result":"PASS" if correct else "FAIL",
        "position_correct":correct,
        "timestamp":int(time.time())
    }

    client.publish("robots/robot1/inspection", json.dumps(msg))
    time.sleep(1)
