#!/usr/bin/env python3
"""Rashifal reel banao Ritvik wavs se (tts/out/ritvik_00..05.wav).

Usage: python make_reel.py --rashi mesh --date 2026-12-30 --at 04:05 --out /scratch/work/out/ritvik-mesh.mp4
Config repo /scratch/work/astroreel me hona chahiye (Astroreel4-config clone).
"""
import argparse, json, os, subprocess, sys
from datetime import date, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CFG_DIR = "/scratch/work/astroreel"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", default="mesh")
    ap.add_argument("--date", required=True)
    ap.add_argument("--at", default="04:05")
    ap.add_argument("--out", required=True)
    ap.add_argument("--wavdir", default=os.path.join(HERE, "tts", "out"))
    a = ap.parse_args()

    sys.path.insert(0, CFG_DIR)
    import reelgen as R
    import ephemeris as E

    wavs = [os.path.join(a.wavdir, "ritvik_%02d.wav" % i) for i in range(6)]
    missing = [w for w in wavs if not os.path.exists(w)]
    if missing:
        raise SystemExit("missing wavs: %s" % missing)

    state = {"i": 0}

    def fake_synth(text, voice_name, out_wav, speed):
        src = wavs[state["i"]]
        state["i"] += 1
        chain = ("atempo=%.3f,highpass=f=85,"
                 "acompressor=threshold=-18dB:ratio=3:attack=6:release=140,"
                 "loudnorm=I=-16:TP=-1.5:LRA=11") % speed
        subprocess.run([R.FFMPEG, "-y", "-i", src, "-filter:a", chain,
                        "-ar", str(R.SR), "-ac", "1", out_wav], check=True)
        return R.wav_duration(out_wav)

    R.synth_voice = fake_synth

    day = date.fromisoformat(a.date)
    hh, mm = [int(x) for x in a.at.split(":")]
    when = datetime(day.year, day.month, day.day, hh, mm, tzinfo=E.IST)
    meta = R.build(a.rashi, day, when, a.out)
    print("BUILD_OK", meta["file"], meta["bytes"], "bytes", meta["duration_s"], "s")
    print("SCENES_USED", state["i"])


if __name__ == "__main__":
    main()
