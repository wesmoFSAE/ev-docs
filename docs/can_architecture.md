[← Back to System Overview](../README.md)

# CAN Architecture

## Purpose

This document defines the CAN communication architecture of the Formula SAE electric vehicle. It describes the physical network, connected nodes, communication responsibilities, and management of the CAN interface.

---

## CAN Network Overview

The EV uses a single shared CAN bus operating at **500 kbit/s**. All CAN-enabled subsystems communicate through the same physical network.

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

The CAN network uses a strict linear bus topology to prevent signal reflections. 

```mermaid
flowchart LR
    CAN["CAN Bus Stub<br/>500 kbit/s"]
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

### Physical Implementation Details

*   **Wiring:** Shielded twisted pair (STP) cable to reject electromagnetic interference from the high-voltage tractive system.
*   **Lines:** CAN High (CAN_H) and CAN Low (CAN_L).
*   **Termination:** Standard 120Ω termination resistors must be placed physically at the two extreme physical ends of the linear bus loop. 

| Parameter | Value |
|---|---|
| Bus Type | CAN 2.0B |
| Baud Rate | 500 kbit/s |
| Topology | Linear Bus |
| Nominal Bus Impedance | 120Ω |

---

## CAN Node Summary

### 🧠 MoTeC M150 (VCU)
Central vehicle controller. Processes driver inputs (like APPS and Brake pressure), manages vehicle state machines (Ready-to-Drive logic), handles safety conflict monitoring, and commands inverter operations.

### ⚙️ EMSISO H300 (Inverter)
CANopen CiA 402 compliant motor controller. Drives the PMAC motor by receiving high-frequency torque commands and tracking state switches via the `Controlword`. Provides vital telemetry feedback including DC Link Voltage, motor velocity, and thermal states.

### 🔋 Orion BMS 2
Battery Management System. Continuously monitors cell voltages, internal pack temperatures, and current accumulation. Transmits absolute pack limits, SOC, and instantaneous discharge thresholds to the VCU to prevent over-discharge or thermal runaways.

### 📺 MoTeC C127 (Dashboard)
Driver display unit. Collects state feedback and fault information directly from the VCU over CAN to display warnings, status indicators, and speed metrics to the driver in real-time.

### 📈 Raspberry Pi (Telemetry)
A purely passive CAN data logger. Operates in listen-only mode to capture and log raw CAN frames to local storage for post-run analysis. **Crucial Safety Rule:** This node is hardwired so it cannot pull lines low or transmit frames, ensuring it can never disrupt vehicle operation.

### 🌡️ Temperature Boards (Custom PCB)
Decentralized sensor nodes designed to safely capture individual cell/module temperatures inside the accumulator container and relay raw metrics back to the VCU.

---

## DBC & Data Management

The `.dbc` file is the absolute single source of truth for all CAN communication within the vehicle. 

To prevent documentation drift, the detailed bit-level message summaries and signal structures are automatically parsed out of the design file using an automation script (`generate_docs.py`).

*   **Master Design File:** `vehicle_network.dbc`
*   **Detailed Message Catalogue:** See [CAN_Message_Catalogue.md](./can/CAN_Message_Catalogue.md) for the exact auto-generated index of CAN IDs, byte lengths, bit scaling, and signal locations.
