# Humidity experiments and future test protocol

Raw readings are in `humidity_log.csv`. Derived absolute humidity values are recomputed consistently using the Magnus saturation vapor pressure approximation: e_s=6.112 exp(17.62 T/(243.12+T)) hPa; AH=216.7 e_s RH/100/(273.15+T) g/m³. Equivalent RH at 18.4 C = AH / saturated AH at 18.4 C * 100. These are approximate vapor-density comparisons, not direct leak rates. Prior chat values were rounded and can differ slightly. No contemporaneous ambient temperatures, verified free volume or sensor calibration. Do not infer enclosure leakage rate or material dryness from RH alone.

Test A: empty, no sieves, dryer ports plugged. Door opening changes initial condition from 17% to 24%. First four hours measured; 8/24 h not collected. Test B: 249 g sieves, PolyDryer level 3, empty enclosure. Sealed perimeter during active run between 63 and 88 minutes. Test C: same configuration, dryer off, no door opening. All data recorded in local Pacific time; exact first check time unknown. Approximate ambient RH 60%, not measured alongside each point. The photos are not included for privacy; raw readings and setup observations preserved.

Future A/B: power off, empty, heater off, no desiccant, equal initial vapor densities, ambient temp/RH logged at each sample. Test one modification at a time; restore baseline where possible. Take t=0 immediately after door closure, 5/15/30/60/120/240 min, 8/24 h where practical. Repeat and compare vapor-density curves at comparable temperature. Internal moisture release and permeation confound leakage; compare with repeated stable conditions. Test desiccant independently in sealed jar with calibrated sensor; weigh before/after manufacturer-approved regeneration. Do not use household food appliance for desiccant. For normal storage restore sieves and use dried filament. Never run a taped or airflow-obstructed heater. For feeder tests remove caps and ensure safety gates in HANDOFF are met.

## Revised protocol (2026-12-06 review)
See `docs/REVIEW-2026-12-06.md` §3–4 and `analysis/humidity_model.py`.

- **Metrics:** report (1) exchange rate k per hour, fitted from a no-desiccant recovery curve, C(t) = C_out − (C_out − C0)·e^(−kt) using absolute humidity inside and outside; and (2) desiccant mass gain in g/day over a closed week of storage. Subtract about 0.2–0.3 g per door opening.
- **Sensors:** use sensors that resolve below 10% RH and log both inside and room conditions. The TP49 is only indicative.
- **Fans:** run each baseline with the BoxTurtle off, then on with bay fans running. Note which one each later test matches.
- **Desiccant:** weigh sieves before and after regeneration (the mass loss is the water removed) and after each storage interval. Use manufacturer-appropriate equipment.
- **Leak localisation:** powered off, slight positive pressure through one dryer port, smoke or incense at seams, door corners, extrusion ends and tray notches from the bay side. Then seal suspects one at a time with removable tape or putty and measure Δk. Only paths that move k get designed parts.
- **Permeation check:** with every gap path temporarily sealed, the remaining k approximates panel and part permeation plus unknown leaks.
- **Sequence:** baseline (off/on), then desiccant improvements, then localisation and temporary seals, then designed parts, then storage validation with dried filament.
- **Flashlight test (from the original chat):** powered off, room dark, bright light in the electronics bay. Look into each tray and around the door and dryer ports, and photograph any light. Run it before the smoke test.
- **Sieve jar test:** about 100 g of sieves in a sealed 500 mL glass jar with one sensor for 12–24 h. If it can't get well below the enclosure reading, the sieves (regeneration or loading) are the limit, not the enclosure.
- **PolyDryer configuration:** record it in every test as running, connected-off, or removed with ports sealed. Compare all three for k.
- **Log fan state:** record whether the bay fans are running. Tests A–C were powered with fans intermittent.
