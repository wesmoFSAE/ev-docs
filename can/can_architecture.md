# CAN Architecture

## Purpose

This document defines the CAN communication architecture of the Formula SAE electric vehicle. It describes the physical network, connected nodes, communication responsibilities, and management of the CAN interface.

---

## CAN Network Overview

The EV uses a single shared CAN bus operating at **500 kbit/s**.

All CAN-enabled subsystems communicate through the same physical network.

| Node | Device | Role |
|---|---|---|
| VCU | MoTeC M150 | Vehicle control and system coordination |
| Inverter | EMSISO H300 | Motor control using CANopen CiA 402 |
| BMS | Orion BMS 2 | Battery monitoring and protection |
| Dashboard | MoTeC C127 | Driver display and vehicle information |
| Telemetry | Raspberry Pi | Passive CAN data logging |
| Temperature Boards | Custom PCB | Battery temperature monitoring |

---

## CAN Topology

The CAN network uses a linear bus topology.

Physical implementation:

- Shielded twisted pair wiring.
- CAN High (CAN_H).
- CAN Low (CAN_L).

| Parameter | Value |
|---|---|
| Bus Type | CAN |
| Baud Rate | 500 kbit/s |
| Topology | Linear bus |
| Termination | TBD |

```mermaid
flowchart LR
CAN["CAN Bus<br/>500 kbit/s"]
M150["MoTeC M150<br/>VCU"]
H300["EMSISO H300<br/>Inverter"]
BMS["Orion BMS 2"]
C127["MoTeC C127<br/>Dashboard"]
PI["Raspberry Pi<br/>Telemetry"]
TEMP["Temperature Boards<br/>Custom PCB"]

M150 --- CAN
H300 --- CAN
BMS --- CAN
C127 --- CAN
PI --- CAN
TEMP --- CAN
```

---

## Communication Matrix

| Source | Destination | Purpose |
|---|---|---|
| M150 VCU | H300 Inverter | CANopen control, enable commands, torque requests |
| H300 Inverter | M150 VCU | Motor speed, temperatures, status, faults |
| Orion BMS 2 | M150 VCU | SOC, voltage, current, limits, fault status |
| M150 VCU | C127 Dashboard | Vehicle status |
| Temperature Boards | M150 VCU | Battery temperature measurements |
| All CAN Nodes | Raspberry Pi | Telemetry logging |

---

## CAN Node Summary

| Node | Function |
|---|---|
| MoTeC M150 | Central vehicle controller. Processes driver inputs, manages vehicle state, and commands inverter operation. |
| EMSISO H300 | CANopen CiA 402 motor controller. Receives torque commands and provides motor and inverter feedback. |
| Orion BMS 2 | Provides battery status and protection information. |
| MoTeC C127 | Displays vehicle information to the driver. |
| Raspberry Pi | Passive CAN telemetry logger. |
| Temperature Boards | Monitor battery temperatures. |

---

## CANopen Interface

The EMSISO H300 communicates using the CANopen CiA 402 drive profile.

The M150 VCU controls inverter operation through:

- Network Management (NMT).
- Process Data Objects (PDOs).
- Controlword commands.
- Torque requests.

The inverter provides feedback including:

- Motor speed.
- Motor temperature.
- Controller temperature.
- DC link voltage.
- Operating status.
- Fault information.

---

## DBC Management

The DBC file is the single source of truth for CAN communication within the vehicle.

The DBC defines:

- CAN message identifiers.
- Message ownership.
- Signal definitions.
- Bit locations.
- Scaling.
- Units.
- PDO mappings.

The DBC is version controlled alongside the EV documentation.