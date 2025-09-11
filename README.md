# Schachuhr mit ESP32 und LCD-Display

## Projektbeschreibung

Dieses Projekt dient der Entwicklung einer digitalen Schachuhr auf Basis eines Firebeetle ESP32-E Mikrocontrollers.  
Das Projekt wird im Rahmen des Moduls **5CS-MICON-60 Mikrocontroller** an der **DHSN Leipzig** durchgeführt.

---

## Verwendete Hardware

* **Mikrocontroller:** DFRobot Firebeetle ESP32-E V1.0 (DFR0654)
* **Anzeige:** 16x2 Zeichen LCD (Modell 1602A)
* **Breadboard:** Standard-Steckplatine
* **Widerstand:** 220Ω (als Vorwiderstand für die LCD-Hintergrundbeleuchtung)
* **Jumper-Kabel**

---

## Verkabelung

Die Verbindung zwischen dem Firebeetle ESP32-E und dem 1602A LC-Display ist wie folgt realisiert:

| LCD Pin | Name | Verbindung zu Firebeetle Pin | GPIO (für Code) |
|:--------|:-----|:-----------------------------|:----------------|
| 1       | GND  | GND                          | -               |
| 2       | VDD  | 3V3                          | -               |
| 3       | VO   | Mittlerer Pin Potentiometer  | -               |
| 4       | RS   | 25/D2                        | `Pin(25)`       |
| 5       | R/W  | GND                          | -               |
| 6       | E    | 26/D3                        | `Pin(26)`       |
| 11      | D4   | 14/D6                        | `Pin(14)`       |
| 12      | D5   | 13/D7                        | `Pin(13)`       |
| 13      | D6   | 12/D13                       | `Pin(12)`       |
| 14      | D7   | 4/D12                        | `Pin(4)`        |
| 15      | BLA  | 3V3 (via 220Ω Widerstand)    | -               |
| 16      | BLK  | GND                          | -               |

---

## Software-Setup

* **Firmware:** [MicroPython für ESP32 Version 1.25.0 (2025-04-15)](https://micropython.org/download/esp32/)
* **IDE:** PyCharm
* **Plugin:** MicroPython Tools von Lukas Kremla
* **Python Version:** 3.11

---

## Installation/Konfiguration
- Firmware (.bin Datei) runterladen und die folgenden Befehle im Ordner mit der Firmware ausführen.
- Der Port muss eventuell angepasst werden.
- Dazu unter Windows den Geräte-Manager öffnen und z.B. nach USB-SERIAL CH340K suchen.
- Der Port sollte dahinter stehen.

### Windows PowerShell
- ESP Tools installieren:
- `py -3.11 -m pip install --user esptool`
- Flash speicher vom ESP32 löschen: 
- `py -3.11 -m esptool --chip esp32 --port COM8 erase-flash`
- Firmware installieren: 
- `py -3.11 -m esptool --chip esp32 --port COM8 write-flash -z 0x1000 .\ESP32_GENERIC-20250415-v1.25.0.bin`
- Prüfen, ob ESP ansprechbar ist: 
- `py -3.11 -m esptool --port COM8 chip-id`  
- `py -3.11 -m esptool --port COM8 flash-id`

### WSL - Ubuntu 22.04.5

#### Python 3.11 installieren, falls noch nicht vorhanden

```bash
sudo apt update
sudo apt install -y software-properties-common
sudo add-apt-repository -y ppa:deadsnakes/ppa
sudo apt update
sudo apt install -y python3.11 python3.11-venv python3.11-distutils
```

#### Virtuelle Umgebung erstellen und stubs installieren

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pip show micropython-esp32-esp32_generic-stubs
mkdir -p typings
cp -r .venv/lib/python3.11/site-packages/micropython*stubs* typings/
```

---

## Bibliotheken & Quellen

Für die Ansteuerung des LC-Displays werden externe Bibliotheken verwendet.

* `lcd_api.py`
* `esp32_gpio_lcd.py`

Diese stammen aus dem folgenden GitHub-Repository von Dave Hylands:
* **Quelle:** [https://github.com/dhylands/python_lcd](https://github.com/dhylands/python_lcd)

---