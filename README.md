# Schachuhr mit ESP32 und LCD-Display

## Projektbeschreibung

Dieses Projekt dient der Entwicklung einer digitalen Schachuhr auf Basis eines Firebeetle ESP32-E Mikrocontrollers. Das Projekt wird im Rahmen des Moduls **5CS-MICON-60 Mikrocontroller** an der **DHSN Leipzig** durchgeführt.

Aktuell befindet sich das Projekt in der ersten Phase, in der die grundlegende Hardware-Ansteuerung, insbesondere des 1602A LC-Displays, realisiert und getestet wird.

---

## Verwendete Hardware

* **Mikrocontroller:** DFRobot Firebeetle ESP32-E V1.0
* **Anzeige:** 16x2 Zeichen LCD (Modell 1602A)
* **Breadboard:** Standard-Steckplatine
* **Potentiometer:** 10kΩ (zur Kontrasteinstellung des Displays)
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

* **Firmware:** [MicroPython für ESP32](https://micropython.org/download/esp32/)
* **IDE:** PyCharm
* **Plugin:** MicroPython Tools von Lukas Kremla

---

## Bibliotheken & Quellen

Für die Ansteuerung des LC-Displays werden externe Bibliotheken verwendet.

* `lcd_api.py`
* `esp32_gpio_lcd.py`

Diese stammen aus dem folgenden GitHub-Repository von Dave Hylands:
* **Quelle:** [https://github.com/dhylands/python_lcd](https://github.com/dhylands/python_lcd)

---

## Aktueller Projektstatus

* [x] MicroPython-Firmware auf dem ESP32 installiert.
* [x] LCD-Display erfolgreich mit dem ESP32 verkabelt.
* [x] Ansteuerung des Displays über MicroPython-Skript funktioniert.
* [x] Erfolgreiche Ausgabe von Test-Text auf dem Display.

## Nächste Schritte

* [ ] Implementierung von zwei Tastern zur Steuerung der Uhr.
* [ ] Entwicklung der Timer-Logik für Spieler 1 und Spieler 2.
* [ ] Anzeige der verbleibenden Zeit auf dem LCD.
* [ ] Hinzufügen einer Pausen- und Reset-Funktion.