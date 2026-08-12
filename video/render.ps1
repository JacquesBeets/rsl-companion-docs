<#
.SYNOPSIS
    Renders the narration scripts to per-section MP3 + SRT using edge-tts.

.DESCRIPTION
    Reads every .txt in .\narration\, strips the '#' cue lines, and renders the
    remaining prose to audio. One file in, one MP3 + one SRT out — so tweaking a
    single section only costs one re-render, not the whole video.

    The SRT is the useful bit: import it alongside the audio and your editor
    shows you exactly where each sentence lands, which makes syncing the screen
    recording to the voice a matter of dragging clips to marks.

.EXAMPLE
    .\render.ps1
    .\render.ps1 -Voice en-ZA-LukeNeural -Rate "-8%"
    .\render.ps1 -Only 06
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

if (-not (Get-Command edge-tts -ErrorAction SilentlyContinue)) {
    throw "edge-tts not found. Install it with:  pip install edge-tts"
}

$narrationDir = Join-Path $PSScriptRoot 'narration'
if (-not (Test-Path $narrationDir)) { throw "No narration folder at $narrationDir" }

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$files = Get-ChildItem -Path $narrationDir -Filter *.txt | Sort-Object Name
if ($Only) { $files = $files | Where-Object { $_.Name -like "$Only*" } }
if (-not $files) { throw "No narration files matched." }

$totalWords = 0

foreach ($f in $files) {
    $stem = [IO.Path]::GetFileNameWithoutExtension($f.Name)

    # Strip cue lines (# ...) and blank-collapse; what's left is spoken.
    $prose = (Get-Content $f.FullName |
        Where-Object { $_ -notmatch '^\s*#' } |
        Where-Object { $_.Trim() -ne '' }) -join "`n"

    if (-not $prose) { Write-Warning "$stem : no prose, skipped"; continue }

    $words = ($prose -split '\s+').Count
    $totalWords += $words
    # ~165 wpm at -4% rate, measured against the rendered SRT timings.
    $estSec = [math]::Round($words / 165 * 60)

    $mp3 = Join-Path $OutDir "$stem.mp3"
    $srt = Join-Path $OutDir "$stem.srt"

    # Pass text via a temp file: long strings hit command-line length limits and
    # quoting rules differ between shells.
    $tmp = [IO.Path]::GetTempFileName()
    try {
        Set-Content -Path $tmp -Value $prose -Encoding utf8
        & edge-tts --voice $Voice --rate=$Rate --pitch=$Pitch `
                   --file $tmp --write-media $mp3 --write-subtitles $srt 2>&1 | Out-Null
        if ($LASTEXITCODE -ne 0) { throw "edge-tts failed on $stem" }
    }
    finally { Remove-Item $tmp -Force -ErrorAction SilentlyContinue }

    $kb = [math]::Round((Get-Item $mp3).Length / 1KB)
    "{0,-28} {1,5} words  ~{2,3}s  {3,5} KB" -f $stem, $words, $estSec, $kb
}

""
"Voice : $Voice   Rate: $Rate"
"Total : $totalWords words  ~$([math]::Round($totalWords / 155)) minutes"
"Out   : $OutDir"
