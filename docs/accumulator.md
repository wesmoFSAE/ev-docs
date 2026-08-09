[← Back to System Overview](../README.md)

# Accumulator Overview

The Accumulator is the high-voltage (HV) battery pack providing tractive power to the vehicle. It stores energy in a custom enclosure housing 80 Enepaq VTC6 modules connected in series.

### Key Specifications
* **Configuration:** 80s8p (80 Enepaq 1s8p modules in series, using Murata/Sony VTC6 cells)
* **Voltage Range:** 288 V nominal (336 V max | 240 V min)
* **Energy Capacity:** 6.9 kWh
* **Current Limit:** 240 A continuous discharge

### System Safety & Telemetry
* **BMS Integration:** Monitored continuously by an Orion BMS 2 (via custom temperature PCBs). If cell voltages or temperatures breach safety thresholds, the BMS opens the hardware shutdown circuit to drop the contactors and isolate high voltage.
* **CAN Communication:** Broadcasts real-time State of Charge (SOC), maximum discharge current limits, and cell thermal data to the VCU over the CAN bus.

![2026 Accumulator Diagram](./images/accumulator.svg)