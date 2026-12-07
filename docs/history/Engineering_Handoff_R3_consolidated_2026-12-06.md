# BoxTurtle V1 Airtightness Retrofit
## Engineering handoff, conversation summary, decisions and next steps
**Status date:** December 6, 2026 (Pacific time)  
**Current baseline:** R2 prep-switch hood and R3 supplemental seals  
**Maturity:** CAD prototypes; powered-off fit checks only. No physical validation or verified airtightness improvement from the new parts.

## 1. Executive summary

The project is a targeted retrofit of an existing four-lane BoxTurtle V1 with LDO injection-molded trays and the official gasketed enclosure. The objective is to minimize moisture ingress and maintain dry filament, ideally reaching passive 5–10% relative humidity (RH) at a defined temperature with regenerated molecular sieves, without replacing the original feeding mechanism or undertaking a major enclosure redesign.

Initial humidity experiments showed a real increase in estimated airborne moisture without desiccant, but also demonstrated that cooling accounts for much of the rise in RH. The active drying experiment reached 13% RH at 18.4°C after cooldown; the next morning's 20% RH at 12.6°C represented only a small change in estimated absolute humidity. Neither experiment measures an actual leak rate or proves airtightness.

The design effort moved from identifying the prep-switch swing-arm opening to a CAD-derived, stepped, non-contact sealing hood. R2 uses two independent extrusion-mounted brackets and contour-matched TPU gasket pieces; R3 adds removable extrusion-slot fit coupons and caps for unused filament lanes. The original V1 CAD is the authoritative reference, not V1.1. Actual LDO molded tray underside details, full mechanical travel, hardware fit, seal compression and electronics clearance remain outstanding.

**Resume from R2 + R3, not from R0/R1.** Preserve the earlier studies as engineering history. The highest-priority work is verifying a single-lane physical fit, resolving the gasket transitions and demonstrating repeatable moisture-ingress reduction. Other CAD development can proceed in parallel where reference geometry is sufficient.

## 2. Hardware and design requirements

| Item | Known state / requirement |
|---|---|
| Feeder | BoxTurtle V1, four lanes, LDO injection-molded trays (not V1.1) |
| Enclosure | Official BoxTurtle enclosure with rubber panel seals |
| Existing sealing | HVAC foil tape over many tray-to-tray and tray-to-extrusion seams |
| Dryer | One Polymaker PolyDryer attached to two of six top ports during experiment; remaining four taped |
| Desiccant | 249 g of 3A molecular sieves; user reported regenerating at 220°C in air fryer; duration and cooldown unknown |
| Sensor | TP49 hygrometer; limited low-RH measurement capability; exact accuracy/calibration not established |
| Environment | Ambient RH reported around 60%; large day/night temperature changes |
| Filament | ABS was drying separately in SUNLU S2 at 70°C for over 24 hours; enclosure empty during experiments |
| Fabrication | User has calipers and multi-nozzle toolchanger; can print rigid ABS and flexible TPU |

### Design decisions to retain

- Keep the original respoolers, extruders, prep switches, trays, roller and filament path alignment. No drilling or structural redesign unless later explicitly justified.
- Seal the chamber boundary, not the whole electronics bay. Keep motors, AFC electronics, fans and wiring ventilated and accessible.
- Prefer a stationary non-contact cover around the prep-switch opening rather than a boot or lip that rubs on the moving trigger and changes its return force.
- Mount the hood independently of the prep-switch retaining screw. Use existing frame interfaces where possible.
- Keep gaskets removable and separately printable until real fit, compression and serviceability are proven. Develop mechanically interlocked ABS/TPU co-prints later; do not assume chemical adhesion between materials.
- Do not raise the respooler or extruder mounting plane with a gasket that changes filament alignment. Only address proven communicating air paths.
- Keep all factory PolyDryer intake, outlet and moisture exhaust paths unobstructed. Do not endorse the taped dryer housing for powered use; its thermal/airflow safety was not established. Remove improvised housing tape before powered dryer operation and use manufacturer-approved regeneration equipment and instructions for desiccant.
- Store already-dried filament. No need to add lower dryer ports as part of this retrofit.

