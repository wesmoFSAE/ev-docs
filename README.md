# EV System Overview

## Purpose
This document serves as the master structural map for the vehicle's electrical architecture. Use this page to understand how data, low-voltage power, and high-voltage tractive paths intersect across the entire car.

---

# System Architecture Overview

The EV system consists of several interconnected domains:

- **High Voltage System:** Tracks the tractive path from the accumulator pack (288V nominal, 336V peak, 80s configuration using ENEPAQ VTC6 modules), through the EMDrive H300 inverter, down to the EMRAX 228 MV motor.
- **Control System:** Centered around the MoTeC M150 VCU, which processes driver inputs (dual APPS and brake pressure) to calculate and transmit the required torque command over the CAN bus to the EMDrive H300 inverter.
- **Shutdown Circuit:** The physical, hardwired safety loop (including the IMD, BMS, BSPD, and emergency switches) that must maintain continuity to supply power to the accumulator isolation relays (AIRs) and enable the tractive system.
- **Communication System:** A single, unified 2-wire CAN bus network that handles all inter-ECU data exchange between the VCU, MCU, BMS, and the data logging hardware (MoTeC C127 dash and Raspberry Pi).
- **Vehicle Sensors:** Feeds critical data to the VCU for control decisions, including the accelerator pedal (dual APPS), brake line pressures, driver dash switches, GPS tracking, and telemetry feedback from the motor/MCU.

The physical layout diagram below maps the components across their distinct vehicle zones, including the pedal box, low voltage box, accumulator, and main PCB box. Subsystems are strictly color-coded to allow rapid tracing on the car: **RED** indicates the High Voltage (HV) tractive path, **Blue** highlights the electronic controllers, and **Orange** defines the hardwired shutdown circuit.

![2026 EV System Diagram](./docs/images/diagram.svg)


* **Subsystem Links:**
  * [⚡ Accumulator Overview](./docs/accumulator.md)
  * [🛡️ Electrical Safety System](./docs/electrical_safety_system.md)
  * [🔌 CAN Bus Architecture](./docs/can_architecture.md)
  * [🎛️ MoTeC M150 Overview](./docs/motec_m150.md)
  * [⚙️ emDrive H300 Overview](./docs/emdrive.md)
