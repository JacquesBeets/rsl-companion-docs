"""Render the narration scripts to per-section MP3 + SRT.

Why this exists rather than just calling the `edge-tts` CLI: the CLI hardcodes
`audio-24khz-48kbitrate-mono-mp3`, and 48 kbps mono smears sibilants into an
audible hiss. The endpoint will serve 96 kbps if you ask for it — but nothing in
the library or CLI exposes the format, so we rewrite the request on its way out
at the websocket layer.

Probed 2026-08-12: of the formats tried, ONLY 24khz-48k and 24khz-96k are
accepted. 48 kHz, 160 kbps, lossless PCM and Opus are all rejected with
NoAudioReceived, so 96 kbps at 24 kHz is the ceiling.

Usage (normally via render.ps1):
    python render.py
    python render.py --only 06
    python render.py --voice en-ZA-LukeNeural --rate -8%
"""

from __future__ import annotations

import argparse
import asyncio
import re
import sys
from pathlib import Path

import aiohttp
import edge_tts

HERE = Path(__file__).parent
NARRATION = HERE / "narration"
DEFAULT_OUT = HERE / "out"

DEFAULT_VOICE = "en-US-AndrewMultilingualNeural"
DEFAULT_RATE = "-4%"

BASELINE_FORMAT = "audio-24khz-48kbitrate-mono-mp3"
BETTER_FORMAT = "audio-24khz-96kbitrate-mono-mp3"

# Measured against rendered SRT timings at -4%.
WORDS_PER_MINUTE = 165


def install_format_patch(fmt: str) -> None:
    """Rewrite outputFormat on outbound websocket frames.

    Patching here rather than editing site-packages means a `pip install -U
    edge-tts` doesn't silently drop us back to 48 kbps.
    """
    original = aiohttp.ClientWebSocketResponse.send_str

    async def send_str(self, data, *args, **kwargs):
        if "outputFormat" in data:
            data = data.replace(BASELINE_FORMAT, fmt)
        return await original(self, data, *args, **kwargs)

    aiohttp.ClientWebSocketResponse.send_str = send_str


def spoken_text(path: Path) -> str:
    """Everything except the '#' cue lines, which are shot notes, not narration."""
    lines = [
        line for line in path.read_text(encoding="utf-8").splitlines()
        if not line.lstrip().startswith("#") and line.strip()
    ]
    return "\n".join(lines)


def srt_duration_seconds(srt: str) -> float:
    stamps = re.findall(r"-->\s*(\d+):(\d+):(\d+)[,.](\d+)", srt)
    if not stamps:
        return 0.0
    h, m, s, ms = stamps[-1]
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


async def render_one(path: Path, out_dir: Path, voice: str, rate: str, pitch: str) -> tuple[str, int, float, int]:
    text = spoken_text(path)
    if not text:
        raise ValueError(f"{path.name}: no narration after stripping cue lines")

    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    submaker = edge_tts.SubMaker()

    mp3_path = out_dir / f"{path.stem}.mp3"
    audio = bytearray()

    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio.extend(chunk["data"])
        elif chunk["type"].endswith("Boundary"):
            # Default config emits SentenceBoundary, not WordBoundary. Accept
            # either: one subtitle cue per sentence is exactly the granularity
            # you want as editing marks on a timeline.
            submaker.feed(chunk)

    if not audio:
        raise RuntimeError(f"{path.name}: no audio returned")

    mp3_path.write_bytes(bytes(audio))
    srt = submaker.get_srt()
    (out_dir / f"{path.stem}.srt").write_text(srt, encoding="utf-8")

    words = len(text.split())
    return path.stem, words, srt_duration_seconds(srt), len(audio)


async def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voice", default=DEFAULT_VOICE)
    parser.add_argument("--rate", default=DEFAULT_RATE)
    parser.add_argument("--pitch", default="+0Hz")
    parser.add_argument("--only", default=None, help='filename prefix, e.g. "06"')
    parser.add_argument("--out", default=str(DEFAULT_OUT))
    parser.add_argument("--format", default=BETTER_FORMAT)
    args = parser.parse_args()

    if not NARRATION.is_dir():
        print(f"No narration folder at {NARRATION}", file=sys.stderr)
        return 1

    install_format_patch(args.format)

    files = sorted(NARRATION.glob("*.txt"))
    if args.only:
        files = [f for f in files if f.name.startswith(args.only)]
    if not files:
        print("No narration files matched.", file=sys.stderr)
        return 1

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    total_words = 0
    total_secs = 0.0
    failures = 0

    for path in files:
        try:
            stem, words, secs, nbytes = await render_one(
                path, out_dir, args.voice, args.rate, args.pitch
            )
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"{path.stem:<28} FAILED  {type(exc).__name__}: {exc}", file=sys.stderr)
            failures += 1
            continue

        total_words += words
        total_secs += secs
        print(
            f"{stem:<28} {words:>4} words  {int(secs // 60)}m{int(secs % 60):02d}s  {nbytes / 1024:>6.0f} KB",
            flush=True,
        )

    print()
    print(f"Voice  : {args.voice}   Rate: {args.rate}   Format: {args.format}")
    print(f"Total  : {total_words} words   {int(total_secs // 60)}m{int(total_secs % 60):02d}s")
    print(f"Out    : {out_dir}")
    if failures:
        print(f"FAILED : {failures} section(s)", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    if sys.platform.startswith("win"):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    raise SystemExit(asyncio.run(main()))