## 3. Conversation and decision history

| Stage | Observation or decision | Result |
|---|---|---|
| Initial assessment | User wanted lower passive humidity despite existing panel gaskets and taped tray seams. | Focus on individual penetrations instead of replacing the enclosure. |
| No-desiccant experiment | RH rose while the enclosure cooled; absolute humidity also increased. | Need simultaneous temperature/RH measurements and controlled A/B tests. |
| Active drying | One PolyDryer plus sieves, empty chamber; cooled overnight without opening. | Better moisture baseline observed, but sealing effect cannot be isolated from drying and temperature. |
| Leak-path investigation | User identified prep-switch swing-arm opening on respooler. | Non-contact sealing hood selected as primary component. |
| Reference acquisition | Interactive manual models are dynamically loaded; extraction not completed. First CAD ZIP was V1.1; second was original V1. | Use supplied V1 STEP and pinned historical GitHub revision. |
| Hardware tray comparison | User stated molded tray shares footprint, rail slots and heatset boss locations with standard Hardware tray. | Retrieved Hardware STL and compared sampled sections; molded rib geometry still unverified. |
| R0 | U-opening too large for simple flat cover; front extrusion sits at different elevation. | Stepped hood, separate flat gaskets and split wiring grommet. |
| R1 | Existing switch screw explored as anchor. | Superseded due to possible switch loading and uneven compression. |
| R2 | Independently supported hood and contour gaskets. | Current primary prototype; motion and stationary interference checked only on selected CAD parts. |
| R3 | Extruder and retainer bores appear blind; three respooler-area openings inside nominal hood footprint. | Defer redundant motor gaskets; add slot fit coupons and unused-lane caps. |
| Preservation | Complete local project archive prepared, with partial remote repository upload. | All CAD is in the archive; do not assume remote repository is complete. |

## 4. Humidity experiments (December 5–6, 2026)

All readings below are user-reported unless marked calculated. Absolute humidity (AH) values are approximate vapor densities from the existing `research/humidity_log.csv`. Dates/times are local Pacific. Do not treat the measurements as sensor calibration or direct airflow/leak-rate measurements.

### Test A — Passive empty enclosure, desiccant removed

Before opening/removing sieves: 18.4°C, 17% RH (~2.67 g/m³). After opening, initial condition changed. Dryer ports were plugged/taped; no active drying or filament during the diagnostic test.

| Elapsed | Temperature °C | RH % | Calculated AH g/m³ |
|---|---:|---:|---:|
| 0 min | 18.5 | 24 | 3.79 |
| 5 min | 18.5 | 25 | 3.95 |
| 15 min | 18.8 | 25 | 4.02 |
| 30 min | 17.5 | 31 | 4.61 |
| 60 min | 15.0 | 34 | 4.35 |
| 120 min | 13.4 | 37 | 4.29 |
| 240 min | 13.5 | 42 | 4.90 |

Interpretation: Cooling increased RH, but the approximately 1.1 g/m³ rise in estimated vapor density over four hours is also consistent with net moisture entering/releasing inside the chamber. Possible sources include leakage, material moisture release and permeation; their individual contributions are unknown. No 8- or 24-hour measurements were collected for this test.

### Test B — Active PolyDryer with 249 g sieves, empty chamber

Dryer set to level 3 at approximately 6:25 PM on Dec 5. The user applied perimeter foil tape between the 63- and 88-minute readings and reported leaving all eight side exhaust holes exposed. This was an experimental configuration, not an approved safe operating arrangement. Dryer switched off around 9:39 PM.

| Elapsed | Temperature °C | RH % | Calculated AH g/m³ |
|---|---:|---:|---:|
| 0 min | 13.5 | 42 | 4.90 |
| First check (time unknown) | 14.5 | 37 | 4.59 |
| 15 min | 20.2 | 30 | 5.23 |
| 30 min | 23.0 | 24 | 4.92 |
| 63 min | 25.9 | 22 | 5.31 |
| 88 min | 26.9 | 20 | 5.11 |
| 120 min | 27.8 | 16 | 4.29 |
| 194 min | 30.4 | 16 | 4.95 |

