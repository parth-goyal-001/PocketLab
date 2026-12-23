# ADR-0001: Hybrid Operating Architecture

**Status:** Proposed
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

Proposed: Option C, Hybrid architecture.

This decision is not approved yet. Approval depends on:
1. Verifying the available ESP32 board variant
2. Costing the display, input and battery hardware
3. Confirming the firmware can stay modular

## Consequences

- Firmware must separate test logic from display logic
- The same test must run in both modes
- PC reporting must not be required for basic tests