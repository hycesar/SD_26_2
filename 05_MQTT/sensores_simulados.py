import time, json, random
import paho.mqtt.client as mqtt

BROKER_IP = "127.0.0.1"
PORT = 1883
TOPIC_BASE = "industria/caldeira/sensor/simulado_"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "Gerador_Sensores_Simulados")
client.connect(BROKER_IP, PORT)

while True:
    for i in range(1, 3):
        # Gera temperaturas em torno do limiar industrial
        temp = random.uniform(180.0, 210.0)
        payload = json.dumps({"sensor_id": f"SIM_{i}", "temperatura": temp, "timestamp": time.time()})
        client.publish(f"{TOPIC_BASE}{i}", payload)
        print(f"[Sensor Simulado {i}] Enviado: {temp:.2f}°C")
    time.sleep(60)