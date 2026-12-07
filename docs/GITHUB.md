# Repository notes

The repository exists at https://github.com/RyuNinja00/BoxTurtle-Airtightness and is **public**. The complete handoff archive (`BoxTurtle-Airtightness_GitHub_Handoff.zip`, SHA-256 `92c65261f603f790047bf925443da4bff7d6511c285c953e6d788d93f40636fa`) was imported on 2026-12-06 and matches the repository file for file.

- `publish.ps1` is the original one-time publishing script. It refuses to run against an existing repository and is kept only for history.
- Integrity: `sha256sum -c MANIFEST.sha256` from the repository root checks every tracked file except the manifest itself. Regenerate the manifest when files change.
- Work on a branch and merge by pull request. Never force-push.
- Personal measurements and notes are visible publicly. Make the repository private if that is not intended.
