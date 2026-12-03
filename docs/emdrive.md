
[← Back to System Overview](../README.md)

# emDrive H300 Overview

The emDrive H300 acts as the Motor Control Unit (MCU)
of the electric vehicle. It converts DC power from the
accumulator into three-phase AC power to drive the
EMRAX 228 MV motor.

The controller receives torque requests from the
MoTeC M150 over the CAN bus and uses resolver feedback
to control the motor.

## Key Specifications

- **Model:** emDrive H300
- **Maximum DC Link Voltage:** 450 V
- **Vehicle Supply Voltage:** 288 V nominal
- **Continuous Output Current:** 300 A RMS
- **Peak Output Current:** 450 A RMS
- **Rated Continuous Power:** 135 kW
- **Logic Supply Voltage:** 12–30 V DC
- **Communication:** CAN
- **Configuration Software:** emDrive Configurator

## Motor Control & Feedback

- **Torque Control:** Receives torque requests from
  the VCU and controls the motor output.
- **Power Conversion:** Converts high-voltage DC
  power into three-phase AC power.
- **Resolver Feedback:** Measures rotor position
  for accurate motor control.
- **Temperature Monitoring:** Monitors motor and
  controller temperatures.
- **CAN Communication:** Provides motor speed,
  current, voltage and fault information to the VCU.

## System Safety

- **Pre-charge:** Limits inrush current when charging
  the internal DC-link capacitors.
- **Overcurrent Protection:** Limits excessive motor
  current.
- **Voltage Protection:** Protects the controller
  against overvoltage and undervoltage conditions.
- **Temperature Protection:** Reduces motor output
  or disables operation when temperature limits
  are exceeded.
- **Shutdown Circuit:** Isolates tractive power through
  the accumulator contactors when required.

## System Diagram

```mermaid
flowchart TD
    A[Accumulator - 288 V DC] --> B[Pre-charge and Contactors]
    B --> C[MSD]
    C --> D[emDrive H300 - MCU]
    E[MoTeC M150 - VCU] <-->|CAN| D
    F[12 V Supply] --> D
    D <-->|Three-phase AC| G[EMRAX 228 MV]
    G --> H[Resolver and Temperature Sensors]
    H -->|Feedback| D
    I[Shutdown Circuit] --> B
```

Functional overview of the motor controller and
its connections within the EV system.

## References

- [Emsiso emDrive](https://www.emdrive-mobility.com/)
- [Accumulator Overview](accumulator.md)
- [MoTeC M150 Overview](motec_m150.md)
- [CAN Architecture](can_architecture.md)
- [Electrical Safety System](electrical_safety_system.md)
