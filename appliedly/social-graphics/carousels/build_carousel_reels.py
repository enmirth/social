#!/usr/bin/env python3
"""
Create 1080x1920 (9:16) Facebook/Instagram Reels .mp4 counterparts for all 6 swipe carousels ($0.00 API cost).
Uses smooth horizontal slide-swish transitions across the 5 slides, centered on a #080E1A 9:16 canvas.
"""
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw

BASE_DIR = "/Users/enmirth/Documents/Projects/social/appliedly/social-graphics/carousels"
W, H = 1080, 1920
FPS = 30
SLIDE_H = 1350
Y_OFF = (H - SLIDE_H) // 2  # 285px top/bottom margin (perfect for Reels UI safe zones!)

SLIDE_HOLD = 2.1   # seconds holding each slide
SWISH_DUR = 0.35   # seconds horizontal swish between slides


def ease_out_cubic(t: float) -> float:
    return 1.0 - pow(1.0 - max(0.0, min(1.0, t)), 3)


def make_reel(folder: str) -> None:
    cdir = os.path.join(BASE_DIR, folder)
    slides = []
    for i in range(1, 6):
        p = os.path.join(cdir, f"slide_{i:02d}.png")
        im = Image.open(p).convert("RGB")
        # Place 1080x1350 slide onto 1080x1920 #080E1A frame
        frame = Image.new("RGB", (W, H), (8, 14, 26))
        frame.paste(im, (0, Y_OFF))
        # Subtle progress dots at bottom safe zone (y=1685)
        d = ImageDraw.Draw(frame)
        dot_y = 1685
        start_x = W // 2 - (5 * 28) // 2
        for j in range(5):
            cx = start_x + j * 28 + 14
            col = (96, 165, 250) if j == (i - 1) else (36, 54, 84)
            r = 7 if j == (i - 1) else 5
            d.ellipse((cx - r, dot_y - r, cx + r, dot_y + r), fill=col)
        slides.append(np.asarray(frame, dtype=np.uint8))

    total_dur = 5 * SLIDE_HOLD + 4 * SWISH_DUR  # 11.9s
    n_frames = int(round(total_dur * FPS))
    out_mp4 = os.path.join(cdir, "reel_1080x1920.mp4")

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
        "-shortest",
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
        out_mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    seg_len = SLIDE_HOLD + SWISH_DUR
    for fi in range(n_frames):
        t = fi / FPS
        idx = min(4, int(t // seg_len))
        local_t = t - idx * seg_len
        if idx < 4 and local_t > SLIDE_HOLD:
            u = ease_out_cubic((local_t - SLIDE_HOLD) / SWISH_DUR)
            shift = int(round(u * W))
            buf = np.empty((H, W, 3), dtype=np.uint8)
            if shift < W:
                buf[:, : W - shift] = slides[idx][:, shift:]
            if shift > 0:
                buf[:, W - shift :] = slides[idx + 1][:, :shift]
            proc.stdin.write(buf.tobytes())
        else:
            proc.stdin.write(slides[idx].tobytes())

    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed for {folder}")
    print(f"Saved Reel -> {out_mp4} ({total_dur:.1f}s)")


def main():
    folders = sorted(
        d for d in os.listdir(BASE_DIR)
        if os.path.isdir(os.path.join(BASE_DIR, d)) and os.path.exists(os.path.join(BASE_DIR, d, "slide_01.png"))
    )
    for f in folders:
        make_reel(f)
    print("ALL 6 REEL COUNTERPARTS DONE.")


if __name__ == "__main__":
    main()
