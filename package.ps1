# Build the submission archives at the repository root:
#   code.zip             from a clean copy of code/
#   chat_transcript.zip  log.txt + agent-trace.zip (Claude Code sessions and claude.ai exports)
# Usage:  .\package.ps1             both archives (close the Claude Code session first)
#         .\package.ps1 -CodeOnly   code.zip only
param([switch]$CodeOnly)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem

$root = $PSScriptRoot
$stage = Join-Path $root 'submission-stage'
$codeStage = Join-Path $stage 'code'
$transcriptStage = Join-Path $stage 'transcript'
$codeZip = Join-Path $root 'code.zip'
$transcriptZip = Join-Path $root 'chat_transcript.zip'
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Get-RelativeName($base, $path) {
    return $path.Substring($base.Length).TrimStart('\', '/').Replace('\', '/')
}

# Copy a tree, skipping files whose relative path matches $exclude.
function Copy-Tree($source, $target, $exclude) {
    foreach ($file in Get-ChildItem -LiteralPath $source -Recurse -File -Force) {
        $name = Get-RelativeName $source $file.FullName
        if ($exclude -and $name -match $exclude) { continue }
        $destination = Join-Path $target $name
        New-Item -ItemType Directory -Force -Path (Split-Path $destination) | Out-Null
        Copy-Item -LiteralPath $file.FullName -Destination $destination
    }
}

# Zip a folder with forward-slash entry names (Compress-Archive writes backslashes).
function New-Zip($folder, $zipPath) {
    if (Test-Path -LiteralPath $zipPath) { Remove-Item -LiteralPath $zipPath -Force }
    $zip = [System.IO.Compression.ZipFile]::Open($zipPath, 'Create')
    try {
        foreach ($file in Get-ChildItem -LiteralPath $folder -Recurse -File -Force | Sort-Object FullName) {
            $name = Get-RelativeName $folder $file.FullName
            [System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, $file.FullName, $name) | Out-Null
        }
    } finally { $zip.Dispose() }
}

# Stop if any staged file contains an API key. The key itself is never printed.
function Test-NoSecrets($folder) {
    $patterns = @('AIza[0-9A-Za-z_\-]{35}', 'sk-ant-[0-9A-Za-z_\-]{20,}')
    $envFile = Join-Path $root 'code\.env'
    if (Test-Path -LiteralPath $envFile) {
        foreach ($line in Get-Content -LiteralPath $envFile) {
            if ($line -match '^\s*\w*(KEY|TOKEN|SECRET)\w*\s*=\s*["'']?([^"''\s]{8,})') {
                $patterns += [regex]::Escape($Matches[2])
            }
        }
    }
    $hits = @()
    foreach ($file in Get-ChildItem -LiteralPath $folder -Recurse -File -Force) {
        $text = [System.IO.File]::ReadAllText($file.FullName)
        foreach ($pattern in $patterns) {
            if ($text -cmatch $pattern) { $hits += Get-RelativeName $folder $file.FullName; break }
        }
    }
    if ($hits) { throw "Possible API key in staged files, nothing packaged:`n$($hits -join "`n")" }
}

# Replace the developer's git e-mail address in the staged transcript copies.
function Hide-Email($folder) {
    $email = git -C $root config user.email
    if (-not $email) { return }
    $count = 0
    foreach ($file in Get-ChildItem -LiteralPath $folder -Recurse -File -Force) {
        if ($file.Extension -notin '.jsonl', '.json', '.txt', '.md', '.html') { continue }
        $text = [System.IO.File]::ReadAllText($file.FullName)
        $found = [regex]::Matches($text, [regex]::Escape($email), 'IgnoreCase').Count
        if ($found) {
            $count += $found
            $clean = [regex]::Replace($text, [regex]::Escape($email), '[redacted-email]', 'IgnoreCase')
            [System.IO.File]::WriteAllText($file.FullName, $clean, $utf8)
        }
    }
    Write-Host "Redacted $count e-mail address occurrence(s) in the staged transcript copies."
}

function Show-Zip($zipPath) {
    $zip = [System.IO.Compression.ZipFile]::OpenRead($zipPath)
    try {
        Write-Host ""
        Write-Host ("== {0}: {1} files, {2:N0} KB ==" -f (Split-Path $zipPath -Leaf), $zip.Entries.Count,
            ((Get-Item -LiteralPath $zipPath).Length / 1KB))
        $zip.Entries | ForEach-Object { Write-Host $_.FullName }
    } finally { $zip.Dispose() }
}

if (Test-Path -LiteralPath $stage) { Remove-Item -LiteralPath $stage -Recurse -Force }

# --- code.zip: the contents of code/ at the root of the archive ---
$exclude = '(^|/)__pycache__/|\.pyc$|(^|/)\.env(\.(?!example$)[^/]*)?$|^output_sample\.csv$|^output_cases\.csv$|^scripts/test_gemini\.py$|\.tmp$'
Copy-Tree (Join-Path $root 'code') $codeStage $exclude
Test-NoSecrets $codeStage
New-Zip $codeStage $codeZip

# --- chat_transcript.zip ---
if (-not $CodeOnly) {
    $log = Join-Path $root 'log.txt'
    if (-not (Test-Path -LiteralPath $log)) { throw "log.txt not found at the repository root." }

    # Claude Code names a project folder after its path, with other characters turned into '-'.
    $projects = Join-Path $env:USERPROFILE '.claude\projects'
    $sessions = Join-Path $projects ($root -replace '[^A-Za-z0-9]', '-')
    if (-not (Test-Path -LiteralPath $sessions)) { throw "No session folder: $sessions" }

    $traceRoot = Join-Path $transcriptStage 'traces\agent-trace'
    $claudeCode = Join-Path $traceRoot 'claude-code'
    $claudeAi = Join-Path $traceRoot 'claude-ai'
    New-Item -ItemType Directory -Force -Path $claudeCode, $claudeAi | Out-Null
    # Session and subagent JSONL files only: memory notes and tool output dumps stay out.
    foreach ($file in Get-ChildItem -LiteralPath $sessions -Recurse -File -Filter *.jsonl) {
        $destination = Join-Path $claudeCode (Get-RelativeName $sessions $file.FullName)
        New-Item -ItemType Directory -Force -Path (Split-Path $destination) | Out-Null
        Copy-Item -LiteralPath $file.FullName -Destination $destination
    }

    $ccExports = Join-Path $root 'agent-trace\claude-code'; if (Test-Path -LiteralPath $ccExports) { Copy-Tree $ccExports $claudeCode $null }

    $exports = Join-Path $root 'agent-trace\claude-ai'
    if (Test-Path -LiteralPath $exports) { Copy-Tree $exports $claudeAi $null }
    if (-not (Get-ChildItem -LiteralPath $claudeAi -Recurse -File)) {
        Write-Warning "No files in agent-trace\claude-ai\; the archive will have no claude.ai exports."
    }

    $outer = Join-Path $transcriptStage 'outer'
    New-Item -ItemType Directory -Force -Path $outer | Out-Null
    Copy-Item -LiteralPath $log -Destination (Join-Path $outer 'log.txt')

    Hide-Email $transcriptStage
    Test-NoSecrets $transcriptStage

    $traceZip = Join-Path $root 'agent-trace.zip'
    New-Zip (Join-Path $transcriptStage 'traces') $traceZip
    Copy-Item -LiteralPath $traceZip -Destination (Join-Path $outer 'agent-trace.zip')
    New-Zip $outer $transcriptZip
}

Show-Zip $codeZip
if (-not $CodeOnly) {
    Show-Zip (Join-Path $root 'agent-trace.zip')
    Show-Zip $transcriptZip
}
