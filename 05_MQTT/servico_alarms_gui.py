import json
import threading
import tkinter as tk
from tkinter import ttk
import paho.mqtt.client as mqtt

def iniciar_mqtt(log_box):
    def on_message(client, userdata, msg):
        try:
            payload = json.loads(msg.payload.decode())
            texto = f"[{msg.topic}] {payload.get('alerta', 'Alerta')}: Média={payload.get('media', 0):.2f}°C\n"
            log_box.insert(tk.END, texto)
            log_box.see(tk.END)
        except Exception as e:
            print(f"[Erro de Processamento]: {e}")

    # Suporte para paho-mqtt v1.x e v2.x
    try:
        client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "Servico_Alarms_GUI")
    except AttributeError:
        client = mqtt.Client("Servico_Alarms_GUI")

    client.on_message = on_message

    try:
        client.connect("127.0.0.1", 1883)
        client.subscribe("industria/caldeira/alertas/#")
        print("[Alarms GUI] Conectado ao Broker MQTT e aguardando alertas...")
        client.loop_forever()
    except Exception as e:
        print(f"[Erro de Conexão MQTT]: Não foi possível conectar ao Broker em 127.0.0.1:1883. Detalhes: {e}")

# Criar e configurar a janela principal
root = tk.Tk()
root.title("Painel de Alarmes Industriais - Monitoramento MQTT")
root.geometry("600x300")

label = ttk.Label(root, text="Alarmes em Tempo Real", font=("Helvetica", 14, "bold"))
label.pack(pady=10)

text_area = tk.Text(root, height=10, width=70)
text_area.pack(padx=10, pady=10)

# Dispara o MQTT em uma thread paralela
threading.Thread(target=iniciar_mqtt, args=(text_area,), daemon=True).start()

# Loop principal da interface gráfica
root.mainloop()