### Test C — Passive cooldown, door not opened

| Local time | Temperature °C | RH % | Calculated AH g/m³ |
|---|---:|---:|---:|
| Dec 5, 11:49 PM | 18.4 | 13 | 2.04 |
| Dec 6, 9:18 AM | 12.6 | 20 | 2.21 |

**Last reported experimental state:** empty chamber, sieves installed, PolyDryer off, no opening after heater shutdown. The 13% → 20% RH rebound is largely explained by cooling. At 18.4°C, the last reading is equivalent to roughly 14.1% RH based on equal vapor density. The 0.17 g/m³ difference is small and not convincing evidence of meaningful ingress given sensor uncertainty. Desiccant can mask leaks. The passive 5–10% target has not been demonstrated. A calibrated low-RH sensor is recommended before claiming single-digit RH performance.

Method used: Magnus saturation vapor pressure approximation, `es = 6.112 * exp(17.62*T/(243.12+T))` hPa; `AH = 216.7 * es * RH/100 / (T+273.15)` g/m³. Equivalent RH at 18.4°C is `100*AH/AH_sat(18.4)`. No verified chamber free volume or concurrent ambient readings; do not compute air changes per hour from this data.

## 5. CAD reference and geometry findings

### Authoritative reference

- Original V1 archive: `Cad(1).zip`, contains `BoxTurtle.step`, ~104 MB uncompressed, STEP AP242, export February 5, 2025. Archived as `upstream/BoxTurtle_V1_Cad.zip`.
- Historical upstream revision: `3ea3410`; archived V1 ZIP was previously verified against Git blob `77758a3700c625d2b1de8652b37f2b2bc28cae6c`.
- V1.1 archive: `Cad.zip`, contains `BT_V1.1_release.step`, ~155 MB uncompressed. Comparison only; do not use it to establish V1 mounting dimensions.
- Hardware tray: `STLs/Option_Parts/trays/w_hw/hw_tray_plain.stl` at the pinned revision, blob `fd7429791b9ff9883f59a05a6ccc38f93a952d97`, 33,562 triangles. The mesh is referenced by link, not duplicated in the archive. For sampled comparisons X was translated by −270 mm.
- Relevant STEP component names include `Tray_No_Hardware`, `E-Spooler v5`, `E-Frame`, `Feed-Trigger_Retainer v2`, `D2F-L_Straight v1`, `Bowden_Inlet`, `motor_mount_x4`, `Respooler_Gears`, `Smol-D2HW v2`, `Hex_Front v2`, and `360mm 2020`.

### Measured reference geometry

| Feature | Result | Limitation |
|---|---|---|
| Tray lane width | 90 mm | Printed V1 references |
| Hardware tray depth | 220 mm, Y=10..230 | Before separate extrusion bars |
| No-Hardware tray depth | 230 mm, Y=5..235 | Integrated rail geometry |
| Main tray underside Z | 56.991 mm | CAD coordinates |
| Front U-opening width | 33.834 mm at Y=228, Z=57.1 | Both sampled printed tray variants |
| Opening depth | ~38.6 mm | R0 CAD measurement |
| Tray/rail underside vertical offset | 13.01 mm | Stepped hood required |
| Lowest swing-arm extent below tray | 15.77 mm | Nominal reference position |
| Underside recesses | Up to ~6 mm | Conformal gasket needed |
| Front skirt clearance | ~0.31 mm nominal | Very tight; measure actual unit |

The sampled Hardware and No-Hardware tray sections match closely near the switch opening. The owner's statement that the LDO tray shares the mounting footprint is a useful design basis; it is **not** independent evidence that every molded rib, pocket or surface matches the printed tray. Do not certify molded-tray seal contact until measured.

## 6. Revision history and component specifications

### R0 — Non-contact prep-switch hood (historical)

