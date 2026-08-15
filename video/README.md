# Walkthrough video kit

Everything needed to produce the RSL Companion walkthrough without recording your
own voice: a narration script per section, and a renderer that turns it into audio.

```
video/
  narration/     one .txt per section — cue lines (#) + the spoken prose
  render.ps1     entry point (thin wrapper)
  render.py      does the work; requests better audio than the CLI can
  out/           generated (gitignored)
```

## Audio quality

The `edge-tts` **CLI hardcodes 48 kbps mono MP3**, and at that bitrate the encoder
can't resolve high frequencies — sibilants smear into an audible hiss. That's why
`render.py` exists: it rewrites the request at the websocket layer to ask for
**96 kbps** instead, which halves the artifacts.

Probed 2026-08-12, only two formats are accepted:

| Format | Result |
| --- | --- |
| `audio-24khz-48kbitrate-mono-mp3` | works — the CLI default |
| `audio-24khz-96kbitrate-mono-mp3` | works — **what we use** |
| 48 kHz variants, 160 kbps, PCM, Opus | all rejected (`NoAudioReceived`) |

So 24 kHz is a hard ceiling: audio bandwidth stops at 12 kHz and the voice will
never sound truly airy. If that ever isn't good enough, the fix is a different
engine — [Kokoro](https://github.com/hexgrad/kokoro) or
[Piper](https://github.com/rhasspy/piper) run locally with no bitrate ceiling —
not more tuning here.

The patch lives in `render.py` rather than in `site-packages` deliberately, so
`pip install -U edge-tts` can't silently drop you back to 48 kbps.

## The workflow

**1. Render the audio first.** Do this before recording anything.

```powershell
pip install edge-tts        # once — brings aiohttp with it
cd video
.\render.ps1
```

You get `out/01-intro.mp3` … `out/13-close.mp3`, plus a `.srt` beside each.

Listen through once. The audio is now the fixed spine of the video — you're going to
record picture to fit it, not the other way round.

**2. Record the screen, section by section.** Open the matching
`narration/NN-*.txt` and follow the `# ON SCREEN:` cues at the top. Play that
section's MP3 in one ear while you record so your pacing lands close to the voice.

Record each section as its own clip. A fluffed take then costs you one section, not
the whole video.

**3. Assemble.** Drop the MP3 on the timeline, drop the clip above it, trim to fit.

The `.srt` is the reason this is quick: import it as a subtitle track and your editor
shows exactly where every sentence starts, so you have visible marks to cut against
instead of scrubbing for them.

## Tools

All free:

| Job | Tool | Note |
| --- | --- | --- |
| Screen recording | [OBS Studio](https://obsproject.com) | `winget install OBSProject.OBSStudio` |
| Editing | [Shotcut](https://shotcut.org) | `winget install Meltytech.Shotcut` — you're only cutting clips over pre-rendered audio, so Resolve's power is wasted weight |
| Voice | `edge-tts` | See below |

### OBS: two things that will waste an evening

Both follow from how this particular app works, and both present as *"OBS records a
black rectangle"* with no error explaining why.

**Run OBS as administrator.** RSL Companion self-elevates and Raid runs elevated, and a
normal-privilege OBS cannot capture an elevated window. Make it permanent: right-click
the shortcut → Properties → Compatibility → *Run this program as an administrator*.

**Set Capture Method to "Windows 10 (1903 and up)".** The dashboard is a WebView2
window, which is Chromium, and the older BitBlt method captures Chromium as black. Same
fix if the Raid window comes up black.

### OBS settings for this video

- **Window Capture, not Display Capture** — your taskbar, notifications and second
  monitor never leak into frame.
- **Base and output resolution 1600×1000**, matching the window size the script assumes
  and the docs screenshots.
- **30 fps.** It's a static UI, not gameplay. Halves the file sizes.
- **Record to MKV, not MP4.** A crash mid-recording leaves an MP4 corrupt and
  unrecoverable; MKV survives. File → *Remux Recordings* converts to MP4 afterwards in
  seconds.
- **Make the cursor obvious** — Settings → Accessibility → Mouse pointer → bump the size
  and give it a colour. On a UI this dense, viewers lose a default pointer constantly.

### What won't work

**Xbox Game Bar** (<kbd>Win</kbd>+<kbd>G</kbd>) is already on Windows and is fine for
the per-feature sections, but it cannot record File Explorer, the desktop, or dialogs —
which rules out section 02, where you need the browser, the download, the SmartScreen
box and the installer.

## Voice

**The chosen narrator is `en-US-AndrewMultilingualNeural`** — warm and authoritative —
at `-4%` rate, slowed slightly because narration over UI footage reads better a touch
under conversational speed. That's the `render.ps1` default; don't change it without
re-rendering every section, since a mid-video voice change is jarring.

```powershell
.\render.ps1                                       # all sections, Andrew
.\render.ps1 -Only 06                              # re-render one section
.\render.ps1 -Voice en-ZA-LukeNeural -Rate "-8%"   # audition an alternative
edge-tts --list-voices                             # all 300+
```

Also auditioned: `en-US-BrianMultilingualNeural` (casual, sincere),
`en-US-EmmaMultilingualNeural` (clear, cheerful), `en-GB-RyanNeural`,
`en-ZA-LukeNeural`.

:::note
`edge-tts` reaches Microsoft's Edge read-aloud service. It's free, needs no key, and
has been stable for years, but Microsoft's terms scope that service to Edge itself.
If that matters for monetised content, [Piper](https://github.com/rhasspy/piper) runs
fully locally under a permissive licence — lower quality, no ambiguity.
:::

## Recording notes

- **Set the dashboard window to 1600×1000** before recording. It matches the
  screenshots in the docs and keeps text readable after compression.
- **Enable cursor highlighting** in OBS. On a dense UI, viewers lose the pointer.
- **The UAC prompt cannot be recorded.** Windows draws it on a secure desktop and
  every capture API returns black. Use a still or a title card; section 02's
  narration is written to cover that gap.
- **Don't cut the Sync Gear wait.** Section 04 deliberately runs it in real time so
  viewers know 15 seconds of nothing is normal.
- **Don't sell gear on camera** unless you've staged a throwaway selection first.
- Your account name and level are visible in the sidebar throughout. That's a
  deliberate choice — see the note in the docs repo history if you want to revisit it.

## Length, and cutting shorts from the same audio

The full script runs **21.6 minutes** of narration (measured, not estimated). That's a
reference walkthrough, not something most viewers finish — so publish it with chapters
*and* cut shorter videos from it.

Because every section is a separate MP3, shorts need no re-recording of audio:

| Video | Sections | Runtime |
| --- | --- | --- |
| Getting started | 01–04 | ~5 min |
| Gear optimizer deep dive | 06–07 (+01 as a cold open) | ~5 min |
| Automating your dailies | 09–10 | ~4.5 min |
| Sell files without regrets | 11 | ~2 min |
| Full walkthrough | 01–13 | ~22 min |

The getting-started cut is the one worth making first — install plus first sync is
where people actually get stuck.

## Chapters

Paste into the YouTube description once you have real timestamps. Chapter one must
start at `0:00`.

```
0:00 What RSL Companion does
0:00 Installing
0:00 The dashboard
0:00 Filling your inventory
0:00 Heroes
0:00 Gear optimizer — Goals
0:00 Gear optimizer — Settings and results
0:00 Team Builder
0:00 Daily Routine
0:00 Manual Farm
0:00 Sell Files
0:00 Shard Tracker and PVE Records
0:00 Updates and wrap-up
```

## Editing the script

Edit the `.txt` files, not the generated audio. Two rules:

1. **Lines starting with `#` are never spoken** — that's where shot cues live.
2. **Write for the ear.** Spell out what a synthesiser would mangle: "plus sixteen"
   not "+16", "P V E" not "PvE", "twelve three" not "12-3". The existing text already
   does this; match it.
