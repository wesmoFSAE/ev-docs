[← Back to System Overview](../README.md)

# Electrical Safety System

## Purpose

This document describes the electrical safety architecture of the Formula SAE electric vehicle.

The electrical safety system ensures the high-voltage tractive system can only be energised when all required safety conditions are satisfied.

The safety system is primarily hardware-based and operates independently from normal vehicle control. The Vehicle Control Unit (VCU) can request vehicle operation but cannot override a safety fault.

---

## Safety Architecture Overview

The vehicle uses a hardware shutdown circuit to control the high-voltage contactors.

The shutdown circuit consists of multiple normally-open safety devices connected in series. All devices must be closed for the shutdown circuit to energise the contactor control system.

Opening any device in the shutdown circuit removes power from the contactor control circuit and disconnects the accumulator from the tractive system.

The main safety functions are:

- Monitoring accumulator voltage and temperature limits.
- Monitoring high-voltage isolation.
- Detecting brake and accelerator plausibility faults.
- Providing emergency shutdown capability.
- Preventing unintended vehicle activation.

---

## Shutdown Circuit

The shutdown circuit includes:

- Low Voltage Master Switch
- Tractive System Master Switch (TSMS)
- Three Emergency Stop switches
- Isolation Monitoring Device (IMD)
- Battery Management System (BMS) fault output
- Brake Over-Travel Switch (BOTS)
- Brake System Plausibility Device (BSPD)
- High-voltage interlocks
- Fault Handler Board

```mermaid
flowchart LR

LV["Low Voltage Master Switch"]
TSMS["Tractive System Master Switch"]
ESTOP["3 × Emergency Stops"]
IMD["Bender IMD"]
BMS["Orion BMS 2 Fault Output"]
BOTS["Brake Over-Travel Switch"]
BSPD["Brake System Plausibility Device"]
INT["HV Interlocks"]
FH["Fault Handler Board<br/>Fault Latching"]
NC["Negative Contactor"]

LV --> TSMS
TSMS --> ESTOP
ESTOP --> IMD
IMD --> BMS
BMS --> BOTS
BOTS --> BSPD
BSPD --> INT
INT --> FH
FH --> NC
```

The shutdown circuit directly controls the negative contactor coil.

The positive contactor is controlled by the precharge PCB.

---

## Contactor and Precharge Operation

When the shutdown circuit is closed:

1. The negative contactor can be energised.
2. The precharge PCB begins the precharge sequence.
3. The precharge resistor is connected into the HV circuit.
4. The precharge PCB monitors inverter-side DC voltage.
5. When inverter-side voltage reaches greater than 90% of accumulator voltage, the positive contactor is closed.
6. The precharge resistor temperature is monitored during operation.

The shutdown circuit removes accumulator HV power from the tractive system.

The H300 inverter logic supply remains powered after shutdown, allowing communication and fault/status reporting.

The precharge PCB currently operates as a standalone subsystem. CAN capability exists in the hardware but is not currently implemented.

---

## Safety Components

| Component | Function |
|---|---|
| Orion BMS 2 | Monitors accumulator condition and provides shutdown fault output |
| Bender IMD | Monitors HV isolation between positive/negative rails and chassis |
| Custom Temperature Boards | Measure accumulator temperatures and communicate measurements to the BMS over CAN |
| Precharge PCB | Controls precharge resistor and positive contactor operation |
| Fault Handler Board | Provides fault latching and shutdown circuit management |
| BSPD | Detects brake/accelerator plausibility faults |
| BOTS | Provides physical brake over-travel shutdown protection |
| HV Interlocks | Ensure HV connections and service disconnects are correctly installed |
| Emergency Stops | Provide manual shutdown capability |
| Contactors | Connect and disconnect accumulator HV output |

---

## Battery Management System Safety Functions

The BMS monitors accumulator operating conditions and can open the shutdown circuit when unsafe conditions are detected.

The BMS monitors:

- Voltage values outside permitted limits.
- Voltage sense overcurrent protection device status.
- Temperature values outside permitted limits.
- Missing or interrupted voltage measurements.
- Missing or interrupted temperature measurements.
- Internal BMS faults.

If the BMS detects a fault condition:

- The shutdown circuit is opened.
- Required fault indicators are activated.
- The fault state remains active until manually reset.

Accumulator temperature measurement boards communicate with the BMS over CAN. Temperature faults are evaluated by the BMS and handled through the BMS shutdown output.

---

## Isolation Monitoring Device

The Bender IMD monitors insulation resistance between:

- High-voltage positive and chassis.
- High-voltage negative and chassis.

An isolation fault interrupts the shutdown circuit and prevents tractive system operation.

[To be confirmed: exact IMD relay/fault handler integration]

---

## Brake System Safety

The vehicle uses brake pressure sensors and brake safety devices.

### Brake Pressure Sensors

Front and rear brake pressure sensors provide inputs to:

- MoTeC M150 VCU.
- Brake System Plausibility Device.

The VCU uses brake pressure information for vehicle control functions including ready-to-drive logic.

The BSPD uses brake pressure information to detect implausible accelerator and brake operation.

### Brake Over-Travel Switch

The Brake Over-Travel Switch is a physical switch mounted on the brake pedal.

The BOTS is connected directly in series with the shutdown circuit.

Activation of the BOTS opens the shutdown circuit.

### Brake System Plausibility Device

The BSPD monitors accelerator and brake operation.

If an implausible condition is detected, the BSPD interrupts the shutdown circuit.

[To be confirmed: exact BSPD relay/fault handler integration]

---

## Emergency Stop System

The vehicle contains three emergency stop switches:

- Driver cockpit emergency stop.
- Left side vehicle emergency stop.
- Right side vehicle emergency stop.

Activation of any emergency stop opens the shutdown circuit.

---

## High Voltage Interlocks

High voltage interlocks are included in the shutdown circuit.

The interlocks:

- Prevent operation when HV connections or covers are incorrectly installed.
- Interrupt the shutdown circuit when opened.
- Provide physical HV isolation where applicable.

---

## Fault Handling

The fault handler board manages required latching behaviour for safety faults.

Fault sources include:

- BMS faults.
- IMD faults.
- Other safety circuit faults.

The fault handler ensures the shutdown circuit remains open until the required reset procedure has been completed.

[To be confirmed: exact relay configuration and reset behaviour]

---

## Ready-To-Drive System

The vehicle requires a deliberate ready-to-drive sequence before tractive operation is enabled.

The VCU verifies:

- Shutdown circuit is closed.
- Brake pressure is detected.
- Ready-to-drive cockpit toggle switch is activated.

Once the conditions are satisfied, the VCU enables the H300 inverter through the CANopen CiA 402 interface.

The ready-to-drive sequence prevents unintended vehicle movement during startup.

---

## Vehicle Control Unit Interaction

The MoTeC M150 VCU controls vehicle operation and inverter operation through the CANopen CiA 402 interface.

The VCU:

- Controls inverter operational states.
- Sends torque commands.
- Monitors vehicle safety inputs.
- Enables the inverter when ready-to-drive conditions are satisfied.

The VCU cannot bypass the hardware shutdown circuit.