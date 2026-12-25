import math
import time
import board
from adafruit_ads1x15 import ADS1115, AnalogIn, ads1x15

# Circuit constants
VCC = 3.29  # supply voltage (V), measured by ADC at pot max
R_FIXED = 10000  # fixed resistor (ohms)

# Typical 10k NTC constants
R0 = 10000  # NTC resistance at 25 C (ohms)
T0 = 298.15  # 25 C in Kelvin
BETA = 3950  # beta constant

ads = ADS1115(board.I2C())
chan = AnalogIn(ads, ads1x15.Pin.A1)


def ntc_resistance(v):
    # Divider: VCC -- R_FIXED -- node -- NTC -- GND
    return R_FIXED * v / (VCC - v)


def temperature_c(r):
    # Beta equation: 1/T = 1/T0 + ln(R/R0)/BETA
    inv_t = 1 / T0 + math.log(r / R0) / BETA
    return 1 / inv_t - 273.15


def main():
    print("Reading NTC on A1. Hold the sensor to warm it. Ctrl+C to stop.")

    try:
        while True:
            v = chan.voltage
            if 0 < v < VCC:
                r = ntc_resistance(v)
                print(f"V: {v:.3f} V | R: {r:7.0f} ohm | T: {temperature_c(r):5.1f} C")
            else:
                print(f"V: {v:.3f} V (out of range - check wiring)")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
