# ORION – Risk Register (Working)

## R-001: Battery Cell Supplier Yield

- Description: Early pilot data shows yield issues on 55 mAh cells for earbuds.
- Impact: May reduce ramp speed and delay EVT/DVT builds.
- Likelihood: Medium
- Owner: Battery Team
- Mitigation:
  - Qualify second source battery cell supplier.
  - Increase incoming inspection on first two builds.

## R-002: RF Antenna Detuning in Ear Canal

- Description: In-ear measurements show potential detuning when earbuds are inserted deeply.
- Impact: Possible range / connection issues, especially in high-interference environments.
- Likelihood: Medium
- Owner: RF Team
- Mitigation:
  - Iterate antenna geometry for better robustness.
  - Add firmware-side re-transmission strategies.

## R-003: Hinge Fatigue on Charging Case

- Description: Early hinge prototypes show play after 5k open/close cycles.
- Impact: Cosmetic quality concern and potential mechanical failure over product lifetime.
- Likelihood: High
- Owner: Mechanical Team
- Mitigation:
  - Evaluate alternate hinge pin materials.
  - Increase hinge cycle testing at EVT.
