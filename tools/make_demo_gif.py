#!/usr/bin/env python3
"""Render docs/demo-compare.gif: a SIMULATED Claude Code session, without vs with thrift.
Token figures are measured on synthetic data (a 1,200-line file, a 5,001-line log) with chars/4."""
import os, random, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'skills', 'thrift', 'scripts'))
from trim import trim  # real helper

est = lambda t: (len(t) + 3) // 4

# ---- synthetic data, measured with the real helpers
random.seed(7)
auth = "\n".join(f"    def handler_{i}(self, request):  # synthetic line {i}" for i in range(1200))
log_lines = [f"[INFO] compiling module {i % 50} ok" for i in range(3000)]
log_lines.append("FAILED test_login: AssertionError: 401 != 200")
log_lines += [f"[INFO] running case {i}" for i in range(2000)]
log = "\n".join(log_lines)
T_FILE = est(auth)
T_RANGE = est("\n".join(auth.split("\n")[29:60]))
T_LOG = est(log)
T_TRIM = est("\n".join(trim(log_lines)))
VERBOSE = ("I took a look at the failing test and it appears that the problem is that the token header "
           "is missing from the request, so I have gone ahead and added it. The test now passes.")
TERSE = "Cause: token header missing. Added in auth.py:42. pytest -k login: pass."
T_VERB, T_TERSE = est(VERBOSE), est(TERSE)
PROMPT_T = est("fix the failing login test")
BASE = PROMPT_T + 120   # system-ish overhead shown equally on both sides
TOT_WITHOUT = BASE + T_FILE + T_LOG + T_VERB
TOT_WITH = BASE + T_RANGE + T_TRIM + T_TERSE
print("without", TOT_WITHOUT, "with", TOT_WITH, "tokens", T_FILE, T_RANGE, T_LOG, T_TRIM, T_VERB, T_TERSE)

# ---- drawing
W, H = 1240, 600
PW = 596
FONT = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSansMono.ttf", 14)
FB = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf", 14)
FS = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSansMono.ttf", 12)
BG, PANEL, BAR = (21, 20, 15), (21, 20, 15), (29, 28, 22)
INK, DIM, BLUE, GREEN, RED, ORANGE, WHITE = (230,227,214), (141,139,126), (143,179,255), (111,211,155), (255,143,135), (217,119,87), (255,255,255)
CHW = FONT.getlength("M")
LH = 20
MAXCH = int((PW - 40) / CHW)

CRAB = ["..#######..","..#.###.#..","###########","###########","..#######..","..#.#.#.#..","..#.#.#.#.."]

def wrap(s, n):
    out, cur = [], ""
    for w in s.split(" "):
        if len(cur) + len(w) + (1 if cur else 0) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w) if cur else w
    return out + ([cur] if cur else [])

# events: (t, kind, text, color)  kind: type|line|flood
def script(with_thrift):
    ev = [(0.4, "type", "> fix the failing login test", WHITE)]
    if not with_thrift:
        ev += [(2.0, "line", "● Read(auth.py)", BLUE), (2.4, "line", "  └ Read 1,200 lines", DIM, T_FILE),
               (3.0, "line", "● Bash(pytest)", BLUE), (3.3, "flood", "", DIM, T_LOG),
               (5.2, "line", "  └ 5,001 lines of output", DIM),
               (5.8, "line", "● Edit(auth.py)", BLUE), (6.2, "line", "  └ 1 line changed", DIM),
               (6.8, "line", "● Bash(pytest -k login)", BLUE), (7.2, "line", "  └ 1 passed", GREEN),
               (7.9, "reply", VERBOSE, INK, T_VERB)]
    else:
        ev += [(2.0, "line", "● Grep(test_login)", BLUE), (2.4, "line", "  └ tests/test_auth.py:42", DIM),
               (2.9, "line", "● Read(auth.py, lines 30-60)", BLUE), (3.3, "line", "  └ Read 31 lines", DIM, T_RANGE),
               (3.9, "line", "● Bash(pytest | trim.py)", BLUE), (4.3, "line", "  └ ... [4,812 lines omitted] ...", DIM, T_TRIM),
               (4.6, "line", "    FAILED test_login: 401 != 200", RED),
               (5.2, "line", "● Edit(auth.py)", BLUE), (5.6, "line", "  └ 1 line changed", DIM),
               (6.1, "line", "● Bash(pytest -k login)", BLUE), (6.5, "line", "  └ 1 passed", GREEN),
               (7.0, "reply", TERSE, GREEN, T_TERSE)]
    return ev

