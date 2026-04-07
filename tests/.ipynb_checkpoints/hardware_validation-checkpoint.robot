*** Settings ***
Documentation     Automatisierte Hardware-Validierung.
Library           ../libraries/MyHardware.py
Suite Setup       Hardware Verbindung Aufbauen    port=COM11
Suite Teardown    Hardware Trennen

*** Test Cases ***
SPI Loopback Kommunikation Verifizieren
    [Documentation]    Prüft SPI Loopback.
    ${test_byte}=      Set Variable    165
    ${ergebnis}=       SPI Loopback Test Durchfuehren    ${test_byte}
    Log To Console     \nGesendet: ${test_byte} | Empfangen: ${ergebnis}
    Should Be Equal As Integers    ${ergebnis}    ${test_byte}

PWM Signal Ausgang Pruefen
    [Documentation]    Überprüft PWM am ESP32.
    ${ziel_duty}=      Set Variable    70
    ${messwert}=       PWM Signal Validieren    duty_cycle=${ziel_duty}
    Log To Console     \nSoll-Duty: ${ziel_duty}% | Ist-Messung: ${messwert}%
    Should Be Equal As Numbers    ${messwert}    ${ziel_duty}