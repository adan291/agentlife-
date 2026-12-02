"""Writes one MP3 per narration line with a free neural voice (edge-tts), for the video recorder (record.spec.ts).
Input: a JSON file with [{ "id": "...", "text": "..." }]; output: <out_dir>/<id>.mp3. Needs internet and `pip install edge-tts`.
Usage: python narrate.py <input.json> <out_dir>
"""
import asyncio
import json
import sys
from pathlib import Path

import edge_tts

VOICE = "en-US-AvaNeural"
RATE = "-4%"
# What the voice should say when the written form is read badly.
SPOKEN = {
    "AGENT LIFE": "Agent Life",
    "kiro-cli": "Kiro C L I",
    "QA": "Q A",
    "Ecto": "Ecto",
}


def spoken(text: str) -> str:
    for written, said in SPOKEN.items():
        text = text.replace(written, said)
    return text


async def main(src: str, out_dir: str) -> None:
    items = json.loads(Path(src).read_text(encoding="utf-8-sig"))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for item in items:
        await edge_tts.Communicate(spoken(item["text"]), VOICE, rate=RATE).save(str(out / f"{item['id']}.mp3"))


asyncio.run(main(sys.argv[1], sys.argv[2]))
