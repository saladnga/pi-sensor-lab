from time import sleep
from gpiozero import LED

led = LED(17)  # GPIO17 = physical pin 11

print("Blinking LED on GPIO17. Press Ctrl+C to stop.")

try:
    while True:
        led.on()
        print("ON (pin should read ~3.3V)")
        sleep(3)
        led.off()
        print("OFF (pin should read ~0V)")
        sleep(3)
except KeyboardInterrupt:
    led.off()
    print("\nStopped.")
