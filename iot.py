import paho.mqtt.client as mqtt
import time
import random   # for dummy sensor data

# MQTT Broker details
broker = "localhost"
topic = "iot/temperature"

client = mqtt.Client()
client.connect(broker)

while True:
    temperature = random.uniform(20.0, 35.0)
    
    client.publish(topic, str(temperature))
    print(f"Published: {temperature:.2f} °C")
    
    time.sleep(2)
