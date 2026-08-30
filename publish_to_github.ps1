<#
Helper to initialize git, create initial commit, add remote and push.

Usage (run from project root):
  powershell -NoProfile -ExecutionPolicy Bypass -File publish_to_github.ps1

By default this will attempt to set the remote to the repository URL you provided.
You may need to authenticate (personal access token or SSH key) when pushing.
#>

$remote = 'https://github.com/tinkeridea/Simple-Speech-to-Text-Transcription-Tool.git'

if (-not (Test-Path .git)) {
    git init
}

git add -A
git commit -m "Initial import: Simple Speech-to-Text Transcription Tool" || Write-Host "Nothing to commit"

if (-not (git remote)) {
    git remote add origin $remote
}

Write-Host "To push to GitHub run: git push -u origin main"
Write-Host "If your default branch is 'master' use: git push -u origin master"
