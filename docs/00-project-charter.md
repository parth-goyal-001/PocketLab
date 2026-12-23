# POCKETLAB
## Project Charter — Version 0.1

**Project:** Intelligent Embedded Hardware Diagnostic Platform

**Objective:** Develop a modular diagnostic platform capable of testing supported embedded development boards, identifying communication and basic electrical failures, and generating diagnostic reports.

### Initial Scope
- UART communication testing
- I²C device detection and validation
- GPIO testing
- Basic voltage and current monitoring
- Diagnostic error classification
- Desktop-based reporting

### Proposed Technology
- ESP32-S3
- Embedded C
- FreeRTOS
- Python
- KiCad
- Git and GitHub

### Initial Target Board
Arduino Uno

### Development Approach
Requirements-driven development with iterative prototyping and continuous version control.

### Success Criteria
1. Successfully communicate with supported target boards.
2. Execute automated diagnostic tests.
3. Detect and classify predefined faults.
4. Generate understandable diagnostic reports.
5. Demonstrate reliable and repeatable results.

### Project Constraints
- Limited initial hardware budget.
- Three hours of daily development.
- Hardware safety and electrical compatibility are mandatory.
- Features must be validated before being declared complete.

**Document Status:** Draft  
**Version:** 0.1
> Note: ESP32-S3 selection is proposed and pending hardware verification.