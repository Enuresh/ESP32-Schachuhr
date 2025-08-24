from machine import Pin
from esp32_gpio_lcd import GpioLcd
import time

# Definiere die Pins für das LCD entsprechend deiner Verkabelung
lcd = GpioLcd(rs_pin=Pin(25),      # Verbunden mit 25/D2
              enable_pin=Pin(26),  # Verbunden mit 26/D3
              d4_pin=Pin(14),      # Verbunden mit 14/D6
              d5_pin=Pin(13),      # Verbunden mit 13/D7
              d6_pin=Pin(12),      # Verbunden mit 12/D13
              d7_pin=Pin(4),       # Verbunden mit 4/D12
              num_lines=2, num_columns=16)

# --- Test-Programm ---

# Lösche den Bildschirm und zeige eine Startnachricht an
lcd.clear()
lcd.putstr("Hallo Hoang!\nDisplay Test...") # \n sorgt für einen Zeilenumbruch

# Warte 2 Sekunden
time.sleep(2)

# Zähle einen Countdown
lcd.clear()
lcd.putstr("Countdown:")
for i in range(5, -1, -1):
    lcd.move_to(0, 1) # Gehe zur zweiten Zeile, erste Spalte
    lcd.putstr(f"Start in {i}...")
    time.sleep(1)

# Endnachricht
lcd.clear()
lcd.putstr("Test erfolgreich!")