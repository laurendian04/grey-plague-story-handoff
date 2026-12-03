#!/usr/bin/env python3
"""Cut each clip shot in edit.json from Lauren's recording into public/clips.
Usage: python3 cut-clips.py "/path/to/Extra Grey Plague Clips.mp4" """
import json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1]
E = json.load(open(os.path.join(here, 'edit.json'))); S = E['shots']
out = os.path.join(here, 'public/clips'); os.makedirs(out, exist_ok=True)
for i, s in enumerate(S):
    if s['kind'] != 'clip': continue
    end = S[i + 1]['at'] if i + 1 < len(S) else E['length']
    dur = end - s['at'] + 0.3
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s['src']), '-i', src, '-t', f'{dur:.3f}', '-an', '-r', str(E['fps']),
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                    os.path.join(out, s['name'] + '.mp4')], check=True)
    print(s['name'], s['src'], round(dur, 2))
