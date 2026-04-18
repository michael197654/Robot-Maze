# README

## Beschreibung
Dieses Projekt handelt von der autonomen Steuerung des [PicoGo von Waveshare](https://www.waveshare.com/wiki/PicoGo) durch ein fest-konfigurierbares Labyrinth. Der hier enthaltene Code ist für die autonome Steuerung des PicoGos verantwortlich. 
Der Code ist darauf ausgelegt den PicoGo durch ein mit Linien makiertes Maze zu navigieren. Diese Linien sind sehr esseziell für die funktionsweise der Navigation, daher wird der Code sehr wahrscheinlich nicht in Mazes anderer Art funktionieren. 
Darüber hinaus kommuniziert der PicoGo mit dem Remote client dieses repositories zu kommunizieren. Der PicoGo ist sehr anfällig für schlechte Fahbedingungen im Labyrinth.

## Prerequisites

### Hardware
- [Raspberry Pico WH](https://www.waveshare.com/wiki/PicoGo)
- USB Kabel

### Software
- [Micropython](https://www.raspberrypi.com/documentation/microcontrollers/micropython.html) auf dem Raspberry Pico WH
- [Python](https://www.python.org/downloads/) auf dem eigenen Rechner zum Entwickeln
- [Thonny IDE](https://thonny.org/)

## Setup
### Raspberry Pico:
- installiere [Micropython](https://www.raspberrypi.com/documentation/microcontrollers/micropython.html) auf dem Raspberry Pico WH

### Eigener Rechner:
- installiere [Python](https://www.python.org/downloads/)
- installiere die IDE [Thonny](https://thonny.org/)
### In Thonny:
- Um den Dateienbaum zu sehen: Ansicht -> Dateien
- Um den Dateienbaum des Raspberry Pico zu sehen, nach dem er mit dem Rechner verbunden wurde: Strg + d 
- Verbinde den Raspberry Pico mit dem Rechner und lade den Code auf den Raspberry Pico. Folge dem Guide hier: [Thonny IDE Gudie](https://randomnerdtutorials.com/getting-started-thonny-micropython-python-ide-esp32-esp8266/)
- Lade die Ordner 'lib' und 'src', sowie die Dateien log.txt und main.py auf den Raspberry Pico.

## Benutzung

1. disconnecte den Raspberry Pico vom Rechner
2. Nutze den Turn ON/Off Schalter auf der Unterseite des PicoGos, um ihn einzuschalten
3. der PicoGo sollte nun autonom mit Informationen vom Remote client durch das Labyrinth fahren

Der PicoGo kann auch mit Kabelverbindung zum Rechner betrieben werden. Der Wiederstand des Kabels sorgt jedoch in den meisten fällen für eine schlechte Fahrt!
## Struktur
```markdown
Robo/
├── Readme.md
├── log.txt
├── main.py
├── lib/
│   ├── __init__.py
│   ├── ble_advertising.py
│   ├── ble_pico.py
│   ├── motors.py
│   └── tracking_sensor.py
└── src/
    ├── __init__.py
    ├── bfs.py
    ├── config.py
    ├── constants.py
    ├── queue.py
    └── sensors.py
```

## License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

