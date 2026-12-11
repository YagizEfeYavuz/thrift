#!/usr/bin/env python3
"""Render docs/demo-install.gif and docs/demo-levels.gif (both simulated terminals)."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "docs")
est = lambda t: (len(t) + 3) // 4
W, H = 1000, 460
FONT = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSansMono.ttf", 15)
FB = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf", 15)
FS = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSansMono.ttf", 12)
BG, BAR = (21, 20, 15), (29, 28, 22)
INK, DIM, BLUE, GREEN, RED, ORANGE, WHITE = (230,227,214), (141,139,126), (143,179,255), (111,211,155), (255,143,135), (217,119,87), (255,255,255)
CHW = FONT.getlength("M"); LH = 22; MAXCH = int((W - 48) / CHW)
CRAB = ["..#######..","..#.###.#..","###########","###########","..#######..","..#.#.#.#..","..#.#.#.#.."]

def wrap(s, n):
    out, cur = [], ""
    for w in s.split(" "):
        if len(cur) + len(w) + (1 if cur else 0) > n: out.append(cur); cur = w
        else: cur = (cur + " " + w) if cur else w
    return out + ([cur] if cur else [])

def frames(title, events, dur, header=False, fps=10, footer=None):
    out = []
    for f in range(int(dur * fps)):
        t = f / fps
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W, 40], fill=BAR)
        for i in range(3): d.ellipse([16 + i * 18, 15, 26 + i * 18, 25], fill=(58, 57, 47))
        d.text((84, 12), title, font=FB, fill=DIM)
        d.text((W - 20 - FS.getlength("simulated"), 14), "simulated", font=FS, fill=DIM)
        y = 58
        if header:
            for yy, r in enumerate(CRAB):
                for xx, c in enumerate(r):
                    if c == "#": d.rectangle([24 + xx * 4, y + yy * 4, 27 + xx * 4, y + 3 + yy * 4], fill=ORANGE)
            d.text((84, y - 4), "Claude Code", font=FB, fill=INK); d.text((84, y + 16), "Opus 5.5", font=FONT, fill=DIM)
            d.text((84, y + 36), "~/project", font=FONT, fill=DIM); y += 84
        lines = []
        for ev in events:
            te, kind, text, color = ev[:4]
            if t < te: continue
            if kind == "type":
                n = min(len(text), int((t - te) / 0.035)); lines.append((text[:n] + ("▌" if n < len(text) else ""), color))
            elif kind == "line": lines.append((text, color))
            elif kind == "wrap":
                n = min(len(text), int((t - te) / 0.012)); lines += [(l, color) for l in wrap(text[:n], MAXCH)]
        for text, color in lines[-int((H - y - 50) / LH):]:
            d.text((24, y), text, font=FONT, fill=color); y += LH
        if footer: footer(d, t)
        out.append(im.convert("P", palette=Image.ADAPTIVE, colors=32))
    return out

def save(fr, name, fps=10):
    p = os.path.join(OUT, name)
    fr[0].save(p, save_all=True, append_images=fr[1:], duration=int(1000 / fps), loop=0, optimize=True, disposal=1)
    print(name, os.path.getsize(p) // 1024, "KB")

# ---- install: npx and global
ev = [
 (0.3, "line", "# Option 1: npx. Nothing stays installed, always the latest version.", DIM),
 (0.8, "type", "$ npx @yagizefeyavuz/thrift --claude", WHITE),
 (3.0, "line", "Installing thrift (--claude):", INK),
 (3.3, "line", "  ~/.claude/skills/thrift", GREEN),
 (3.6, "line", "  ~/.claude/skills/thrift-map", GREEN),
 (3.9, "line", "  ~/.claude/skills/thrift-count", GREEN),
 (5.0, "line", "", INK),
 (5.0, "line", "# Option 2: global. Install the command once, use it for any agent.", DIM),
 (5.6, "type", "$ npm i -g @yagizefeyavuz/thrift", WHITE),
 (7.6, "line", "added 1 package", INK),
 (8.2, "type", "$ thrift --antigravity", WHITE),
 (9.8, "line", "Installing thrift (--antigravity):", INK),
 (10.1, "line", "  ~/.gemini/config/skills/thrift", GREEN),
 (10.4, "line", "  ~/.gemini/config/skills/thrift-map", GREEN),
 (10.7, "line", "  ~/.gemini/config/skills/thrift-count", GREEN),
 (11.8, "line", "", INK),
 (11.8, "line", "Start a new session. The skill is on, no command needed.", BLUE),
]
H = 520
save(frames("terminal", ev, 15.0), "demo-install.gif")

# ---- levels: same answer, three levels
ANS = {
 "lite": "The request is missing the token header, so the server returns 401 instead of 200. I added the header in auth.py:42.",
 "standard": "Token header missing → 401. Added in auth.py:42.",
 "max": "401: no token header. Fixed auth.py:42.",
}
ev, t0 = [(0.3, "type", "> why did the login test fail?", WHITE)], 1.6
for lvl, col in (("lite", INK), ("standard", GREEN), ("max", GREEN)):
    n = est(ANS[lvl])
    ev += [(t0, "type", f"> /thrift {lvl}", BLUE), (t0 + 1.0, "line", f"  thrift: {lvl}", DIM),
           (t0 + 1.4, "wrap", ANS[lvl] + f"  (≈{n} tokens)", col),
           (t0 + 3.2, "line", "  Kept exact: AssertionError: 401 != 200", RED), (t0 + 3.2, "line", "", INK)]
    t0 += 4.4
H = 600
save(frames("terse levels", ev, t0 + 1.5, header=True), "demo-levels.gif")
print({k: est(v) for k, v in ANS.items()})
