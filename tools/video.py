#!/usr/bin/env python3
"""Maakt een korte video (MP4, 1080x1080, H.264) uit slides met zachte schuifovergangen.

Gebruik: python3 tools/video.py uit.mp4 slide-1.jpg slide-2.jpg [...]
2 tot 5 beelden, elk 3 seconden, 0,5 seconde overgang.
"""
import subprocess, sys
out, *imgs = sys.argv[1:]
assert 2 <= len(imgs) <= 5
D, T, FPS = 3.0, 0.5, 30
inp, filt = [], []
for i, f in enumerate(imgs):
    inp += ["-framerate", str(FPS), "-loop", "1", "-t", str(D + T), "-i", f]
    filt.append(f"[{i}:v]scale=1080:1080,fps={FPS},format=yuv420p,setsar=1[v{i}]")
last = "v0"
for i in range(1, len(imgs)):
    off = i * D
    filt.append(f"[{last}][v{i}]xfade=transition=slideleft:duration={T}:offset={off}[x{i}]")
    last = f"x{i}"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(filt), "-map", f"[{last}]",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-r", str(FPS), out]
subprocess.run(cmd, check=True, capture_output=True)
print("klaar", out)
