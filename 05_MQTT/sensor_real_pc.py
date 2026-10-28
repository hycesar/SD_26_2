import time
import json
import psutil
import paho.mqtt.client as mqtt

BROKER_IP = "127.0.0.1"  # IP do nó do Broker
PORT = 1883
TOPIC = "industria/caldeira/sensor/real_pc"

def get_cpu_temp():
    # Obtém temperatura real no Linux/macOS ou simula carga real proporcional se Windows não expor a ACPI
    temps = psutil.sensors_temperatures() if hasattr(psutil, "sensors_temperatures") else {}
    if "coretemp" in temps:
        return temps["coretemp"][0].current
    # Fallback para métrica do sistema ajustada (ex: % de uso de CPU mapeado em faixa de temperatura)
    return 40.0 + (psutil.cpu_percent(interval=1) * 0.6)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "Sensor_Real_PC")
client.connect(BROKER_IP, PORT)

while True:
    temp = get_cpu_temp()
    payload = json.dumps({"sensor_id": "PC_REAL_01", "temperatura": temp, "timestamp": time.time()})
    client.publish(TOPIC, payload)
    print(f"[Sensor Real] Temperatura enviada: {temp:.2f}°C")
    time.sleep(10)  # Para testes rápidos no vídeo, utilize time.sleep(10)