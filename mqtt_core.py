import logging
import paho.mqtt.client as mqtt
from config import MQTT_BROKER, MQTT_PORT, MQTT_USER, MQTT_PASSWORD, MQTT_TOPIC
from handler import handle_sensor_data

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("iot_mqtt.log", encoding="utf-8"),
        logging.StreamHandler()  # Still show logs in the terminal
    ]
)


# Callback when connected to MQTT broker
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        logging.info("✅ Connected to broker")
        client.subscribe(MQTT_TOPIC)
    else:
        logging.error("❌ Failed to connect. Code: %s", rc)

# Callback when message is received
def on_message(client, userdata, msg):
    logging.debug("📩 Message received on topic %s", msg.topic)
    handle_sensor_data(msg)

# Start the MQTT client
def start_mqtt():
    client = mqtt.Client()
    client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
    client.tls_set()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_forever()
