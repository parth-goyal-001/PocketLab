# PocketLab

**Intelligent Embedded Hardware Diagnostic Platform**

PocketLab is a diagnostic tool that finds why a student's embedded
project is not working, and explains the fix in simple words.

## The Problem

Today, writing code is not the hard part. Any student can generate
code with AI tools and compile it successfully. The real problem
starts after that:

- The code compiles, but the project does not work
- The sensor gives no output, or wrong output
- The student does not know whether the fault is in the code,
  the wiring, the sensor, or the board

Existing tools (logic analyzers, oscilloscopes, Bus Pirate) only
show raw signals. They assume the user already knows electronics
deeply. A student does not need more data. A student needs an
answer: **what is wrong, and how do I fix it?**

> Other tools say: "Take the tool, learn it yourself."
> PocketLab says: "Take the tool, I will guide you."

## The Idea

The student does not remove any sensor or change their project.
Their project stays exactly as it is, connected to their own
ESP32 board.

PocketLab connects **alongside** the project, in parallel:

Student ESP32 SDA (GPIO21) ──┬── Sensor SDA
                             └── PocketLab SDA

Student ESP32 SCL (GPIO22) ──┬── Sensor SCL
                             └── PocketLab SCL

Student ESP32 GND ───────────┬── Sensor GND
                             └── PocketLab GND

Both boards connect to the laptop over USB. PocketLab does not
disturb the project. It only **listens** to the communication
between the student's board and their sensors, like a third
person silently listening to a conversation.

## How Diagnosis Works

1. The student tells PocketLab what they connected
   (for example: "AMG8833 sensor on SDA=21, SCL=22")
2. PocketLab listens to the actual signals on the wires
3. PocketLab compares what **should** happen with what
   **is actually** happening
4. The result is explained in simple words, with the exact
   correction step

### Example Diagnoses

| What PocketLab observes | What it tells the student |
|---|---|
| No communication at all | Your code is not reaching the sensor. Check your pins in code. |
| Board is calling, sensor not replying (NACK) | Sensor is not responding. Check SDA/SCL wiring and power. |
| Communication is correct, data is incorrect | Hardware is fine. The bug is in your code logic. |
| Data line stuck LOW | Sensor has hung. Restart your board. |
| Wrong device address found | A different sensor is connected than the one you selected. |

The biggest value: PocketLab tells the student **which side**
the fault is on, code side or hardware side, in the first minute.
Students normally waste hours searching the wrong side.

## System Architecture

PocketLab has three parts:

1. **Hardware (ESP32)**: Connects to the student's project in
   parallel. Listens to signals. Includes protection so a wrong
   connection does not damage either board.
2. **Firmware**: Captures bus activity and sends reports to
   the PC. It only observes and reports, it does not decide.
3. **PC Application**: The brain. Holds the sensor database,
   runs diagnosis rules, compares expected vs actual behaviour,
   and guides the student step by step. A chatbot layer will
   explain results in simple language.

The ESP32 is the ears. The PC application is the brain.

## Scope

### Phase 1 (Current MVP): I2C Diagnosis
- Passive listening (sniffing) of I2C communication
- Detection of: no communication, NACK, wrong address,
  stuck bus, correct communication
- Guided correction instructions in simple words

### Future Phases
- UART communication diagnosis
- GPIO and PWM signal checking
- Frequency measurement
- Active scan mode (PocketLab becomes master when the
  student's board is off)
- Chatbot guidance layer
- Custom PCB with protection circuits

## What PocketLab Is Not

- Not a replacement for an oscilloscope or logic analyzer
- Not a code generator. Code generation already exists.
  PocketLab verifies the **physical reality** that code
  generators cannot see: wires, signals, and sensors.

## Engineering Rules

- No random component selection
- No PCB before schematic validation
- No accuracy claims without measurement
- Never apply 5V directly to ESP32 GPIO
- Verify datasheets before design decisions
- Test before expanding features

## Project Status

Phase 1: System engineering and I2C diagnosis prototype.
ESP32-to-PC communication pipeline is working (live sensor
data plotted in the PC application as proof of pipeline).

## Repository Structure

- `docs/` — charter, requirements, architecture, decisions
- `firmware/` — ESP32 firmware (PlatformIO)
- `pc/` — PC application
- `hardware/` — board details and component lists
- `tests/` — test plans and results