ABS body approximately 59 × 64.7 × 35 mm, 1.8 mm walls and 2 mm base; two elevation levels accommodate the front rail. Separate TPU lower and raised rim gaskets plus two grommet halves. Five mesh exports checked, 22 selected stationary components checked against the rigid hood. No secure mounting scheme; flat gasket cannot fill underside recesses. Retain for reference, not preferred installation.

### R1 — Single-anchor mounting study (historical)

2 mm internal tab, 3.6 mm screw clearance, proposed M3×10 replacement screw, 8 mm tool-access hole and removable TPU plug. Avoided tray drilling but relied on the switch retainer screw and could provide uneven gasket compression. Superseded by R2.

### R2 — Preferred primary prototype

- `BT-S01_R2_hood_ABS`: 59 × 64.7 × 41 mm including two external blind bosses; rigid body envelope inherited from R0. Boss pilot Ø4 mm × 5 mm depth is a design assumption; match actual heatset inserts and screws to avoid penetrating chamber or bottoming out.
- `BT-S08_R2_rail_bracket_ABS`: 14 × 15 × 33.5 mm, identical geometry used twice per lane. Centers X=3 and 39 mm; upper screw Y=221. Rail-side slot nominal 4.5 mm wide × 8.5 mm long, ±2 mm adjustment. Nominal shelf-to-boss gap 1.5 mm; 0.5, 1.0, 1.5 mm shim options. No verified fastener length or structural rating.
- Three separately printable TPU contour gasket pieces: left, right, raised front. Lower geometry subtracts actual printed tray solid from gasket blank, with nominal 0.25 mm vertical interference at mating surfaces. TPU deformation is not simulated. The step transitions remain unresolved; attempted bridge geometry was omitted because it collided with reference tray.
- Four split grommet pairs (`BT-S03_R2_wire_*`): 1.2, 1.6, 2.0, 2.4 mm nominal wire bores. Measure actual insulation OD, wire center spacing and exit routing before selecting. CAD wire terminates short of seal, so routing is not validated.

**Recorded computational validation:** 16 valid single solids; 16 watertight, consistently wound STL meshes; 72 zero-volume overlap checks (hood and two brackets against 24 selected reference components). Trigger sampled at −10° to +10° in 2° increments; minimum computed rigid-hood distance 1.5098 mm. This is an assumed travel range, not the mechanism's verified full stroke. No complete four-lane, hardware, PCB or installation-path check. No actual gasket continuity, strength or thermal qualification.

### R3 — Supplemental components (use with R2)

**BT-S05 — Extrusion slot coupons:** 12 mm length with removal tab, derived from exact sampled V1 2020 upper T-slot cavity. Loose version uses four 0.15 mm shifted rail cuts; nominal matches reference cavity (11.5 mm max width, 6.4 mm insertion depth); compression unions nominal with 2.5% transverse scaling. Loose and nominal have zero CAD rail overlap; compression intentionally overlaps 31.54 mm³. The plugs do not seal the central extrusion bore. Enclosure extrusion profile, insertion, retention and actual leak paths unverified. Only use on confirmed communicating slots.

**BT-S09 — Unused-lane caps:** closed-end TPU caps fit over the outside of inactive filament entry tips or bare tubing. CAD tip maximum OD 8 mm. Three feeder-tip IDs: 7.8, 8.0, 8.2 mm (11.2 mm OD × 8 mm high, 6 mm cavity). Three PTFE IDs: 3.8, 4.0, 4.2 mm (7.6 mm OD × 12 mm high, 10 mm cavity). Closed end 2 mm. Start with largest size; smaller variants may interfere intentionally. Remove caps before using lanes. Not intended for a moving filament path.

**BT-S02/S04 investigation:** six cylindrical centerline probes from Z=56.8 to 66.1 mm showed ~2 mm solid material at both extruder mounting bores and the switch retainer bore; three respooler mount-area probes showed no material. The through-opening centerlines fall within nominal R2 hood plan bounds, which does not prove a continuous sealed enclosure. Verify on actual molded tray. Defer separate extruder seals unless through-open bores are found, and defer a respooler seam seal until residual leakage outside hood is demonstrated.

