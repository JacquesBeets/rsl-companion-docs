<#
.SYNOPSIS
    Renders the narration scripts to per-section MP3 + SRT.

.DESCRIPTION
    A thin wrapper over render.py, which does the real work. The Python layer
    exists because the edge-tts CLI hardcodes a 48 kbps output format whose
    artifacts are audible on sibilants; render.py asks the service for 96 kbps
    instead. See the comments in render.py for what the endpoint will and won't
    serve.

    One .txt in -> one .mp3 + one .srt out, so tweaking a single section costs
    one re-render rather than the whole video.

.EXAMPLE
    .\render.ps1
    .\render.ps1 -Only 06
    .\render.ps1 -Voice en-ZA-LukeNeural -Rate "-8%"
#>
[CmdletBinding()]
param(
    # Any voice from `edge-tts --list-voices`.
    [string]$Voice = 'en-US-AndrewMultilingualNeural',

    # Slower than default reads better over UI footage. Format: "-8%" / "+5%".
    [string]$Rate = '-4%',

    [string]$Pitch = '+0Hz',

    # Render only sections whose filename starts with this (e.g. "06").
    [string]$Only,

    [string]$OutDir = "$PSScriptRoot\out"
)

$ErrorActionPreference = 'Stop'

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "python not found. Install Python 3, then: pip install edge-tts"
}

python -c "import edge_tts, aiohttp" 2>$null
if ($LASTEXITCODE -ne 0) {
    throw "Missing dependencies. Run:  pip install edge-tts"
}

# Note the '=' form: values like "-4%" start with a hyphen, and argparse would
# otherwise read them as the next flag and fail with "expected one argument".
$argv = @(
    "$PSScriptRoot\render.py"
    "--voice=$Voice"
    "--rate=$Rate"
    "--pitch=$Pitch"
    "--out=$OutDir"
)
if ($Only) { $argv += "--only=$Only" }

& python @argv
exit $LASTEXITCODE
