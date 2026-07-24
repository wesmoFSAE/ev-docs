# CAN Message Catalogue

## Purpose

This document provides a summary of the CAN messages used within the Formula SAE electric vehicle.

The CAN DBC file is the authoritative source for all message definitions, signal mappings, scaling, and byte-level information.

---

## CAN Message Summary

| CAN ID | Message Name | Transmitter | Receiver | Purpose |
|---|---|---|---|---|
| 0x010 | Vehicle Status | MoTeC M150 | Vehicle Systems | Vehicle state and fault information |
| 0x011 | Pedals | MoTeC M150 | Vehicle Systems | Accelerator and brake input measurements |
| 0x012 | Wheel Speeds | MoTeC M150 | Vehicle Systems | Individual wheel speed measurements |
| 0x04D | BMS Status | Orion BMS 2 | MoTeC M150 | Battery status and protection information |
| 0x000 | NMT Commands | MoTeC M150 | EMSISO H300 | CANopen network management |
| 0x200 | RPDO1 | MoTeC M150 | EMSISO H300 | Inverter control commands and torque requests |
| 0x181 | TPDO1 | EMSISO H300 | MoTeC M150 | Motor operating status feedback |
| 0x281 | TPDO2 | EMSISO H300 | MoTeC M150 | Inverter measurements |
| 0x481 | TPDO4 | EMSISO H300 | MoTeC M150 | Inverter warnings and fault information |

---

## Key CAN Interfaces

### MoTeC M150 → EMSISO H300

The M150 controls inverter operation through the CANopen CiA 402 interface.

Commands include:

- CANopen network management.
- Inverter enable and operating state control.
- Torque requests.

---

### EMSISO H300 → MoTeC M150

The H300 provides inverter and motor feedback.

Data includes:

- Motor velocity.
- Actual torque.
- Motor temperature.
- Controller temperature.
- DC link voltage.
- Operating state.
- Fault information.

---

### Orion BMS 2 → MoTeC M150

The BMS provides battery operating information.

Data includes:

- State of charge.
- Pack voltage.
- Pack current.
- Maximum discharge current limit.
- Battery temperature.
- Fault status.

---

### MoTeC M150 → MoTeC C127

The dashboard receives vehicle information for driver display.

Data includes:

- Vehicle state.
- Fault information.
- System status.

---

### Raspberry Pi Telemetry

The Raspberry Pi operates as a passive CAN listener.

Responsibilities:

- Logging CAN traffic.
- Recording vehicle operating data.
- Supporting system analysis and debugging.

The Raspberry Pi does not control vehicle operation.

---

## DBC Relationship

The CAN DBC file is the single source of truth for CAN communication.

The DBC defines:

- CAN message identifiers.
- Signal definitions.
- Byte and bit locations.
- Scaling and offsets.
- Units.
- PDO mappings.

Any changes to CAN communication must be reflected in the DBC before integration.