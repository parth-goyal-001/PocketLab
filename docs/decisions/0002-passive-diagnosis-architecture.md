# 0002: Passive Diagnosis Architecture

## Status
Accepted

## Context
Students will not remove sensors from their project to test
them one by one. Their project stays connected to their own
board. Code generation is already solved by AI tools; the
unsolved problem is physical: wiring, connections, and whether
the hardware is actually behaving as the code expects.

## Decision
PocketLab connects in parallel with the student's project
(SDA, SCL, GND tapped alongside the sensor) and passively
listens to bus communication. It does not disturb the project.

The student declares what they connected (sensor name, pins).
PocketLab compares expected behaviour with observed signals
and reports which side the fault is on: code, wiring, sensor,
or board, with correction steps in simple words.

Diagnosis logic lives in the PC application. Firmware only
observes and reports. The chatbot is an explanation layer,
not the core product.

## Consequences
- MVP scope is I2C passive diagnosis only
- Firmware must capture I2C traffic without missing events
- PC app needs a sensor database with expected addresses
- Hardware needs input protection, since student projects
  are unknown and may use 5V logic
- Active scan mode is a future fallback, not the main mode