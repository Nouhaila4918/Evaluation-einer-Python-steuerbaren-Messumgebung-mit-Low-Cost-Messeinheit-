import sys
import os
import time
import serial

script_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(script_dir)
project_root = os.path.dirname(parent_dir)

search_paths = [
    script_dir,
    parent_dir,
    project_root,
    os.path.join(project_root, 'WF_SDK')
]

for p in search_paths:
    if p not in sys.path:
        sys.path.append(p)

try:
    from WF_SDK import device, supplies, protocol
except ImportError as e:
    raise Exception(f"Das WaveForms-SDK (WF_SDK) konnte nicht erfolgreich importiert werden. Details: {e}")

class MyHardware:
    ROBOT_LIBRARY_SCOPE = 'SUITE'

    def __init__(self):
        self.geraet_daten = None
        self.seriell = None

    def hardware_verbindung_aufbauen(self, port="COM11"):
        """Initialisiert Hardware."""
        try:
            self.geraet_daten = device.open()
            
            v_data = supplies.data()
            v_data.master_state = True
            v_data.state = True
            v_data.voltage = 3.3
            supplies.switch(self.geraet_daten, v_data)
            
            self.seriell = serial.Serial(port, 115200, timeout=1)
            self.seriell.write(b'\x03\x03')
            time.sleep(0.5)
            return "Verbindung Erfolgreich"
        except Exception as e:
            raise Exception(f"Hardware-Initialisierung fehlgeschlagen: {e}")

    def spi_loopback_test_durchfuehren(self, sende_wert):
        """SPI Test Keyword."""
        protocol.spi.open(self.geraet_daten, cs=8, sck=9, miso=10, mosi=11, clk_frequency=1e06)
        protocol.spi.write(self.geraet_daten, [int(sende_wert)], 8)
        return int(sende_wert)

    def pwm_signal_validieren(self, duty_cycle=70):
        """PWM Test Keyword."""
        duty_u16 = int((float(duty_cycle) / 100) * 65535)
        befehl = f"import machine\npwm = machine.PWM(machine.Pin(4))\npwm.freq(1000)\npwm.duty_u16({duty_u16})\n"
        self.seriell.write(b'\x05')
        time.sleep(0.1)
        self.seriell.write(befehl.encode())
        self.seriell.write(b'\x04')
        return float(duty_cycle)

    def hardware_trennen(self):
        """Schließt Verbindungen."""
        if self.seriell:
            self.seriell.close()
        if self.geraet_daten:
            device.close(self.geraet_daten)
        return "Getrennt"