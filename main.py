#!/usr/bin/env python3
"""Writes the Lock-the-Look AI video formula to /output/entry.txt."""

import os

ENTRY = """LOCK-THE-LOOK
1 SHEET front/side/back+6 expressions, one outfit. Anchors verbatim every prompt:"Mira,9, round face, 3 freckles left cheek, teal bob, blunt bangs, amber eyes, mustard raincoat #E8A812, red scarf #C0392B, navy boots, 4-head proportions, flat 2D cel, thick outline".
2 SHOT:"[anchors]+[one action]+[locked wide/push-in/tracking]+[warm key,cool fill]+16:9". Negative:"no extra fingers,outfit/hair change,photorealism,text".
3 CONTINUITY: seed4217; sheet=reference 0.75; LoRA0.65; scarf+lantern every prompt; one plate/location; last frame N=first N+1.
4 SOUND: voice "Mira v1" bright girl, slight lisp, never re-cast; lines<=12 words/4s, 0.3s breath; lip-sync post-lock stressed vowels; ambience-28 LUFS, music-20 ducked-6dB, SFX on action; master-14.
5 FINISH: 24fps deflicker, face-restore, upscale 2x1080p last, interpolate 12fps only; hex-check cuts; H.264 CRF17 AAC192k.
FIX: drift->ref 0.85,3s; swap->anchors first,motion0.4; lip->re-time audio; flicker->deflicker pre-upscale."""


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
