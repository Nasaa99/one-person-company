#!/usr/bin/env python3
"""Demo video for the One-Person Company project, Herdr run version.
Vertical cards + Piper Amy narration, one segment per card,
segments rendered separately then concatenated across inputs.
"""
import os
import subprocess

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/A5/demo")
W, H = 1080, 1920
BG = (244, 245, 247)
DARK = (34, 34, 34)
GRAY = (90, 90, 90)
BLUE = (47, 111, 237)
WHITE = (255, 255, 255)


def font(sz, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", sz)


def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            out.append(cur)
            cur = w_
    if cur:
        out.append(cur)
    return out


def dw(d, text, x, y, f, color, maxw, lh=1.3):
    for line in wrap(d, text, f, maxw):
        d.text((x, y), line, font=f, fill=color)
        y += int(f.size * lh)
    return y


def card(name, title, body_lines, pill=None):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    y = dw(d, title, 80, 620, font(84, True), DARK, 920, lh=1.15)
    y += 30
    for line in body_lines:
        y = dw(d, line, 80, y, font(50), GRAY, 920)
        y += 26
    if pill:
        pw = int(d.textlength(pill, font=font(36, True))) + 70
        d.rounded_rectangle([80, y + 30, 80 + pw, y + 120], radius=16, fill=BLUE)
        d.text((115, y + 53), pill, font=font(36, True), fill=WHITE)
    path = f"{BASE}/frames/{name}.png"
    img.save(path)
    return path


os.makedirs(f"{BASE}/frames", exist_ok=True)
os.makedirs(f"{BASE}/audio", exist_ok=True)
os.makedirs(f"{BASE}/segs", exist_ok=True)

CARDS = [
    ("title", "BrightReach Marketing",
     ["My one-person company.", "I am the boss. A team of AI agents does the work."],
     "CS4680 - One-Person Company"),
    ("team", "Five agents in Herdr",
     ["Coordinator and Reviewer: Antigravity CLI",
      "Writer, Designer, Marketer: Claude Code",
      "Each agent in its own pane, with its own role file"],
     "Two AI tools, one workspace"),
    ("job", "The job",
     ["A 30-second promo package for a free online workshop:",
      "Apply Smarter: Use AI to Help With Job Applications"],
     "Script - Storyboard - Posting plan"),
    ("made", "What the team made",
     ["Script: 82 words, 17 captions matching word for word",
      "Storyboard: 10 scenes, exactly 30 seconds",
      "Posting plan: TikTok and Instagram, full captions"],
     "Numbers verified by the reviewer"),
    ("review", "The review loop",
     ["The reviewer passed the script and sent 2 files back:",
      "Storyboard: broke its own text rule, end card missing the date placeholder",
      "Posting plan: stale notes, never checked against the storyboard",
      "Both fixed, then checked again."],
     "Review v1 - fixes - Review v2: PASS"),
    ("compare", "Team vs single prompt",
     ["Single prompt: 77-word script, rough scene times, nothing checked",
      "Team: slower, and two files needed fixes",
      "But every claim was verified by a second agent"],
     "The team version is the one I would post"),
]

LINES = {
    "title": "This is BrightReach Marketing, my one person company. I am the boss, and a team of AI agents does the client work.",
    "team": "The team ran live in Herdr, five agents in five panes. The coordinator and the reviewer ran in Antigravity CLI. The writer, designer, and marketer ran in Claude Code. I only talked to the coordinator, and all the work moved through task files and output files, never copied by hand.",
    "job": "The job was a thirty second promo package for a free online workshop for college students, called Apply Smarter, about using AI to help with job applications.",
    "made": "The team made an eighty two word script with captions, a storyboard of ten scenes that add up to exactly thirty seconds, and a posting plan with full captions for TikTok and Instagram.",
    "review": "Then the reviewer checked everything, with counting scripts, not just reading. The script passed. The storyboard went back: it broke its own on screen text rule, and its end card was missing the date placeholder. The posting plan went back too, because it still said the storyboard was not saved yet. Both files were fixed, and the second review passed everything.",
    "compare": "I also ran the same request as one prompt to a single AI. It was much faster, but its storyboard times were guesses and nothing was checked. The team took longer, and two of its files needed fixes, but the review loop caught real problems. The team version is the one I would post. Thanks for watching.",
}

PIPER = os.path.expanduser("~/workspace/tools/whisper-venv/bin/piper")
MODEL = os.path.expanduser("~/workspace/tools/piper/en_US-amy-medium.onnx")


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                                   "format=duration", "-of", "csv=p=0", path])
    return float(out.decode().strip())


def tts(name, text):
    wav = f"{BASE}/audio/{name}.wav"
    run([PIPER, "--model", MODEL, "--length-scale", "0.9",
         "--output_file", wav, "--", text])
    return wav


seg_files = []
for name, title, body, pill in CARDS:
    img = card(name, title, body, pill)
    wav = tts(name, LINES[name])
    seg = f"{BASE}/segs/{name}.mp4"
    dur = duration(wav) + 0.3
    run(["ffmpeg", "-y", "-loop", "1", "-i", img, "-i", wav,
         "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
         "-r", "30", "-c:a", "aac", "-b:a", "160k",
         "-af", "volume=0.85,lowpass=f=14000",
         "-t", f"{dur:.2f}", seg])
    print(name, "audio", round(duration(wav), 2), "seg", round(duration(seg), 2))
    seg_files.append(seg)

listfile = f"{BASE}/segs/list-herdr.txt"
with open(listfile, "w") as fh:
    for s in seg_files:
        fh.write(f"file '{s}'\n")

final = f"{BASE}/OnePersonCompany_Demo_Herdr.mp4"
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listfile,
     "-c", "copy", final])
print("FINAL", final, round(duration(final), 2))
