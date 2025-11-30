# ORION – Battery & Power Architecture

## Earbud Batteries

- Nominal voltage: 3.8 V
- Capacity: 55 mAh (target)
- Chemistry: Li-ion polymer
- Key constraints:
  - Must support 6+ hours playback at 50% volume with ANC enabled.
  - Max charge time: 1.5 hours from fully depleted.

## Charging Case Battery

- Nominal voltage: 3.7 V
- Capacity: 500–600 mAh (TBD)
- Supports:
  - At least 3 full charges of both earbuds.
  - USB-C input and optional wireless charging.

## Power Management IC

- Oversees charging, protection, and system power rails.
- Integrated fuel gauge used for UI battery indicators.

## Known Issues / Watchpoints

- Early samples show slight mismatch between cell internal resistance.
- We must ensure no over-stress on earbuds under fast charge conditions.
