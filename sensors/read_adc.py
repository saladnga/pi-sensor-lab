import time
import board
from adafruit_ads1x15 import ADS1115, AnalogIn, ads1x15

i2c = board.I2C()
ads = ADS1115(i2c)
chan = AnalogIn(ads, ads1x15.Pin.A0)

print("Reading A0. Turn the potentionmeter. Ctrl+C to stop.")

try:
    while True:
        print(f"raw: {chan.value:6d} | voltage: {chan.voltage:.3f} V")
        time.sleep(0.5)
except KeyboardInterrupt:
    print("\nStopped.")
