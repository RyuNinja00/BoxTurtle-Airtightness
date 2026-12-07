$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
function Check { if ($LASTEXITCODE -ne 0) { throw "Command failed (exit $LASTEXITCODE)" } }
Get-Command gh, git -ErrorAction Stop | Out-Null
$login = gh api user --jq .login; Check
if ($login -ne 'RyuNinja00') { throw "Wrong GitHub account: $login" }
$repo = 'RyuNinja00/BoxTurtle-Airtightness'
$existing = gh repo view $repo --json nameWithOwner 2>$null
if ($LASTEXITCODE -eq 0) { throw "Repository already exists; refusing to overwrite: $repo" }
if (Test-Path .git) { throw 'Existing Git working tree; use manual instructions to avoid overwriting history.' }
git init -b main; Check
git add .; Check
git commit -m 'Import BoxTurtle V1 airtightness R0-R3 and handoff'; Check
gh repo create $repo --private --source . --remote origin --push; Check
$local = git rev-parse HEAD; Check
$remote = git ls-remote origin refs/heads/main; Check
if (($remote -split '\s+')[0] -ne $local) { throw 'Remote main verification failed' }
Write-Host "Verified $repo main at $local"
