from machine import Pin
from esp32_gpio_lcd import GpioLcd
import time

# --- Globale Konstanten ---
# Zeitmodi in Sekunden
MODE_BLITZ = 5 * 60
MODE_CLASSIC = 60 * 60
INCREMENT_BLITZ = 3
LONG_PRESS_MS = 2000

# Definiere die Pins für das LCD entsprechend deiner Verkabelung
lcd = GpioLcd(rs_pin=Pin(25),  # Verbunden mit 25/D2
              enable_pin=Pin(26),  # Verbunden mit 26/D3
              d4_pin=Pin(14),  # Verbunden mit 14/D6
              d5_pin=Pin(13),  # Verbunden mit 13/D7
              d6_pin=Pin(12),  # Verbunden mit 12/D13
              d7_pin=Pin(4),  # Verbunden mit 4/D12
              num_lines=2, num_columns=16
              )

# --- Taster Initialisierung ---
button_p1 = Pin(22, Pin.IN, Pin.PULL_UP)  # 22/SCL
button_p2 = Pin(18, Pin.IN, Pin.PULL_UP)  # 18/SCK
button_mode = Pin(23, Pin.IN, Pin.PULL_UP)  # 23/MOSI
button_reset = Pin(19, Pin.IN, Pin.PULL_UP)  # 19/MISO

# Piezosummer (als Ausgänge initialisieren)
buzzer_left = Pin(17, Pin.OUT) # 17/D10
buzzer_right = Pin(21, Pin.OUT) #21/SDA
buzzer_left.value(0)
buzzer_right.value(0)

# --- Zustandsvariablen ---
# Speichern den aktuellen Zustand des Spiels
game_state = "SETUP"  # Mögliche Zustände: SETUP, READY, RUNNING, PAUSED, FINISHED
current_mode = MODE_BLITZ
time_p1 = current_mode
time_p2 = current_mode
active_player = 0  # 0: Keiner, 1: Spieler 1, 2: Spieler 2
last_tick = 0
pause_start_time = 0

# --- Hilfsfunktionen ---
def beep(buzzer_pin, duration_ms=50):
    """Erzeugt einen kurzen Piepton."""
    buzzer_pin.value(1)
    time.sleep_ms(duration_ms)
    buzzer_pin.value(0)

def end_sound():
    """Erzeugt einen langen Ton für das Spielende."""
    buzzer_left.value(1)
    buzzer_right.value(1)
    time.sleep(5)
    buzzer_left.value(0)
    buzzer_right.value(0)

def format_time(seconds):
    """Formatiert Sekunden in ein MM:SS Format."""
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins:02d}:{secs:02d}"


def update_display():
    """Aktualisiert die LCD-Anzeige basierend auf dem Spielzustand."""
    lcd.clear()
    if game_state == "SETUP":
        mode_name = "Blitz 5+3" if current_mode == MODE_BLITZ else "Classic 60"
        lcd.putstr(f"Modus: \n{mode_name}")
    elif game_state == "READY":
        lcd.putstr("Bereit...\nDruecke P1/P2")
    elif game_state == "PAUSED":
        lcd.putstr("|| PAUSE\nModus=Weiter")
    elif game_state in ["RUNNING", "FINISHED"]:
        p1_indicator = ">" if active_player == 1 else " "
        p2_indicator = ">" if active_player == 2 else " "
        lcd.putstr(f"P1{p1_indicator} {format_time(time_p1)}\nP2{p2_indicator} {format_time(time_p2)}")
        if game_state == "FINISHED":
            winner = "P2 gewinnt!" if time_p1 <= 0 else "P1 gewinnt!"
            # Wir überschreiben die Anzeige mit dem Gewinner, aber die Zeiten bleiben sichtbar
            lcd.move_to(0, 0)
            lcd.putstr("--- SPIEL ENDE ---")
            lcd.move_to(0, 1)
            lcd.putstr(f"   {winner}   ")


def reset_game():
    """Setzt das Spiel komplett zurück."""
    global time_p1, time_p2, active_player, game_state, current_mode
    game_state = "SETUP"
    current_mode = MODE_BLITZ
    time_p1 = current_mode
    time_p2 = current_mode
    active_player = 0
    update_display()


# --- Initialanzeige ---
update_display()

# --- Hauptschleife ---
while True:
    now = time.ticks_ms()

    # --- Zeitmessung (nur im RUNNING-Zustand) ---
    if game_state == "RUNNING":
        elapsed_ms = time.ticks_diff(now, last_tick)
        if elapsed_ms >= 1000:
            seconds_passed = elapsed_ms // 1000
            if active_player == 1:
                time_p1 -= seconds_passed
            elif active_player == 2:
                time_p2 -= seconds_passed
            last_tick += seconds_passed * 1000
            update_display()

            if time_p1 <= 0 or time_p2 <= 0:
                time_p1 = max(0, time_p1)  # Verhindert negative Zeit
                time_p2 = max(0, time_p2)
                game_state = "FINISHED"
                update_display()
                end_sound()

    # --- Taster-Abfrage ---
    # Spieler 1
    if button_p1.value() == 0:
        beep(buzzer_left)
        if game_state == "RUNNING" and active_player == 1:
            if current_mode == MODE_BLITZ: time_p1 += INCREMENT_BLITZ
            active_player = 2
            last_tick = now
        elif game_state == "READY":  # Erster Zug des Spiels
            active_player = 2
            game_state = "RUNNING"
            last_tick = now
        update_display()
        time.sleep_ms(200)

    # Spieler 2
    if button_p2.value() == 0:
        beep(buzzer_right)
        if game_state == "RUNNING" and active_player == 2:
            if current_mode == MODE_BLITZ: time_p2 += INCREMENT_BLITZ
            active_player = 1
            last_tick = now
        elif game_state == "READY":  # Erster Zug des Spiels
            active_player = 1
            game_state = "RUNNING"
            last_tick = now
        update_display()
        time.sleep_ms(200)

    # Modus / Pause
    if button_mode.value() == 0:
        beep(buzzer_right)
        if game_state == "SETUP":
            current_mode = MODE_CLASSIC if current_mode == MODE_BLITZ else MODE_BLITZ
            time_p1, time_p2 = current_mode, current_mode
        elif game_state == "RUNNING":
            game_state = "PAUSED"
            pause_start_time = now
        elif game_state == "PAUSED":
            game_state = "RUNNING"
            paused_duration = time.ticks_diff(now, pause_start_time)
            last_tick += paused_duration  # Korrigiert den Startzeitpunkt um die Pausendauer
        update_display()
        time.sleep_ms(200)

    # Reset
    if button_reset.value() == 0:
        beep(buzzer_left)
        press_start_time = now
        time.sleep_ms(50)  # kurzes Warten, um Prellen zu vermeiden
        while button_reset.value() == 0:
            if time.ticks_diff(time.ticks_ms(), press_start_time) > LONG_PRESS_MS:
                reset_game()
                while button_reset.value() == 0: pass  # Warten auf Loslassen
                break
        else:  # Schleife wurde nicht durch break verlassen -> kurzer Druck
            if game_state == "SETUP":
                game_state = "READY"
                update_display()