**Recorded R3 validation:** nine valid single solids and nine watertight, consistently wound meshes. No physical elasticity, retention, leak or full-machine checks.

## 7. Workstream status and tentative BOM

| ID | Component | Status / decision |
|---|---|---|
| BT-S01 | Prep-switch hood and rim gaskets | R2 modeled; physical fit, transitions and compression pending |
| BT-S02 | Respooler-to-tray stationary seal | Deferred unless hood leaves a confirmed leakage path |
| BT-S03 | Split wiring seals | Four R2 sizes modeled; wire dimensions/routing pending |
| BT-S04 | Extruder penetrations | Printed tray blind bores identified; verify molded tray; avoid motor cover |
| BT-S05 | Extrusion slot seals | R3 fit coupons; identify actual communicating channels |
| BT-S06 | PolyDryer duct gaskets | Not modeled; reference CAD and measured interface required |
| BT-S07 | Door corner seals | Not modeled; inspect actual gasket junctions |
| BT-S08 | Independent brackets and shims | R2 modeled; fasteners, fit and retention unverified |
| BT-S09 | Unused lane caps | R3 six variants; physical fit and leak benefit unverified |
| — | Mechanically interlocked ABS/TPU | Pending after modular fit confirmed |
| — | Complete four-lane CAD/physical validation | Pending |

### First fit and four-lane planning quantities

| Item | One lane | Four lanes |
|---|---:|---:|
| R2 ABS hood | 1 | 4 |
| R2 ABS brackets | 2 | 8 |
| R2 contour TPU left/right/front | 1 each | 4 each |
| Matched split wire grommet | 1 pair | 4 pairs |
| M4 screw and compatible roll-in T-nut | 2 each | 8 each |
| M3 screw and heatset insert | 2 each | 8 each |
| Adjustment shims | As needed | As needed |
| R3 unused-lane cap | Up to 1 | Up to 4 inactive lanes |
| R3 rail plugs | Only confirmed slots | TBD |

This is a planning list, not a final hardware purchase list. Verify actual rail slot, screw lengths, boss insert compatibility and clearance before buying or printing all four lanes.

## 8. Prioritized next steps

### P0 — Verify reference compatibility and establish the physical fit gate

1. Inspect the actual molded tray underside at one lane. Photograph or dimension the front opening, ribs/pockets, height offset to the extrusion, and the available stationary gasket contact surfaces. Compare to the extracted V1 reference. Confirm the blind/through-hole findings using the actual tray.
2. Measure full trigger travel including both mechanical extremes, switch engagement and return, skirt clearance, wire OD/spacing/routing, available mounting slot positions and AFC board/wiring/fan clearance. Use the actual assembled hardware, not just nominal CAD. Record the measurements with their reference surfaces and uncertainty.
3. Print one R2 ABS hood and two brackets for a powered-off, unplugged fit check. Inspect parts individually before assembly. Nominal starting print settings: 0.2 mm layers, 4–5 walls, supports as required beneath the hood floor/bosses; optimize bracket orientation for the L-joint. Do not install permanently or power up with an unvalidated prototype.
4. Fit the separate TPU gasket pieces and appropriate grommet, checking for continuous contact with paper-strip or removable transfer-mark tests. Do not force a misfit with shims. Verify the fastening stack, screw engagement, insert depth, retention, anti-rotation, installation path and clearance from all original components. Confirm motion and return without filament or power.

**Acceptance gate:** molded geometry established, secure mounting with no interference, actual full trigger travel retained, sufficient skirt/PCB/wiring clearance, cooling unobstructed, and no pressure on switch/roller mechanism. If the fit fails, revise the CAD and repeat the powered-off checks. Do not progress to operation simply because the meshes are watertight.

### P1 — Resolve the hood's sealing interfaces and verify simple leakage paths

