#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>

const char* ssid = "YOUR_WIFI";
const char* password = "YOUR_PASSWORD";
const char* mqtt_server = "test.mosquitto.org";

WiFiClient espClient;
PubSubClient client(espClient);

#define TEMP_SENSOR_PIN 34
String robot_id = "robot2";   // robot2 for second ESP32

void setup_wifi() {
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }
}

float readTemperature() {
  int raw = analogRead(TEMP_SENSOR_PIN);
  float voltage = raw * (3.3 / 4095.0);
  return voltage * 100.0;  // LM35
}

void reconnect() {
  while (!client.connected()) {
    client.connect(robot_id.c_str());
  }
}

void setup() {
  Serial.begin(115200);
  setup_wifi();
  client.setServer(mqtt_server, 1883);
}

void loop() {
  if (!client.connected()) reconnect();
  client.loop();

  float temp = readTemperature();

  StaticJsonDocument<256> doc;
  doc["robot_id"] = robot_id;
  doc["temperature"] = temp;
  doc["state"] = "NORMAL";
  doc["timestamp"] = millis();

  char buffer[256];
  serializeJson(doc, buffer);

  String topic = "robots/" + robot_id + "/telemetry";
  client.publish(topic.c_str(), buffer);

  delay(1000);
}
