"""Sample Amharic lines with Microsoft's free Edge read-aloud voices (am-ET Mekdes and Ameha).

Runs on GitHub's machines (the service isn't reachable from every network). Writes
kids/samples/voices/<name>/audio/<cue>.wav and durations.json for each voice setting.
Note: this uses the public read-aloud service without an account, which is fine for
trying voices; using it for a commercial channel is a grey area (Azure's official
Speech service has a free tier with the same voices).
"""
import asyncio, json, subprocess, sys
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
SETTINGS = {
    "edge_mekdes":       dict(voice="am-ET-MekdesNeural", rate="-8%", pitch="+0Hz"),
    "edge_mekdes_child": dict(voice="am-ET-MekdesNeural", rate="-5%", pitch="+45Hz"),
    "edge_ameha_monster": dict(voice="am-ET-AmehaNeural", rate="-10%", pitch="+20Hz"),
}


async def one(text, s, mp3):
    await edge_tts.Communicate(text, s["voice"], rate=s["rate"], pitch=s["pitch"]).save(str(mp3))


def main():
    lines = json.loads((ROOT / "samples" / "lines.json").read_text())
    for name, s in SETTINGS.items():
        out = ROOT / "samples" / "voices" / name / "audio"
        out.mkdir(parents=True, exist_ok=True)
        durs = {}
        for cid, cue in lines.items():
            mp3 = out / f"{cid}.mp3"
            wav = out / f"{cid}.wav"
            asyncio.run(one(cue["tts"], s, mp3))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-af",
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                            "-ar", "24000", "-ac", "1", str(wav)], check=True)
            mp3.unlink()
            d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                      "-of", "csv=p=0", str(wav)], capture_output=True, text=True).stdout)
            durs[cid] = {"file": wav.name, "dur": round(d, 3)}
            print(name, cid, round(d, 2))
        (out.parent / "durations.json").write_text(json.dumps(durs, indent=1))


if __name__ == "__main__":
    sys.exit(main())