- **Stepped gasket transition:** inspect where the lower tray gasket meets the raised extrusion gasket and where the wire grommet interrupts the lower seal. Develop a continuous compressible contact path using measured geometry. Avoid adding any bridge that intersects the original tray or swing arm. Consider softer TPU or a removable compatible silicone gasket if thick TPU is too stiff. Verify compression and retention physically.
- **Unused-lane caps:** print the largest ID variant first (8.2 mm for the stock tip or 4.2 mm for bare tubing), then nominal/smaller as needed. Check that caps remove readily and do not stress the feeder. Test on unloaded inactive lanes only, and remove before loading.
- **Extrusion paths:** identify whether each channel actually connects the chamber to ambient air. Check the real extrusion profile, including enclosure rails, before installing coupons. Start with the loose version. Do not block necessary fasteners, electronics ventilation or trap a plug in an inaccessible slot. No need to seal a cavity that does not communicate across the chamber boundary.
- Repeat one-variable humidity ingress experiments with heater off and no desiccant, starting with caps, then confirmed rail leakage paths, then a physically validated hood/seal. Retest one lane or one category before multiplying parts across the four lanes.

### P2 — BT-S06 PolyDryer interface gaskets (CAD can proceed in parallel)

Obtain the exact official enclosure duct/adapter CAD and actual PolyDryer mating dimensions. The existing arrangement has one dryer covering two ports; confirm port geometry, allowable sealing surface and compression height, clearances, mating method and required airflow paths. Design individual temperature-appropriate silicone duct gaskets that seal around the intended duct joints, not the dryer housing exhaust. Do not infer dimensions from marketing pictures or replicate perimeter foil taping. Verify the manufacturer's permitted operating configuration and perform fit, retention and thermal/airflow checks before use. No S06 production geometry exists yet.

### P3 — BT-S07 door corner sealing

Inspect the factory panel and door gasket junctions using paper-strip compression tests and visual inspection. Measure actual corner gaps, panel thickness, gasket cross-sections and compression range. If gaps are found, develop small removable TPU or suitable silicone corner pieces that maintain latch engagement and do not distort the door or acrylic. Do not replace working factory seals unnecessarily. Repeat a controlled leak test after each change.

### P4 — Revisit S02/S04 only if indicated by evidence

If the actual molded tray matches the V1 blind-bore findings, no extruder mounting gasket is required for those holes. Do not enclose motors. If a residual stationary respooler-to-tray leak outside the validated hood is identified, develop a local perimeter or recessed gasket without changing mounting height, roller alignment, or gear/filament clearances. Verify with before/after leak tests rather than adding parts by default.

### P5 — Complete four-lane CAD and multi-material refinement

- Reconstruct the four-lane reference assembly using the original V1 CAD. Include all neighboring trays, brackets, hood copies, fasteners, AFC board, representative wiring, front skirt and actual rail geometry. Verify installation/removal access and tolerance stack for all four lanes.
- Check full swept volumes based on measured motion, not only ±10° sample positions. Check possible unintended interactions between neighboring seals, screw heads and cable routing. Record minimum clearances and the conditions under which they occur.
- After separate rigid/flexible fits are confirmed, design mechanical ABS/TPU interlocks (e.g., captive dovetail or through-key features) that preserve the vapor boundary. Retain a separable alternative for serviceability. Test adhesion-independent retention, TPU deformation, gasket compression and print orientation with small coupons before full parts.
- Export editable STEP and individual print STLs, retain the parametric generators, preserve assembly coordinates and write a reproducible validation report. Update the BOM and installation guide with verified dimensions rather than assumptions.

### P6 — Physical functional qualification and final storage validation

After documented P0–P5 checks relevant to the chosen configuration, verify one lane under supervision: switch state, feed, unload, respool, retention and cooling. Remove any inactive-lane cap before operating that lane. Check all four lanes before recommending normal operation. Repeat leakage and storage tests with dried filament and regenerated sieves after the diagnostic tests. Track desiccant mass, temperature, ambient moisture, door openings and RH over at least a repeatable 24-hour interval and longer where practical.

