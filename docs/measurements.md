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

## NTC thermistor on A1 (10k fixed resistor, beta = 3950)
- Node voltage: script 1.583 V, multimeter 1.58 V
- Room temp: script 26.7 °C, reference ~26 °C (diff 0.7 °C)
- Held by fingers: peaked at 32.6 °C, cooled back with exponential decay
- 10k resistor measured 9.82 kΩ (code uses nominal 10 kΩ)