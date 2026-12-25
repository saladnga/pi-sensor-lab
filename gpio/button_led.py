from signal import pause
from gpiozero import LED, Button

led = LED(17)  # GPIO17, physical pin 11
button = Button(27, bounce_time=0.05)  # GPIO27, physical pin 13


def pressed():
    led.on()
    print("Pressed: LED on")


def released():
    led.off()
    print("Released: LED off")


button.when_pressed = pressed
button.when_released = released

print("Press the button. Ctrl+C to stop.")
pause()