**Final success criteria (proposed, not achieved):** original feeder functionality and cooling preserved; secure removable installation; repeatable reduction in moisture ingress relative to matched baseline; passive 5–10% RH at a documented reference temperature with a capable calibrated sensor and dry filament; clearly documented test conditions, limitations and measured retention duration. If 5–10% is not attainable with the chosen sensor or configuration, report the actual performance and investigate the dominant remaining leakage or measurement limitation rather than claiming success.

## 9. Test protocol for the next experimental session

Use a safe, powered-off, empty, closed chamber for diagnostic testing. No desiccant or active dryer during leakage comparisons. Log inside and outside temperature and RH concurrently. Match starting vapor density, ambient moisture conditions, and door-open duration as closely as possible. Allow stabilization before comparison; avoid relying on RH alone.

| Sequence | Configuration | Purpose |
|---|---|---|
| A | Existing sealed enclosure, no new parts | Repeatable reference baseline |
| B | A + inactive-lane caps | Isolate contribution of unused filament paths |
| C | B + confirmed communicating rail seals | Isolate confirmed extrusion paths |
| D | Prior configuration + physically verified hood/seals | Measure change from prep/respooler boundary |
| E | Verified complete seals + sieves + pre-dried filament | Assess practical storage RH and retention |

For A–D record at 0, 5, 15, 30, 60, 120, 240 minutes, and 8/24 hours if practical. Repeat under similar ambient conditions. Compare AH versus elapsed time and note any differences in temperature, ambient vapor density, material moisture release or permeation. Restore reference condition between runs when feasible. Do not infer a precise air leakage rate from these readings alone. For E restore desiccant and use a suitable low-range calibrated sensor. The proposed tests have not yet been performed.

## 10. Project files and recovery

**Complete project archive:** `BoxTurtle-Airtightness_GitHub_Handoff.zip` (147 files, 74 STEP and 38 STL files including historical/reference exports; ZIP integrity verified during this handoff). SHA-256: `92c65261f603f790047bf925443da4bff7d6511c285c953e6d788d93f40636fa`.

The archive contains the original CAD, extracted reference geometry, source scripts, validation JSONs, previews, prior handoff, research, humidity log and checksum manifest. The file count includes multiple revisions and is not a count of distinct current printable components. Keep the archive as the source for all missing files.

| Path inside archive (`BoxTurtle-Airtightness/`) | Purpose |
|---|---|
| `README.md`, `HANDOFF.md` | Prior overview and handoff (this consolidated handoff supplements them) |
| `docs/CONTEXT.md`, `docs/PARTS.md`, `docs/VALIDATION.md` | Requirements, BOM, regeneration caveats |
| `research/SOURCES.md`, `research/TESTS.md`, `research/humidity_log.csv` | Research provenance and experiment data |
| `revisions/R0/` | Original hood, flat gaskets, reference assembly and generator |
| `revisions/R1/` | Single-anchor study, not preferred for new development |
| `revisions/R2/BT_R2_reference_assembly.step` | Start here for the current primary assembly |
| `revisions/R2/generate_r2.py`, `reference/`, `validation.json` | Editable generation source, extracted reference solids, recorded checks |
| `revisions/R3/generate_r3.py`, `reference/`, `validation.json` | Supplemental part generator and recorded checks |
| `revisions/R3/BT-S05_reference_section.step`, `BT-S09_reference_assembly.step` | Sample rail and feeder-cap fit references |
| `upstream/BoxTurtle_V1_Cad.zip` | Primary original CAD |
| `upstream/BoxTurtle_V1.1_Cad_REFERENCE_ONLY.zip` | Comparison reference only |
| `MANIFEST.sha256` | Integrity manifest for archived files |

The smaller `BoxTurtle_V1_Seal_Project_R3.zip` contains the R2 and R3 packages. Separate revision archives also exist: `BoxTurtle_V1_Seal_Prototype.zip`, `BoxTurtle_V1_Seal_R1.zip`, `BoxTurtle_V1_Seal_R2.zip`, `BoxTurtle_V1_Seal_R3.zip`.

