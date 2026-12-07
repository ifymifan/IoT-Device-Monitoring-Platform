import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
TOPIC = "iot/sensors"

def on_message(client, userdata, message):
    print(message.payload.decode())

client = mqtt.Client()

client.on_message = on_message

client.connect(BROKER)

client.subscribe(TOPIC)

client.loop_forever()