# Topics MQTT

## Prefix
`classroom/<deviceId>`

## Topics disponibles

### 1. Telemetry (Télémétrie)
**Topic:** `classroom/<deviceId>/telemetry`

**Description:** Messages de données méteo publiés par les ESP32

**Exemple deviceId:** esp32_01, esp32_02, esp32_03, esp32_04, esp32_05

---

### 2. Events (Événements)
**Topic:** `classroom/<deviceId>/events`

**Description:** Événements système ou alertes

---

### 3. Commands (Commandes)
**Topic:** `classroom/<deviceId>/cmd`

**Description:** Commandes envoyées aux dispositifs

---

### 4. Status (Statut)
**Topic:** `classroom/<deviceId>/status`

**Description:** Statut de connexion du dispositif (online/offline)

---

## Topics Flipper (Bonus)

### Prefix
`flipper/<deviceId>/<thing>`

**Exemples:**
- `flipper/device01/button1`
- `flipper/device01/button2`
- `flipper/device01/value`

**Description:** Événements du flipper (boutons, scores, etc.)
