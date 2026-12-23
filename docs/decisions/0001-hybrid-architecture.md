# ADR-0001: Hybrid Operating Architecture

**Status:** Accepted
**Date:** 2026-12-23

## Context

PocketLab must test embedded boards in two situations:
quick basic checks without a computer, and detailed
diagnostics with reports on a PC.

## Options Considered

### Option A: Standalone Only
- Pros: Portable, works anywhere
- Cons: Small display, hard to read reports,
  extra cost for display, buttons and battery

### Option B: PC Only
- Pros: Cheapest hardware, best reports and logs
- Cons: Useless without a laptop,
  not truly portable

### Option C: Hybrid
- Standalone mode for basic tests
- PC mode for advanced diagnostics and reports
- One modular firmware supporting both
- Pros: Portable and powerful
- Cons: More firmware complexity,
  display and input hardware still needed

## Evaluation

| Criteria | Standalone | PC Only | Hybrid |
| --- | --- | --- | --- |
| Hardware cost | High | Low | Medium |
| Firmware complexity | Medium | Low | High |
| Portability | High | Low | High |
| Report quality | Low | High | High |

## Decision

Accepted: Option C, Hybrid architecture,
implemented PC-first.

- All test logic and reporting will be built and
  verified on PC over serial first
- Standalone display and input will be simulated
  on PC during development
- Display, encoder and battery hardware will be
  purchased only before demonstration,
  at least one week in advance for integration

## Verification done

- Controller board verified: classic ESP32,
  38 pin DevKit, 4MB flash
- Standalone hardware cost estimated at
  Rs 500 to 700 and deferred

## Consequences

- Firmware must separate test logic from display logic
- The same test must run in both modes
- PC reporting must not be required for basic tests