# TP - IoT Svelte MQTT

Projet IoT utilisant **Flask** (Python) et **Svelte** pour visualiser des données météo en temps réel via MQTT.

## 🏗️ Architecture

- **front/** : Application Svelte pour l'interface utilisateur
- **bridge/** : Bridge Flask MQTT → WebSocket
- **contracts/** : Documentation des topics MQTT
- **backend/** : API Flask (bonus)

## 🚀 Installation et lancement

### 1. Bridge MQTT → WebSocket

```bash
cd bridge

# Créer un environnement virtuel
python3 -m venv venv
# ou
python -m venv venv

# Activer l'environnement virtuel
source venv/bin/activate  # Sur macOS/Linux
# ou sur Windows: venv\Scripts\activate

# Installer les dépendances
pip3 install -r requirements.txt
# ou
pip install -r requirements.txt

# Lancer le serveur
python3 server.py
# ou
python server.py
```

Le bridge sera accessible sur `ws://localhost:8080/ws`

### 2. Frontend Svelte

```bash
cd front
npm install
npm run dev
```

L'application sera accessible sur `http://localhost:5173`

## 📡 Broker MQTT

**Adresse:** `captain.dev0.pandor.cloud:1884`

**Topics surveillés:**
- `classroom/+/telemetry` - Données météo des 5 ESP32
- `flipper/+/+` - Événements flipper (bonus)

## 🌡️ Stations météo

Le projet affiche 5 stations ESP32 avec leurs données :

| Device ID  | Lieu      |
|------------|-----------|
| esp32_01   | Paris     |
| esp32_02   | Lyon      |
| esp32_03   | Marseille |
| esp32_04   | Toulouse  |
| esp32_05   | Bordeaux  |

## 📊 Données affichées

Pour chaque station :
- 🌡️ Température (°C)
- 💧 Humidité (%)
- 🎯 Pression (hPa)
- 🔋 Niveau de batterie (%)
- ⏰ Dernière mise à jour
- 🟢/🔴 Statut (online/offline)

Plus des statistiques globales :
- Température moyenne
- Humidité moyenne
- Nombre de stations actives

## 🔧 Technologies utilisées

**Backend:**
- Flask (serveur web Python)
- flask-sock (WebSocket)
- paho-mqtt (client MQTT)

**Frontend:**
- SvelteKit
- TypeScript
- WebSocket natif

## 📝 Contracts

Voir `contracts/topics.md` pour la documentation des topics MQTT.

Voir `contracts/examples.json` pour des exemples de payloads.

## 🎨 Fonctionnalités

- ✅ Connexion temps réel via WebSocket
- ✅ Affichage des 5 stations météo
- ✅ Indicateurs online/offline
- ✅ Statistiques moyennes
- ✅ Design moderne et responsive
- ✅ Reconnexion automatique
- ✅ Code couleur par statut

## 📦 Structure du projet

```
IoT/
├── bridge/
│   ├── server.py           # Bridge MQTT → WebSocket
│   └── requirements.txt
├── front/
│   └── src/
│       └── routes/
│           └── +page.svelte  # Interface principale
├── contracts/
│   ├── topics.md           # Documentation topics
│   └── examples.json       # Exemples de payloads
└── README.md
```

## 💡 Note sur les commandes Python

Selon votre installation, utilisez :
- `python3` et `pip3` (recommandé sur macOS/Linux)
- `python` et `pip` (souvent sur Windows ou certaines installations)

## 👤 Auteur

Fouad Lamnaouar

## 📧 Contact

sean@pandor.media
