# I-002 — Fixed-Wing VTOL Avionics Board Characterization

**Status:** In progress — initial visual inspection and interface inventory  
**Project type:** Independent personal engineering project

## Project overview

I am documenting the interfaces and verification process for a flight controller identified by its owner as intended for a fixed-wing VTOL UAV, together with its GPS/CAN module and related development hardware. The goal is to establish a traceable hardware inventory, identify connector functions, verify pinouts and power requirements, and build a safe, repeatable bench-test record before integration.

This page distinguishes visible observations from verified facts. It will be updated as evidence is collected. It does not describe work performed for AirQ or a deployed aircraft.

## Hardware currently identified

| Item | Initial identification | Evidence/status |
|---|---|---|
| Flight controller | Fixed-wing VTOL controller, as identified by the owner | Exact manufacturer and board model remain unconfirmed |
| Main MCU | Marking appears to read `STM32F427VIT6` | Read from a close-up photo; not independently verified |
| PCB revision | Silkscreen appears to read `V0.2.2` | Read from a board photo |
| GPS module | External module with a cable label identifying CAN and 5 V power | Exact model and individual wire-to-pin mapping remain unconfirmed |
| Sensor breakout | HW-413A board marked `BME/BMP280`, with VIN, GND, SCL and SDA labels | Exact sensor variant and safe VIN range remain unconfirmed |
| Development board | STM32F103C8T6 board | Board marking visible in supplied photo |
| Programmer/debugger | ST-LINK V2 | Label visible in supplied photo |
| Test/workshop tools | Hand tools, digital multimeter and soldering tools | Confirmed available by owner |

## Initial board observations

The flight-controller photos show connector labels including `RADIO`, `UART`, `GPS`, `CAN`, `I2C`, `MAG`, `ADC`, `5VOUT` and `CH` outputs. These labels are useful clues, but they do not establish the pin order, signal voltage, power direction, firmware assignment or electrical limits of a connector.

The GPS module cable tag states “White green: CAN” and “Red black: 5V power.” The tag does not by itself establish CAN-H/CAN-L assignment or the complete connector pinout.

## Items requiring verification

- Flight-controller manufacturer, exact model and compatible firmware target
- Connector orientation and pin numbering for each relevant port
- Power input location, input voltage range and 5 V rail source/current limit
- GPS module model, protocol, CAN-H/CAN-L wiring and required configuration
- Channel/output assignments for the fixed-wing VTOL configuration
- Sensor breakout chip identity, interface mode and safe supply voltage
- Hardware condition and functional status

## Work plan

1. Record board markings, connector labels, photographs and hardware condition.
2. Create a connector register with pin numbering, evidence source and verification status.
3. Use unpowered inspection and appropriate multimeter checks only after confirming the test points and procedure.
4. Verify power requirements and interface compatibility from reliable documentation or controlled measurements.
5. When suitable current-limited bench equipment is available, plan staged power-up and record voltage/current observations.
6. Verify the GPS/CAN and sensor interfaces with a documented test setup.
7. Record firmware, parameters, test results, defects and corrective actions.
8. Produce clear interface notes, a wiring record and an acceptance-test checklist based on verified results.

## Safety and evidence rules

- No power connection is made based only on wire color, connector fit or an assumed pinout.
- Continuity or resistance measurements are performed only on fully unpowered equipment.
- Unknown connections are recorded as **unverified** until supporting evidence is available.
- Bench testing will use an appropriate controlled supply and a documented setup once the board's power input is confirmed.
- Any future motor or actuator bench test will be mechanically secured and isolated from propellers.
- This repository will contain only project-owned material and will not include client-confidential data or restricted documents.

## Relevance to R&D avionics work

This project develops and documents practical work relevant to prototype integration: hardware identification, connector and pinout records, interface verification, firmware/configuration records, staged bench testing and technical documentation. The repository reports only work actually completed and evidence actually collected.

## Change log

| Date | Update |
|---|---|
| 2026-12-12 | Added initial hardware inventory and visual observations; electrical pinouts and functional status remain unverified. |