def render(t, with_thrift, ev, total):
    im = Image.new("RGB", (PW, H), PANEL)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, PW, 40], fill=BAR)
    for i in range(3): d.ellipse([16 + i * 18, 15, 26 + i * 18, 25], fill=(58, 57, 47))
    d.text((84, 12), "with thrift" if with_thrift else "without thrift", font=FB, fill=GREEN if with_thrift else RED)
    d.text((PW - 20 - FS.getlength("simulated"), 14), "simulated", font=FS, fill=DIM)
    # header
    for y, r in enumerate(CRAB):
        for x, c in enumerate(r):
            if c == "#": d.rectangle([20 + x * 4, 56 + y * 4, 23 + x * 4, 59 + y * 4], fill=ORANGE)
    d.text((80, 52), "Claude Code", font=FB, fill=INK)
    d.text((80, 72), "Opus 5.5", font=FONT, fill=DIM)
    d.text((80, 92), "~/project", font=FONT, fill=DIM)
    # body
    lines = []  # (text, color)
    tokens = BASE
    flood_h = 0
    for e in ev:
        te, kind, text, color = e[:4]
        extra = e[4] if len(e) > 4 else 0
        if t < te: continue
        el = t - te
        if kind == "type":
            n = min(len(text), int(el / 0.04)); lines.append((text[:n] + ("▌" if n < len(text) else ""), color))
        elif kind == "line":
            lines.append((text, color)); tokens += extra
        elif kind == "reply":
            n = min(len(text), int(el / 0.012)); wl = wrap(text[:n], MAXCH)
            lines.append(("", color)); lines += [(l, color) for l in wl]
            tokens += int(extra * n / len(text))
        elif kind == "flood":
            dur = 1.8
            frac = min(1, el / dur); tokens += int(extra * frac)
            if frac < 1:
                for k in range(6):
                    i = int(el * 400) + k
                    lines.append((f"  {'tests/' if i % 3 else '[INFO] '}case_{(i*37) % 5001:04d} ok".ljust(30), DIM))
    y = 124
    visible = lines[-int((H - 124 - 70) / LH):]
    for text, color in visible:
        d.text((20, y), text, font=FONT, fill=color); y += LH
    # counter
    d.rectangle([0, H - 56, PW, H], fill=BAR)
    d.text((20, H - 44), "context (est.)", font=FS, fill=DIM)
    cc = GREEN if with_thrift else RED
    d.text((20, H - 28), f"≈ {tokens:,} tokens", font=FB, fill=cc)
    bw = int((PW - 40 - 160) * min(1, tokens / total_max))
    d.rectangle([180, H - 30, 180 + (PW - 40 - 160), H - 20], fill=(45, 44, 36))
    d.rectangle([180, H - 30, 180 + bw, H - 20], fill=cc)
    return im

total_max = TOT_WITHOUT
ev_a, ev_b = script(False), script(True)
FPS, DUR = 10, 14.0
frames = []
for f in range(int(FPS * DUR)):
    t = f / FPS
    a, b = render(t, False, ev_a, TOT_WITHOUT), render(t, True, ev_b, TOT_WITH)
    full = Image.new("RGB", (W, H + 80), BG)
    full.paste(a, (0, 0)); full.paste(b, (PW + 48, 0))
    d = ImageDraw.Draw(full)
    d.line([PW + 24, 0, PW + 24, H], fill=(43, 42, 35), width=2)
    if t > 9.0:
        pct = round(100 * (1 - TOT_WITH / TOT_WITHOUT))
        msg = f"≈ {TOT_WITH:,} vs ≈ {TOT_WITHOUT:,} tokens: about {pct}% less context"
        d.rounded_rectangle([W // 2 - 330, H + 8, W // 2 + 330, H + 46], radius=8, fill=(31, 122, 77))
        d.text((W // 2 - FB.getlength(msg) / 2, H + 18), msg, font=FB, fill=WHITE)
    note = "Simulated session on synthetic data (1,200-line file, 5,001-line log). Tokens estimated as chars / 4."
    d.text((W // 2 - FS.getlength(note) / 2, H + 56), note, font=FS, fill=DIM)
    frames.append(full.convert("P", palette=Image.ADAPTIVE, colors=32))
out = os.path.join(HERE, "..", "docs", "demo-compare.gif")
frames[0].save(out, save_all=True, append_images=frames[1:], duration=int(1000 / FPS), loop=0, optimize=True, disposal=1)
print(os.path.getsize(out) // 1024, "KB")
