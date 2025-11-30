# ORION – Firmware & System Integration

## Firmware Responsibilities

- BLE link management
- Audio codec / streaming
- ANC processing pipeline control
- Touch / button inputs
- Battery and charging state machine

## Firmware Milestones

- EVT:
  - Bring-up build with basic audio and connectivity.
  - Logging support for RF and battery issues.

- DVT:
  - Feature-complete build.
  - Power optimizations.
  - Full ANC tuning hooks.

## Dependencies

- RF: stable RF control APIs and diagnostics.
- Audio: integration with DSP pipeline.
- ME: final industrial design affects acoustic tuning and ANC calibration.
