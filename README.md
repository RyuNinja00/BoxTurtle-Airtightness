# BoxTurtle Airtightness — V1 retrofit

**Engineering work in progress (R5 for the LDO moulded tray, 2026-12-12): the hoods are ready to print, but only rim gauges have been printed and fitted so far. Not a production-ready kit.**

> **New in R5:** the [lane trigger hood](revisions/R5/README.md) (BT-H20), one printed box per lane under the trigger area, cut for the LDO moulded tray. Its rim seals on flat tray underside: on the outer pocket walls, and on the cross-rib with a jog around the three tray holes. A front tongue closes the slot toward the rail, and two M3x20 go into the tray's own heat-set inserts. Split TPU grommets seal the PTFE tube and the switch/LED leads, and the gaskets are 3×3 and 3×1 mm EPDM strip. In the CAD leak trace all four lanes are sealed at 0° and 7°. The owner's gauge prints confirmed the insert positions and flat walls; the hoods themselves are untested.
>
> **New (2026-12-14): [D1 desiccant cartridges](revisions/D1/README.md)**, four meshed bead cartridges that hang from the rear top extrusion, clear of the spools. CAD only; print kit in [`print/4_desiccant/`](print/4_desiccant/README.md).
>
> **Printing it:** the [print kit](print/README.md) has every printable STL sorted by step and material, plus a picture guide to what to print and how the parts go together.

> **R4:** the [trigger-arm channel seal](revisions/R4/README.md). A drop-in saddle blade (BT-S10: chamfered, no disassembly or adhesive, 0.4 / 0.6 mm clearance variants) plus putty in the wire slot cuts the modelled bay-to-chamber opening per lane from 139–170 mm² to about 55–90 mm².

> **Read the [2026-12-06 review](docs/REVIEW-2026-12-06.md) first.** The R2 hood as modelled has no pass-through for the lane PTFE tube and is on hold. The plan now starts with measurement and the desiccant side, then leak localisation, and designs seals only for proven paths.

Independent retrofit for a four-lane BoxTurtle V1 with LDO injection-molded trays and official enclosure. Preserve factory feeding, switch action, respooling, wiring and cooling while reducing moisture ingress. Goal: sustained 5–10% RH at comparable room temperature, using molecular sieves and no continuous heating. Not yet achieved or guaranteed.

## Start here
- [Handoff and next actions](HANDOFF.md)
- [Independent review and revised direction (2026-12-06)](docs/REVIEW-2026-12-06.md)
- [Analysis scripts](analysis/)
- [Project context and design history](docs/CONTEXT.md)
- [Current parts / BOM](docs/PARTS.md)
- [Research, upstream sources and CAD provenance](research/SOURCES.md)
- [Test protocol and humidity measurements](research/TESTS.md) and [raw CSV](research/humidity_log.csv)
- [Validation and reproducibility](docs/VALIDATION.md)
- [Repository notes](docs/GITHUB.md)

## Current design
Current direction is **R5** (BT-H20 hood, gauge first), with **R4** (BT-S10 blade + wire-slot putty) as the no-disassembly fallback. Both are ready for a one-lane, powered-off fit print. R2 is on hold pending the review findings; R3 coupons remain fit gauges. R2 contains the hood, two rail brackets per lane, conformal gaskets and split wire seals; R3 adds T-slot plug and unused-lane cap fit coupons and penetration analysis. R0/R1 are superseded history, not recommended for operation.

| Revision | Folder | Role |
|---|---|---|
| R0 | [revisions/R0](revisions/R0/README.md) | Stepped hood, reference section, initial gaskets |
| R1 | [revisions/R1](revisions/R1/README.md) | Single-anchor mounting study, superseded |
| R2 | [revisions/R2](revisions/R2/README.md) | Independently mounted hood and conformal seals |
| R3 | [revisions/R3](revisions/R3/README.md) | Rail plugs, lane caps, penetration investigation |
| R4 | [revisions/R4](revisions/R4/README.md) | Trigger-arm channel seal BT-S10 + wire-slot putty; voxel min-cut analysis pipeline |
| R5 | [revisions/R5](revisions/R5/README.md) | Lane trigger hood BT-H20 + rim gauge BT-H20G; tray-following rim, PTFE/lead ports, leak trace |
| D1 | [revisions/D1](revisions/D1/README.md) | Meshed desiccant cartridges BT-D01 on rails BT-D02 under the rear top extrusion, refill cap BT-D03; checked against the enclosure STEP |

![R2 actual CAD preview](revisions/R2/CAD_preview.png)

Open the R2 reference STEP assembly in Fusion 360, not the separately translated print STLs, to inspect alignment. Each revision retains original source, geometry, reference solids (where available), notes and validation reports. Upstream CAD archives are bundled for offline continuity. V1.1 is a comparison-only archive; do not substitute its dimensions.

Upstream attribution and GPL-3.0 license text: [research/SOURCES.md](research/SOURCES.md). No affiliation or endorsement claimed. Local project material should be reviewed before public release. No photographs of the owner's workspace are included.
