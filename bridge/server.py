"""
Bridge MQTT -> WebSocket en Flask
Connecte au broker MQTT et expose les messages via WebSocket
"""

import asyncio
import json
import time
from threading import Thread

import paho.mqtt.client as mqtt
from flask import Flask
from flask_sock import Sock

app = Flask(__name__)
sock = Sock(app)

# Configuration MQTT
MQTT_BROKER = "captain.dev0.pandor.cloud"
MQTT_PORT = 1884
MQTT_TOPICS = ["classroom/+/telemetry", "flipper/+/+"]

# Liste des clients WebSocket connectés
ws_clients = []

# Client MQTT
mqtt_client = None

# Dictionnaire pour stocker le dernier envoi par deviceId (throttling)
last_sent = {}
THROTTLE_INTERVAL = 10  # Envoyer maximum toutes les 10 secondes


def on_connect(client, userdata, flags, rc):
    """Callback appelé lors de la connexion au broker MQTT"""
    if rc == 0:
        print("✅ Connecté au broker MQTT")
        # S'abonner aux topics
        for topic in MQTT_TOPICS:
            client.subscribe(topic)
            print(f"📡 Abonné à: {topic}")
    else:
        print(f"❌ Erreur de connexion MQTT: {rc}")


def on_message(client, userdata, msg):
    """Callback appelé lors de la réception d'un message MQTT"""
    try:
        # Décoder le payload
        payload = msg.payload.decode("utf-8")

        # Appliquer le throttling à TOUS les messages
        throttle_key = msg.topic
        current_time = time.time()

        # Vérifier si assez de temps s'est écoulé depuis le dernier envoi
        if throttle_key in last_sent:
            time_elapsed = current_time - last_sent[throttle_key]
            if time_elapsed < THROTTLE_INTERVAL:
                # Trop tôt, ignorer ce message
                return

        # Mettre à jour le timestamp du dernier envoi
        last_sent[throttle_key] = current_time

        # Créer le message à envoyer aux clients WebSocket
        data = {
            "topic": msg.topic,
            "payload": json.loads(payload) if payload else {},
            "timestamp": time.time(),
        }

        # Afficher le payload complet pour les messages telemetry
        if "telemetry" in msg.topic:
            print(f"📨 {msg.topic}")
            print(f"   Payload: {data['payload']}")
            print("-" * 50)

        # Envoyer à tous les clients WebSocket connectés
        broadcast_to_ws(data)

    except Exception as e:
        print(f"❌ Erreur traitement message: {e}")
        print(f"   Topic: {msg.topic}")
        print(f"   Payload brut: {msg.payload}")


def broadcast_to_ws(data):
    """Envoie un message à tous les clients WebSocket"""
    message = json.dumps(data)
    disconnected = []

    for client in ws_clients:
        try:
            client.send(message)
        except Exception as e:
            print(f"❌ Erreur envoi WebSocket: {e}")
            disconnected.append(client)

    # Retirer les clients déconnectés
    for client in disconnected:
        if client in ws_clients:
            ws_clients.remove(client)


def start_mqtt():
    """Démarre le client MQTT dans un thread séparé"""
    global mqtt_client
    mqtt_client = mqtt.Client()
    mqtt_client.on_connect = on_connect
    mqtt_client.on_message = on_message

    try:
        print(f"🔄 Connexion à {MQTT_BROKER}:{MQTT_PORT}...")
        mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
        mqtt_client.loop_forever()
    except Exception as e:
        print(f"❌ Erreur MQTT: {e}")


@sock.route("/ws")
def websocket(ws):
    """Endpoint WebSocket pour les clients"""
    print("🔌 Nouveau client WebSocket connecté")
    ws_clients.append(ws)

    try:
        # Envoyer un message de bienvenue
        ws.send(
            json.dumps(
                {
                    "type": "connected",
                    "message": "Connecté au bridge MQTT",
                    "timestamp": time.time(),
                }
            )
        )

        # Garder la connexion ouverte
        while True:
            message = ws.receive()
            if message is None:
                break
            # On peut traiter les messages du client ici si nécessaire

    except Exception as e:
        print(f"❌ Erreur WebSocket: {e}")
    finally:
        if ws in ws_clients:
            ws_clients.remove(ws)
        print("🔌 Client WebSocket déconnecté")


@app.route("/")
def index():
    """Page d'accueil simple"""
    return """
    <html>
        <head><title>Bridge MQTT -> WebSocket</title></head>
        <body>
            <h1>Bridge MQTT -> WebSocket</h1>
            <p>WebSocket disponible sur: <code>ws://localhost:8080/ws</code></p>
            <p>Topics MQTT surveillés:</p>
            <ul>
                <li>classroom/+/telemetry</li>
                <li>flipper/+/+</li>
            </ul>
        </body>
    </html>
    """


if __name__ == "__main__":
    # Démarrer le client MQTT dans un thread séparé
    mqtt_thread = Thread(target=start_mqtt, daemon=True)
    mqtt_thread.start()

    # Démarrer le serveur Flask
    print("🚀 Démarrage du serveur WebSocket sur ws://localhost:8080/ws")
    app.run(host="0.0.0.0", port=8080, debug=False)
