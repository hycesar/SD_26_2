import time, json
import paho.mqtt.client as mqtt

BROKER_IP = "127.0.0.1"
PORT = 1883
TOPIC_SUB = "industria/caldeira/sensor/#"
TOPIC_ALARM_VAR = "industria/caldeira/alertas/variacao"
TOPIC_ALARM_TEMP = "industria/caldeira/alertas/temperatura_alta"

leituras = []
ultimas_medias = []

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    now = time.time()
    leituras.append((now, data["temperatura"]))
    
    # Mantém apenas leituras dos últimos 120 segundos
    leituras[:] = [item for item in leituras if now - item[0] <= 120]
    
    if leituras:
        media_atual = sum(val[1] for val in leituras) / len(leituras)
        print(f"[CAT] Média dos últimos 120s: {media_atual:.2f}°C (Amostras: {len(leituras)})")
        
        # 1. Checagem de aumento de temperatura repentino (diferença de 5°C entre as últimas duas médias)
        if len(ultimas_medias) > 0:
            diff = media_atual - ultimas_medias[-1]
            if abs(diff) >= 5.0:
                client.publish(TOPIC_ALARM_VAR, json.dumps({"alerta": "Aumento repentino", "variacao": diff, "media": media_atual}))
        
        # 2. Checagem de temperatura alta (> 200°C)
        if media_atual > 88.0:
            client.publish(TOPIC_ALARM_TEMP, json.dumps({"alerta": "Temperatura Alta", "media": media_atual}))
            
        ultimas_medias.append(media_atual)
        if len(ultimas_medias) > 10:
            ultimas_medias.pop(0)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "Servico_CAT")
client.on_message = on_message
client.connect(BROKER_IP, PORT)
client.subscribe(TOPIC_SUB)
client.loop_forever()