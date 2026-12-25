# Measurements

## LED circuit (3.3V, 330Ω, red LED)
- Voltage across LED: 1.88 V
- Voltage across resistor: 1.38 V
- Total: 3.26 V (supply measured 3.27 V)
- Current: 1.38 V / 330 Ω ≈ 4.2 mA
- ON, no load (LED removed): 3.27 V
- Drop under load: 0.13 V at ~4.2 mA → GPIO internal resistance ≈ 31 Ω

## Button on GPIO27 (internal pull-up, active low)
- Not pressed: 3.25 V (HIGH)
- Pressed: 0 V (LOW)

## ADS1115 A0 vs multimeter
| Position | Python (V) | Multimeter (V) | Difference |
|---|---|---|---|
| Low  | 0.000 | 0.00 | 0.00 |
| Mid  | 1.547 | 1.56 | 0.01 |
| High | 3.294 | 3.27 | 0.024 (~0.7%, within meter tolerance) |