# EV System Overview

## Purpose

This document provides a high-level overview of the Formula SAE electric vehicle (EV) system architecture. It describes the major subsystems, their interactions, and the overall system design philosophy.

Detailed subsystem documentation is maintained separately for hardware, software, communications, safety systems, and testing.

---

# System Architecture Overview

The EV system consists of several interconnected domains:

- **High Voltage System:** Stores and delivers electrical energy from the accumulator to the motor through the inverter.
- **Control System:** Coordinates vehicle operation through the Vehicle Control Unit (VCU), managing power delivery, vehicle behaviour, and subsystem communication.
- **Electrical Safety System:** Ensures the tractive system operates within safe limits and provides fault detection and shutdown capability.
- **Communication System:** Provides data exchange between electronic control units using CAN networks.
- **Vehicle Sensors:** Provide driver inputs and vehicle state information required for control decisions.

The VCU acts as the central control node of the vehicle. It receives inputs from sensors, communicates with other controllers, and commands the inverter to produce the required motor torque.

The current vehicle architecture uses a single motor powertrain. Future development aims to improve system modularity through standardised interfaces and a dedicated development platform, allowing subsystems to be tested independently of the complete vehicle.

```mermaid
flowchart TB

%% High Voltage System
subgraph HV["High Voltage System"]
    ACC["Accumulator<br/>ENEPAQ VTC6 × 80 cells"]
    PRE["Precharge / HV Distribution"]
    INV["Inverter<br/>EMSISO H300"]
    MOT["Motor<br/>EMRAX 228 MV"]
    
    ACC --> PRE
    PRE --> INV
    INV --> MOT
end

%% Control and Safety System
subgraph CTRL["Control and Safety System"]
    VCU["Vehicle Control Unit<br/>MoTeC M150"]
    BMS["Battery Management System<br/>Orion BMS 2"]
    DASH["Dashboard<br/>MoTeC C127"]
end

%% Vehicle Sensors
subgraph SENS["Vehicle Sensors"]
    PEDAL["Accelerator Pedal"]
    BRAKE["Brake Pressure Sensors<br/>Front + Rear"]
    WHEEL["Wheel Speed Sensors<br/>Individual wheels"]
end

%% Communication System
VCU <-->|CAN| INV
VCU <-->|CAN| BMS
VCU <-->|CAN| DASH

%% Sensor Inputs
PEDAL --> VCU
BRAKE --> VCU
WHEEL --> VCU
