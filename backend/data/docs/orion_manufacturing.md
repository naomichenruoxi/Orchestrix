# ORION – Manufacturing & Test Strategy

## Factory Test Coverage

- Incoming Quality Control (IQC) on critical components:
  - Batteries
  - PCBA
  - Speaker drivers
  - Microphones

- In-Line Tests:
  - PCBA functional test.
  - Acoustic verification on earbuds.
  - RF connectivity smoke test.

- Final Assembly Tests:
  - End-of-line functional test.
  - Battery / charge verification.
  - Button / touch sensor function.

## Test Infrastructure

- Custom fixtures for:
  - Earbud RF + audio.
  - Case battery + charging.
- Test software to run on factory PCs:
  - Automated logging.
  - Result upload for QA dashboards.

## Risks

- Cycle time constraints on RF + audio tests.
- False failures due to fixture misalignment.
