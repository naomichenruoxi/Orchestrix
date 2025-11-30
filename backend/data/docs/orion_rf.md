# ORION – RF & Connectivity

## Overview

- Primary radio: 2.4 GHz BLE-based audio link.
- Target range: 10–12 meters line-of-sight.
- Latency budget: tightly constrained by audio link requirements.

## Antenna

- Earbuds:
  - Internal PCB or FPC antenna.
  - Strong coupling with mechanical design and user ear geometry.
- Charging case:
  - Secondary radio used for pairing / case communication.

## Key RF Risks

- Detuning in ear canal (see R-002).
- Coexistence with Wi-Fi in 2.4 GHz band.
- Impact of metal trim or decorative elements on radiation pattern.

## RF Test Focus

- Over-the-air (OTA) performance with realistic ear phantom.
- Packet error rate vs. distance and interference.
- Robustness in “crowded spectrum” lab tests.
