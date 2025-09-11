# Schachuhr mit ESP32 und LCD-Display

## Projektbeschreibung

Dieses Projekt dient der Entwicklung einer digitalen Schachuhr auf Basis eines Firebeetle ESP32-E Mikrocontrollers.  
Das Projekt wird im Rahmen des Moduls **5CS-MICON-60 Mikrocontroller** an der **DHSN Leipzig** durchgeführt.

---

## Verwendete Hardware

* **Mikrocontroller:** DFRobot Firebeetle ESP32-E V1.0 (DFR0654)
* **Anzeige:** 16x2 Zeichen LCD (Modell 1602A)
* **Eingabe:** 4x Taster (Push Buttons)
* **Audio-Ausgabe:** 2x Piezosummer
* **Breadboard:** Standard-Steckplatine
* **Widerstand:** 220Ω (als Vorwiderstand für die LCD-Hintergrundbeleuchtung)
* **Jumper-Kabel**

---

## Verkabelung

Die Verbindung zwischen dem Firebeetle ESP32-E und den externen Komponenten ist wie folgt realisiert:

| Bauteil    | Pin-Name | Verbindung zu Firebeetle Pin | GPIO (für Code)                | Funktion                           |
|:-----------|:---------|:-----------------------------|:-------------------------------|:-----------------------------------|
| **LCD**    | GND      | GND                          | -                              | Masse                              |
|            | VDD      | 3V3                          | -                              | Spannungsversorgung (+3.3V)        |
|            | VO       | Mittlerer Pin Potentiometer  | -                              | Kontrasteinstellung                |
|            | RS       | 25/D2                        | `Pin(25)`                      | Register Select                    |
|            | R/W      | GND                          | -                              | Read/Write (auf Write gesetzt)     |
|            | E        | 26/D3                        | `Pin(26)`                      | Enable                             |
|            | D4       | 14/D6                        | `Pin(14)`                      | Daten-Pin 4                        |
|            | D5       | 13/D7                        | `Pin(13)`                      | Daten-Pin 5                        |
|            | D6       | 12/D13                       | `Pin(12)`                      | Daten-Pin 6                        |
|            | D7       | 4/D12                        | `Pin(4)`                       | Daten-Pin 7                        |
|            | BLA      | 3V3 (via 220Ω Widerstand)    | -                              | Anode Hintergrundbeleuchtung (+)   |
|            | BLK      | GND                          | -                              | Kathode Hintergrundbeleuchtung (-) |
| **Taster** | P1       | 22/SCL                       | `Pin(22, Pin.IN, Pin.PULL_UP)` | Spieler 1 Zug beendet              |
|            | P2       | 18/SCK                       | `Pin(18, Pin.IN, Pin.PULL_UP)` | Spieler 2 Zug beendet              |
|            | Modus    | 23/MOSI                      | `Pin(23, Pin.IN, Pin.PULL_UP)` | Moduswahl / Pause                  |
|            | Reset    | 19/MISO                      | `Pin(19, Pin.IN, Pin.PULL_UP)` | Spiel zurücksetzen / Starten       |
| **Summer** | Links    | 17/D10                       | `Pin(17, Pin.OUT)`             | Akustisches Signal Spieler 1       |
|            | Rechts   | 21/SDA                       | `Pin(21, Pin.OUT)`             | Akustisches Signal Spieler 2       |

---

## Funktionsweise der Komponenten (Vorbereitung für die Präsentation)

### 1. Firebeetle ESP32-E (Der Mikrocontroller)

* **Was ist das?** Der ESP32 ist das **Gehirn** unserer Schachuhr. Es ist ein kleiner, leistungsfähiger Computer auf einem einzigen Chip, der speziell für IoT-Anwendungen und die Steuerung von Elektronik entwickelt wurde.
* **Wie funktioniert er?** Er führt den MicroPython-Code aus (`main.py`), den wir auf ihn geladen haben. Zeile für Zeile arbeitet er die Logik ab: Er prüft die Taster, berechnet die verbleibende Zeit, und sendet Befehle an das LCD und die Summer. Seine **GPIO-Pins** (General Purpose Input/Output) sind die Schnittstelle zur Außenwelt, über die er mit den anderen Bauteilen kommuniziert.
* **Ansteuerung im Code:** Die `machine.Pin` Klasse ist das zentrale Werkzeug in MicroPython, um die GPIO-Pins zu steuern. Wir definieren, ob ein Pin ein Eingang (z.B. für einen Taster) oder ein Ausgang (z.B. für einen Summer) sein soll.

