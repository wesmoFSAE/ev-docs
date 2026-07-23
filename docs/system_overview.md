# EV System Overview

## Purpose

This document provides a high-level overview of the Formula SAE electric vehicle (EV) system architecture. It describes the major subsystems, their interactions, and the overall design philosophy.

Detailed subsystem documentation is maintained separately for hardware, software, communications, and testing.

---

## System Architecture Overview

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

%% Control System
subgraph CTRL["Control System"]
    VCU["Vehicle Control Unit<br/>MoTeC M150"]
    DASH["Dashboard<br/>MoTeC C127"]
end

%% Battery System
subgraph BATT["Battery System"]
    BMS["Battery Management System<br/>Orion BMS 2"]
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
```

---

## Key System Components

| Category | Component | Manufacturer / Model | Key Information |
|---|---|---|---|
| Accumulator | Battery Pack | ENEPAQ VTC6 × 80 cells | Lithium-ion energy storage system |
| Accumulator | BMS | Orion BMS 2 | Cell monitoring, protection, charge/discharge limits |
| Accumulator | Temperature/Fusing PCB | Custom PCB | Cell temperature monitoring and accumulator protection |
| Motor Controller | Inverter | EMSISO H300 | Motor torque control and power conversion |
| Motor | Traction Motor | EMRAX 228 MV | Permanent magnet synchronous motor |
| CAN | Vehicle Network | CAN Bus | Communication between VCU, inverter, BMS, and dashboard |
| VCU | Vehicle Control Unit | MoTeC M150 | Vehicle control, torque requests, safety logic |
| Dashboard | Driver Display | MoTeC C127 | Driver information and vehicle status |
| Sensors | Wheel Speed | Individual wheel sensors | Vehicle speed and traction control inputs |
| Sensors | Brake Pressure | Front and rear sensors | Brake input and regenerative braking control |

---

## CAN Communication System

The EV uses Controller Area Network (CAN) communication to allow electronic subsystems to exchange vehicle information over a shared communication network.

CAN provides reliable real-time communication between controllers while reducing the need for dedicated point-to-point signal wiring between individual subsystems.

The main CAN nodes within the vehicle include:

- Vehicle Control Unit (VCU)
- Motor Controller / Inverter
- Battery Management System (BMS)
- Dashboard
- Other vehicle control and monitoring systems

The VCU acts as the central coordinator, receiving vehicle information and issuing control commands to other subsystems.

---

## CAN Database (DBC)

The CAN network is defined using a Database CAN (DBC) file. The DBC provides a standardised definition of CAN messages and signals, including:

- Message identifiers.
- Signal names.
- Bit locations.
- Scaling and offsets.
- Units.
- Transmission rates.
- Message ownership.

Maintaining a controlled DBC ensures that all vehicle subsystems communicate using a consistent interface.

The DBC file is version controlled alongside the EV documentation and software. Any changes to CAN messages must be reviewed and documented to maintain compatibility between vehicle subsystems.

---

## CAN Development Philosophy

The CAN interface is treated as a defined system boundary. Subsystems should communicate through documented interfaces rather than relying on undocumented connections.

This allows:

- Independent subsystem development.
- Bench testing without the complete vehicle.
- Simulation of missing vehicle components.
- Easier future integration of new systems.

---

## Electrical Safety System

The electrical safety system ensures the high voltage traction system can only operate when all required safety conditions are satisfied.

The safety system monitors critical vehicle conditions and provides the ability to safely disable the high voltage system in the event of a fault or emergency.

Key safety functions include:

- Monitoring accumulator voltage and temperature limits.
- Monitoring high voltage isolation.
- Controlling high voltage enable states.
- Detecting vehicle control and plausibility faults.
- Providing emergency shutdown capability.

---

## Safety System Components

| Component | Manufacturer / Model | Function |
|---|---|---|
| Battery Management System / AMS | Orion BMS 2 | Monitors cell voltage, temperature, and accumulator operating limits |
| Isolation Monitoring Device | Bender IMD | Monitors high voltage isolation from chassis |
| Precharge Board | Custom PCB | Controls and monitors accumulator precharge operation |
| Precharge Over-Temperature Detection (PDOC) | Custom PCB | Detects excessive precharge circuit temperature |
| Fault Handler Board | Custom PCB | Processes safety faults and controls shutdown response |
| Brake System Plausibility Device (BSPD) | Custom PCB | Detects implausible accelerator and brake input conditions |
| Contactors | TBD | Connect and disconnect accumulator high voltage output |
| Emergency Stop System | TBD | Provides manual shutdown of the tractive system |

---

## Safety System Operation

The safety system operates independently from normal vehicle control. The VCU requests vehicle operation, but the tractive system is only enabled when all safety conditions are satisfied.

Safety faults can interrupt the shutdown chain and disable the high voltage system.