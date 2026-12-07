# BoxTurtle Airtightness development

## Start each session

- Read README.md, HANDOFF.md, docs/CONTEXT.md, docs/PARTS.md, docs/VALIDATION.md and the relevant revision notes. Review research/SOURCES.md and research/TESTS.md before changing designs or interpreting measurements.
- Inspect the existing CAD, scripts and validation results before creating replacements. Reuse verified geometry and retain original references, upstream attribution, licenses and design history.
- Keep revision-specific geometry, scripts and reports under revisions/. Use docs/ for engineering documentation and the bill of materials, research/ for sources and measurements, and upstream/ for original reference material. Add dedicated directories for shared CAD, printable meshes, automation, tests or validation when they have files to hold. Preserve existing paths and links.

## Engineering and validation

- Target BoxTurtle V1 with LDO injection-molded trays and the official enclosure. Preserve filament alignment, feeding, respooling, switch motion and return, wiring clearance and electronics cooling. Follow HANDOFF.md for physical fit and powered-test gates.
- Prefer editable parametric source and assembly-coordinate STEP exports. Export printable STL files when applicable. Run generators in copies of their revision directories to protect archived geometry and reports.
- Verify mounting interfaces, dimensions, tolerances, retention and service access. Check static interference and sampled or full motion clearance as appropriate. Reimport exports and check solid validity and mesh watertightness.
- Record assumptions, reference provenance, measured dimensions, tool versions, methods and results. Distinguish CAD checks from physical validation. Record missing measurements and continue independent checks. Describe physically untested prototypes as such.

## Working practices

- Use the existing isolated cloud checkout. Download needed public references and install compatible dependencies through the configured access. Investigate errors and continue independent work when an input is missing.
- Update the README, parts list, relevant research and validation records, and HANDOFF.md when a change affects them. Record completed work, limitations and next steps.
- Use GitHub as permanent project storage. Commit source, reports and important binary CAD files. Use a development branch and a pull request for substantial changes. Verify the remote commit and file availability, with checksums for significant transfers. Use Git LFS or a documented release asset if a required file exceeds ordinary Git limits.
- Preserve repository history and unrelated edits. Never force-push or commit credentials. Keep private project information within authorized services.
- Work entirely in the cloud using existing subscriptions and connected accounts. Obtain approval before enabling separately billed services. Request user input when a required file, permission or physical measurement is unavailable.
