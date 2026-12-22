# Evaluation einer Python-steuerbaren Messumgebung mit Low-Cost-Messeinheit

## Projektbeschreibung

Dieses Repository gehört zur Ausarbeitung **„Evaluation einer Python-steuerbaren Messumgebung mit Low-Cost-Messeinheit“**.

Ziel des Projekts ist der Aufbau und die Bewertung einer Python-gesteuerten Messumgebung für digitale und analoge Hardwaretests mit kostengünstiger Messhardware.

Die Messumgebung kombiniert:

- **ESP32-C3** als steuerbare Hardwarekomponente
- **Digilent Digital Discovery** für digitale Mess- und Testaufgaben
- **Analog Discovery 3** mit **Impedance Analyzer Adapter** für analoge Messungen
- **Python** zur Hardwareansteuerung
- **Robot Framework** zur Automatisierung und Dokumentation von Testabläufen

## Ziel des Projekts

Im Fokus stehen:

- softwaregesteuerte Signalerzeugung
- digitale Validierung mit **SPI-Loopback**
- Messung von **PWM-Signalen**
- Impedanzanalyse von:
  - Widerstand
  - Kondensator
  - RC-Reihenschaltung
- automatisierte Hardwaretests mit **Robot Framework**



## Systemübersicht

Schematische Darstellung der Python-steuerbaren Messumgebung zur automatisierten Durchführung von Hardwaretests mit ESP32-C3, Digilent-Messgeräten und Robot Framework.

![Automatisierte Hardwaretests](Automatisierte%20Hardwaretests%20mit%20Python.png)




## Projektstruktur

- `libraries/` – Python-Bibliotheken zur Hardwareansteuerung
- `results/` – Mess- und Testergebnisse
- `tests/` – Automatisierte Hardwaretests
- `images/` – Projektbilder
- `*.ipynb` – Jupyter Notebooks zur Durchführung und Auswertung der Messungen