**GitHub:** https://github.com/RyuNinja00/BoxTurtle-Airtightness — last verified remote main commit `99b7947aacf495cdbd299317328798f9142772bf`. At that check 18 files were present (documentation, research, four generator scripts, R3 validation and upstream license). Full binary CAD transfer remained incomplete. Repository was public at last check. No new repository change was made during preparation of this consolidated handoff. Preserve history and upstream notices, and review public release of unfinished engineering files. The archive is the authoritative complete snapshot, not the partial remote copy.

### Working with the geometry

Use STEP for assembly alignment; individual print STLs are translated to their own bounding-box origins. Do not align STLs by origin and assume the assembly fits. Reference solids are partial extracts; R3's `lane_*.step` extruder references use a different local coordinate system (nominal transform X −26.3676 mm, Z +20 mm to R2; verify before applying). Rail coupons are sample geometry, not assigned installation positions. Regenerate in a copy of the revision directory, using CadQuery/OCP, NumPy and trimesh as indicated by the source scripts. Preserve archived exports and reports before modifying them. Review generators for local path dependencies and verify that regenerated output matches the intended revision; this handoff did not rerun CAD calculations.

## 11. Research links and attribution

- Official BoxTurtle: https://github.com/ArmoredTurtle/BoxTurtle
- Pinned V1 tree: https://github.com/ArmoredTurtle/BoxTurtle/tree/3ea3410
- Original V1 CAD ZIP: https://github.com/ArmoredTurtle/BoxTurtle/blob/3ea3410/CAD/Cad.zip
- V1 Hardware tray: https://github.com/ArmoredTurtle/BoxTurtle/blob/3ea3410/STLs/Option_Parts/trays/w_hw/hw_tray_plain.stl
- Official enclosure: https://github.com/ArmoredTurtle/BoxTurtle-Enclosure
- Interactive general assembly: https://armoredturtle.org/manual.html?manual=boxturtle&subManual=general_assembly&step=2
- Interactive respoolers: https://armoredturtle.org/manual.html?manual=boxturtle&subManual=respoolers&step=2
- Offline manuals: https://armoredturtle.org/download.html
- PolyDryer manufacturer: https://polymaker.com/product/polydryer/
- Possible low-RH sensor upgrade (not installed): https://sensirion.com/products/catalog/SHT45
- V1 upstream license: https://github.com/ArmoredTurtle/BoxTurtle/blob/3ea3410/LICENSE.md (GPL v3; included in complete archive). Retain original attribution and license when sharing derived material; review new-material licensing and V1.1 provenance before publishing. These are independent retrofit studies, not official ArmoredTurtle designs.

## 12. Instructions to the next engineer or assistant

Read this handoff and the R2/R3 revision notes and validation JSONs before making changes. Use the actual V1 assembly and reference solids, not guessed dimensions or the V1.1 version. Continue unblocked CAD and documentation work in parallel with the measurement and physical-fit tasks. Do not stop the entire project for an unavailable measurement; flag the blocked part, avoid inventing data, and proceed on independent work. Preserve original resources, use explicit assembly coordinates, record assumptions and source provenance, run CAD and mesh checks, and distinguish computational results from physical qualification. Save source generators, editable STEP, print STLs, BOM, validation results, updated research and the next handoff together. Do not claim successful upload or test completion unless verified.

**Immediate next actions:** open the R2 assembly, inspect actual molded tray and prep arm clearance, print a one-lane powered-off fit kit, refine the gasket transitions, and begin the S06/S07 reference studies. Continue R3 cap/slot testing independently. Do not order four-lane hardware or declare the design ready before the fit gate.

---
Prepared from the conversation, archived project notes, raw humidity log and recorded CAD validation results. The engineering history is preserved; the newly proposed acceptance gates and test sequence are recommendations, not completed work. No new CAD, physical measurements, or remote uploads were performed as part of this document. The software/account setup discussion is intentionally excluded.
