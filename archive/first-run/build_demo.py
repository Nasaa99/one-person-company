#!/usr/bin/env python3
"""Demo video for the One-Person Company project.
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
    ("team", "Five roles, five terminals",
     ["Coordinator - takes my request, writes the tasks",
      "Writer - the script and captions",
      "Designer - the storyboard",
      "Marketer - the posting plan",
      "Reviewer - checks everything"],
     "I only talk to the coordinator"),
    ("job", "The job",
     ["A 30-second promo package for a free online workshop:",
      "Apply Smarter: Use AI to Help With Job Applications"],
     "Script - Storyboard - Posting plan"),
    ("made", "What the team made",
     ["Script: 84 words, with captions checked word for word",
      "Storyboard: 8 scenes, exactly 30 seconds",
      "Posting plan: TikTok and Instagram, full captions"],
     "All handoffs through files"),
    ("review", "The review loop",
     ["The reviewer sent 3 things back:",
      "1. The script had no sign-up call to action",
      "2. Two scenes were too rushed to say out loud",
      "3. Captions missed the full workshop name",
      "All 3 fixed, then checked again."],
     "Review v1 - fixes - Review v2"),
    ("compare", "Team vs single prompt",
     ["Single prompt: much faster, but nothing was checked",
      "Team: slower, first draft had real problems",
      "The review loop caught them."],
     "The team version is the one I would post"),
]

LINES = {
    "title": "This is BrightReach Marketing, my one person company. I am the boss, and a team of AI agents does the work.",
    "team": "There are five roles, each in its own terminal. A coordinator takes my request and writes the task files. A writer, a designer, and a marketer each make one deliverable. And a reviewer checks everything. I only talk to the coordinator, and the work moves through files, never by hand.",
    "job": "The job was a thirty second promo package for a free workshop called Apply Smarter, about using AI to help with job applications.",
    "made": "The team made an eighty four word script with captions, a storyboard of eight scenes that add up to thirty seconds, and a posting plan for TikTok and Instagram.",
    "review": "Then the reviewer checked it all, and sent three things back. The script had no sign up call to action. Two honesty scenes were too rushed to say out loud. And the post captions missed the full workshop name. Every fix was made, and checked again.",
    "compare": "I also ran the same request as a single prompt to one AI. That was much faster, but nobody checked its timing, its captions, or its details. The team took longer, and its first draft had real problems too. But the review loop caught them, so the team version is the one I would actually post. Thanks for watching.",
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

listfile = f"{BASE}/segs/list.txt"
with open(listfile, "w") as fh:
    for s in seg_files:
        fh.write(f"file '{s}'\n")

final = f"{BASE}/OnePersonCompany_Demo.mp4"
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listfile,
     "-c", "copy", final])
print("FINAL", final, round(duration(final), 2))
