# BoxTurtle Airtightness — V1 retrofit

**Engineering work in progress (R3, 2026-12-06). Powered-off fit checks only for the hood. Not a production-ready kit.**

Independent retrofit for a four-lane BoxTurtle V1 with LDO injection-molded trays and official enclosure. Preserve factory feeding, switch action, respooling, wiring and cooling while reducing moisture ingress. Goal: sustained 5–10% RH at comparable room temperature, using molecular sieves and no continuous heating. Not yet achieved or guaranteed.

> **Upload status:** Documentation is present. The four main generation scripts are present; original CAD, STLs, reference inputs and other files are still pending transfer from the full project archive. Links to those files will not resolve until the full upload is completed.

## Start here
- [Handoff and next actions](HANDOFF.md)
- [Project context and design history](docs/CONTEXT.md)
- [Current parts / BOM](docs/PARTS.md)
- [Research, upstream sources and CAD provenance](research/SOURCES.md)
- [Test protocol and humidity measurements](research/TESTS.md) and [raw CSV](research/humidity_log.csv)
- [Validation and reproducibility](docs/VALIDATION.md)
- [Repository upload instructions](docs/GITHUB.md)

## Current design
Use **R2 + R3** together, not R3 alone. R2 contains the hood, two rail brackets per lane, conformal gaskets and split wire seals; R3 adds T-slot plug and unused-lane cap fit coupons and penetration analysis. R0/R1 are superseded history, not recommended for operation.

| Revision | Folder | Role |
|---|---|---|
| R0 | [revisions/R0](revisions/R0/README.md) | Stepped hood, reference section, initial gaskets |
| R1 | [revisions/R1](revisions/R1/README.md) | Single-anchor mounting study, superseded |
| R2 | [revisions/R2](revisions/R2/README.md) | Independently mounted hood and conformal seals |
| R3 | [revisions/R3](revisions/R3/README.md) | Rail plugs, lane caps, penetration investigation |

![R2 actual CAD preview](revisions/R2/CAD_preview.png)

Open the R2 reference STEP assembly in Fusion 360, not the separately translated print STLs, to inspect alignment. Each revision retains original source, geometry, reference solids (where available), notes and validation reports. Upstream CAD archives are bundled for offline continuity. V1.1 is a comparison-only archive; do not substitute its dimensions.

Upstream attribution and GPL-3.0 license text: [research/SOURCES.md](research/SOURCES.md). No affiliation or endorsement claimed. Local project material should be reviewed before public release. No photographs of the owner's workspace are included.
