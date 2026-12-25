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