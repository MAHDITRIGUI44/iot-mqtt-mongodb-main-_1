# iot-mqtt-mongodb
# 📡 IoT MQTT MongoDB Project

Un projet complet en Python pour la collecte de données depuis des capteurs connectés via ESP32 + MQTT, et le stockage dans MongoDB Atlas.

## 🚀 Fonctionnalités
- Connexion sécurisée MQTT (port 8883, TLS)
- Réception de messages JSON depuis ESP32
- Traitement intelligent des données : ajout de timestamp, vérification des champs attendus, `device_id` automatique
- Stockage structuré dans MongoDB Atlas
- Architecture modulaire et extensible

## 🧠 Technologies
- Python 3.11
- MQTT (via paho-mqtt)
- MongoDB Atlas (via pymongo)
- Pipenv (environnement virtuel)
- dotenv (gestion de la configuration sécurisée)

## 🛠️ Étapes principales du flux de données
1. ESP32 lit les capteurs et publie un message JSON via MQTT
2. Le client Python se connecte au broker sécurisé et reçoit le message
3. Le message est nettoyé, enrichi (timestamp, device_id), puis validé
4. Les données sont stockées dans la base MongoDB Atlas

## 📁 Structure du projet
- `main.py` : Point d'entrée du programme
- `mqtt_core.py` : Connexion MQTT et souscription au topic
- `logic.py` : Traitement de chaque message
- `db.py` : Connexion à MongoDB et insertion des données
- `config.py` : Lecture des variables depuis `.env`
- `devices_config.py` : Champs attendus des capteurs
- `utils.py` : Fonctions auxiliaires comme `device_id` unique
- `.env` : Fichier local pour la configuration (non versionné)

## 📬 Auteur
Mahdi Trigui — [GitHub](https://github.com/MAHDITRIGUI44)
