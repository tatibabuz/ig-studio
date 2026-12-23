#!/usr/bin/env python3
"""Edit a short talking clip for Reels: cut dead air, punch in, add title and captions, normalise audio.
Usage: reel_edit.py spec.json   (needs ffmpeg and Pillow)
spec: {"input","output","segments":[{"start","end","zoom"?}],"title"?,"captions":[{"start","end","text","highlight"?}]}
All times are seconds in the SOURCE video. Text is drawn as written (no case changes)."""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

FONTS = ["C:/Windows/Fonts/arialbd.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]

def font(size):
    return ImageFont.truetype(next(f for f in FONTS if os.path.exists(f)), size)

def probe(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height", "-of", "csv=p=0", path], text=True)
    return [int(v) for v in out.strip().split(",")[:2]]

def wrap(draw, words, f, limit):
    lines = [[]]
    for w in words:
        if lines[-1] and draw.textlength(" ".join(lines[-1] + [w]), font=f) > limit:
            lines.append([])
        lines[-1].append(w)
    return lines

def layer(W, H, text, y, size, box, highlight=""):
    img = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(img); f = font(size)
    lines = wrap(d, text.split(), f, W * 0.84); lh = int(size * 1.25)
    if box:
        wmax = max(d.textlength(" ".join(l), font=f) for l in lines)
        d.rounded_rectangle([(W - wmax) / 2 - 24, y - 16, (W + wmax) / 2 + 24, y + lh * len(lines) + 10],
                            18, fill=(255, 255, 255, 242))
    for i, line in enumerate(lines):
        x = (W - d.textlength(" ".join(line), font=f)) / 2
        for w in line:
            colour = (0, 0, 0) if box else ((255, 212, 59) if w in highlight.split() else (255, 255, 255))
            d.text((x, y + i * lh), w, font=f, fill=colour,
                   stroke_width=0 if box else max(3, size // 9), stroke_fill=(0, 0, 0))
            x += d.textlength(w + " ", font=f)
    return img

def main(spec_path):
    s = json.load(open(spec_path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(spec_path))
    src = os.path.join(base, s["input"]); out = os.path.join(base, s["output"])
    W, H = probe(src); k = W / 720
    fc, pairs, offsets, total = [], "", [], 0.0
    for i, g in enumerate(s["segments"]):
        a, b, z = g["start"], g["end"], g.get("zoom", 1.0)
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={int(W*z/2)*2}:{int(H*z/2)*2},crop={W}:{H},setsar=1[v{i}]")
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03:.3f}:d=0.03[a{i}]")
        pairs += f"[v{i}][a{i}]"; offsets.append((a, b, total)); total += b - a
    fc.append(f"{pairs}concat=n={len(offsets)}:v=1:a=1[cv][ca]")
    fc.append("[ca]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[aout]")

    def mapped(t):
        for a, b, o in offsets:
            if t < b:
                return o + max(t - a, 0)
        return total

    items = []
    if s.get("title"):
        items.append((layer(W, H, s["title"], int(118 * k), int(46 * k), True), 0, total))
    for c in s.get("captions", []):
        items.append((layer(W, H, c["text"], int(860 * k), int(50 * k), False, c.get("highlight", "")),
                      mapped(c["start"]), mapped(c["end"])))
    with tempfile.TemporaryDirectory() as tmp:
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", src]; last = "cv"
        for n, (img, a, b) in enumerate(items, 1):
            p = os.path.join(tmp, f"{n}.png"); img.save(p); cmd += ["-i", p]
            fc.append(f"[{last}][{n}:v]overlay=enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[o{n}]"); last = f"o{n}"
        cmd += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "[aout]", "-c:v", "libx264",
                "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", out]
        subprocess.check_call(cmd)
    print(f"{out}  {total:.2f}s")

if __name__ == "__main__":
    main(sys.argv[1])
