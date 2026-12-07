# Publish to GitHub

Proposed repository: `RyuNinja00/BoxTurtle-Airtightness`. Private is the recommended default for personal project notes. No remote repository was created or pushed by this packaging task. The GitHub connector could not create repositories. If the name is already taken, do not overwrite it.

Option A (recommended): install Git and GitHub CLI (`gh`), sign in with `gh auth login`, extract this ZIP and open PowerShell inside the `BoxTurtle-Airtightness` folder, then run `powershell -ExecutionPolicy Bypass -File .\publish.ps1`. It verifies the account, refuses an existing repository, commits all files and creates a new private repository with push. It does not force push. Review contents before running.

Option B: create a private empty repository at https://github.com/new, with no README or license initialization. From the extracted folder use Git (not browser upload, which has lower individual size limits):

```sh
git init -b main
git add .
git commit -m "Import BoxTurtle V1 airtightness R0-R3 and handoff"
git remote add origin https://github.com/RyuNinja00/BoxTurtle-Airtightness.git
git push -u origin main
```

Verify `git ls-remote origin refs/heads/main` agrees with `git rev-parse HEAD`; open repo and verify HANDOFF.md, revision geometry and upstream archives. Never force push or add secrets. Git may require you to set user.name/user.email first.
