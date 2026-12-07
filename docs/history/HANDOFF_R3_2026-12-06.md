# Engineering handoff — 2026-12-06

## Current state
The original V1 CAD is verified against historical upstream commit 3ea3410. Use R2 for the switch cavity hood and R3 for supplemental coupons. The owner has not reported printing, installing or physically validating any prototype. Do not describe the kit as airtight or production-ready. Keep all prior revisions available for traceability.

## Non-negotiable constraints
V1 (not V1.1), four lanes, LDO injection-molded trays, factory gasketed enclosure, existing respoolers/extruders/switches. No drilling or changed roller/filament alignment. No added trigger friction. Keep electronics cooling unobstructed. No conductive foil near energized circuitry. Keep PolyDryer factory intake/exhaust/ventilation unobstructed; do not tape the dryer housing for powered operation. Dry filament externally before storage. User owns calipers and a multi-material toolchanger; prefer ABS/TPU mechanically interlocked seals after fit verification.

## What has been completed
- R0: V1 U-shaped switch opening (~33.8 x 38.6 mm); stepped hood to front rail, separate gaskets and wire grommet.
- R1: existing switch screw anchor explored, superseded because it can load the switch and provide uneven compression.
- R2: two adjustable lower-front-rail brackets, blind hood bosses, contour gasket pieces, four split-wire sizes, shims. 16 valid single solids and watertight meshes; 72 zero-overlap rigid/reference checks in partial assembly. Minimum sampled trigger clearance 1.5098 mm over assumed ±10 degrees. Not full travel certification.
- R3: nine plug/cap size variants, six tray penetration probes. Extruder and retainer bore centerlines blind with ~2 mm material; three respooler through-opening centerlines inside nominal R2 footprint. Actual seal continuity unproven.

## Next work, ordered
1. Inspect actual molded tray underside and compare its ribs, recesses, bosses and front opening to reference. Measure full trigger stroke, front skirt clearance (CAD nominal only 0.31 mm), wires/spacing, hardware engagement and AFC PCB/wiring/airflow. Confirm access to lower rail T-nuts. No powered prototype test yet.
2. Fit one R2 hood and two brackets with power disconnected. Check complete stroke and return, installation/removal, blind boss insert depth, compression, anti-rotation and actual skirt clearance. Adapt geometry to observed differences. Test gaskets with paper/transfer marks; redesign step transitions and wire seam for continuous contact. Confirm physical retention and cooling before approving any powered test.
3. Repeat one-variable no-desiccant moisture-ingress tests. Try inactive-lane caps first (largest ID first); remove before loading. Test only confirmed communicating extrusion channels and ensure plugs removable. A T-slot alone is not proof of an ambient leak. Use controlled ambient/temperature conditions.
4. BT-S06: obtain enclosure adapter CAD and PolyDryer mating dimensions; design two independent temperature-rated silicone duct gaskets. Do not restrict required air paths or claim safety of perimeter taping. No geometry for S06 yet.
5. BT-S07: inspect door gasket corners using paper-strip test, measure actual compression gaps and design local removable corner seals if warranted. No geometry yet.
6. BT-S02: only add separate respooler seam seal if a residual leak outside hood is proven. BT-S04: only revisit if actual molded bores are through-open; avoid needless motor covers.
7. Make a four-lane assembly in V1 coordinates with real AFC PCB, hardware, wiring and skirt; check neighboring clearance, install path, tolerance stack and full trigger swept envelope. Engineer mechanical ABS/TPU interlocks, compression and print orientation; keep separable gaskets until fit established. Update BOM and validate actual printed components.
8. After documented powered-off checks and secure design, verify switch state, feed/unload and respool on one lane under supervision before four-lane use. Perform repeatable leak/storage tests and track desiccant mass. Goal <10% RH at a defined temperature using a sensor that can measure it accurately.

## Starting files
Open `revisions/R2/BT_R2_reference_assembly.step`. Read R2/R3 README and JSON reports before modifying. Preserve local assembly coordinates and never align parts using individually origin-shifted STLs. R2/R3 source generators and reference inputs are included. See `docs/VALIDATION.md` for regeneration caveats and `research/SOURCES.md` for exact upstream links.

## Latest experimental state
At 09:18 on Dec 6, empty BoxTurtle, no door opening after heater shutdown: 12.6 C, 20% RH (~2.21 g/m³). At 23:49 Dec 5: 18.4 C, 13% RH (~2.04 g/m³). The apparent RH rebound is largely cooling; no convincing net airborne moisture accumulation given sensor uncertainty. Desiccant can mask leaks. It is not an airtightness certification. 249 g 3A sieves, regenerated at 220 C in air fryer; duration and cooling unrecorded. PolyDryer attached/off, perimeter taped, user reports eight side exhaust holes exposed. Taped powered configuration not independently verified. ABS still separate at last confirmed state. Full log in research.