### 2. Der serielle Controller (USB-zu-UART-Brücke)

* **Was ist das?** Auf dem Firebeetle-Board befindet sich ein Chip (z.B. der `CH340K`), der als "Übersetzer" zwischen dem USB-Anschluss deines Computers und dem ESP32-Mikrocontroller fungiert.
* **Warum wird er gebraucht?** Der ESP32 selbst spricht kein USB, sondern eine einfachere serielle Sprache namens **UART**. Der Chip wandelt die USB-Signale in UART-Signale um (und umgekehrt). Das ermöglicht es uns, über ein normales USB-Kabel:
    1.  Neue Firmware und unseren Python-Code auf den ESP32 zu laden (Flashen).
    2.  Mit dem ESP32 zu kommunizieren, z.B. um `print()`-Ausgaben aus unserem Skript zu sehen.
* **Bezug im Projekt:** Die `esptool`-Befehle in der Installationsanleitung nutzen genau diesen Chip, um über den `COM`-Port mit dem ESP32 zu kommunizieren und den Flash-Speicher zu löschen oder zu beschreiben.

### 3. LCD 1602A (Die Anzeige)

* **Was ist das?** Ein Zeichen-basiertes Flüssigkristalldisplay (Liquid Crystal Display). Es kann **2 Zeilen mit je 16 Zeichen** darstellen.
* **Wie funktioniert es?** Das Display hat einen eigenen kleinen Controller, der Befehle entgegennimmt. Wir senden ihm nicht das Bild eines Buchstabens, sondern den Befehl "Schreibe das Zeichen 'A' an Position (Zeile 0, Spalte 5)". In unserem Projekt nutzen wir den **4-Bit-Modus** (Pins D4-D7), was GPIO-Pins am ESP32 spart. Der Pin `RS` (Register Select) schaltet um, ob wir einen Befehl (z.B. "Cursor bewegen") oder Daten (z.B. "Buchstabe 'P'") senden. Der `E` (Enable) Pin signalisiert dem Display, wann es die anliegenden Daten einlesen soll.
* **Ansteuerung im Code:** Die komplexen Details werden von den Bibliotheken `lcd_api.py` und `esp32_gpio_lcd.py` abstrahiert. Im `main.py` initialisieren wir es simpel mit `lcd = GpioLcd(...)` und steuern es dann mit einfachen Befehlen wie `lcd.putstr(f"P1 > {zeit}")` oder `lcd.clear()`.

### 4. Taster (Die Eingabe)

* **Was sind das?** Einfache mechanische Schalter. Wenn man sie drückt, schließen sie einen Stromkreis.
* **Wie funktionieren sie (mit `PULL_UP`)?** Wir konfigurieren die GPIO-Pins der Taster als Eingänge mit einem internen **Pull-up-Widerstand** (`Pin.PULL_UP`).
    * **Normalzustand (nicht gedrückt):** Der interne Widerstand zieht die Spannung am Pin auf 3.3V (logisch `1` oder `HIGH`).
    * **Gedrückter Zustand:** Der Taster schließt den Stromkreis zu Ground (GND). Die Spannung am Pin wird auf 0V (logisch `0` oder `LOW`) heruntergezogen.
    * **Vorteil:** Dies ist eine sehr stabile Methode, da der Pin immer einen definierten Zustand (`1` oder `0`) hat und nicht "in der Luft hängt" (floating).
* **Ansteuerung im Code:** Wir initialisieren die Taster mit `button_p1 = Pin(22, Pin.IN, Pin.PULL_UP)`. In der Hauptschleife fragen wir den Zustand mit `if button_p1.value() == 0:` ab. Die `0` bedeutet also "gedrückt".

### 5. Piezosummer (Das Audio-Feedback)

* **Was ist das?** Ein Bauteil, das elektrische Energie in Schall umwandelt.
* **Wie funktioniert er?** Im Inneren befindet sich ein piezoelektrisches Material, das sich verformt, wenn eine Spannung angelegt wird. Indem wir die Spannung sehr schnell an- und ausschalten, bringen wir das Material zum Vibrieren. Diese Vibrationen erzeugen die Töne, die wir hören.
* **Ansteuerung im Code:** Wir definieren die zugehörigen Pins als Ausgänge: `buzzer_left = Pin(17, Pin.OUT)`. Um einen Ton zu erzeugen, schalten wir den Pin an (`buzzer_left.value(1)`) und nach einer kurzen Pause wieder aus (`buzzer_left.value(0)`). Die Funktion `beep()` im Code kapselt genau diese Logik.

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