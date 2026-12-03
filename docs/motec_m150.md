
[← Back to System Overview](../README.md)

# MoTeC M150 Overview

The MoTeC M150 acts as the Vehicle Control Unit (VCU)
of the electric vehicle. It processes driver inputs and
vehicle data to control the electric drivetrain.

## Key Specifications

- **Supply Voltage:** 12 V nominal
- **Analogue Voltage Inputs:** 17
- **Analogue Temperature Inputs:** 6
- **CAN Interfaces:** 3
- **Data Logging Memory:** 250 MB
- **Configuration Software:** MoTeC M1 Tune
- **PC Communication:** Ethernet

## System Control & Telemetry

- **Driver Inputs:** Reads accelerator pedal position,
  brake pressure and driver switch inputs.
- **Motor Control:** Processes driver inputs and sends
  torque requests to the motor controller over CAN.
- **BMS Integration:** Receives battery status and
  operating limits from the BMS.
- **Dashboard Communication:** Communicates vehicle
  data and operating status to the MoTeC C127.
- **Data Logging:** Records vehicle data for testing,
  fault diagnosis and performance analysis.

## System Diagram

```mermaid
flowchart TD
    A[Accelerator Pedal Sensors] --> M
    B[Brake Pressure Sensors] --> M
    C[Driver Switches] --> M
    D[12 V Supply] --> M

    M[MoTeC M150 - VCU]

    M <-->|CAN| E[Motor Controller]
    M <-->|CAN| F[Orion BMS 2]
    M <-->|CAN| G[MoTeC C127 Dashboard]
    M <-->|Ethernet| H[Laptop - M1 Tune]
```

Functional overview of the M150 and its main interfaces.

## References

- [MoTeC M150 Specifications](https://www.motec.com.au/products/M150)
- [CAN Architecture](can_architecture.md)
- [Electrical Safety System](electrical_safety_system.md)
