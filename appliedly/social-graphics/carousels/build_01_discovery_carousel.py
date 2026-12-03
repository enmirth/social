#!/usr/bin/env python3
"""
Build a 5-slide continuous panoramic swipe carousel (5400x1350 -> 5x 1080x1350 PNGs + LinkedIn PDF)
for Instagram Feed, Facebook Carousel, TikTok Photo Mode, and LinkedIn Document Carousel.
"""
import os
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT_DIR = "/Users/enmirth/Documents/Projects/social/appliedly/social-graphics/carousels/01_product_discovery"
os.makedirs(OUT_DIR, exist_ok=True)

SLIDE_W = 1080
SLIDE_H = 1350
N_SLIDES = 5
TOTAL_W = SLIDE_W * N_SLIDES  # 5400

FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_REG
    if not os.path.exists(path):
        path = "/System/Library/Fonts/Helvetica.ttc"
    return ImageFont.truetype(path, size)


def draw_pill(draw: ImageDraw.ImageDraw, x: int, y: int, text: str, f, bg, fg, outline=None, pad_x=22, h=42) -> int:
    bb = draw.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    w = tw + pad_x * 2
    draw.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=bg, outline=outline, width=2 if outline else 0)
    draw.text((x + pad_x, y + (h - th) // 2 - 2), text, font=f, fill=fg)
    return x + w


def main():
    canvas = Image.new("RGBA", (TOTAL_W, SLIDE_H), (8, 14, 26, 255))
    d = ImageDraw.Draw(canvas)

    # 1. Subtle continuous grid & ambient radial glows spanning across slide seams
    for gx in range(0, TOTAL_W, 90):
        d.line([(gx, 0), (gx, SLIDE_H)], fill=(20, 34, 58, 90), width=1)
    for gy in range(0, SLIDE_H, 90):
        d.line([(0, gy), (TOTAL_W, gy)], fill=(20, 34, 58, 90), width=1)

    glow_layer = Image.new("RGBA", (TOTAL_W, SLIDE_H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_layer)
    glow_spots = [
        (540, 420, 380, (59, 130, 246, 55)),
        (1620, 720, 400, (52, 211, 153, 45)),
        (2700, 460, 380, (96, 165, 250, 50)),
        (3780, 760, 400, (59, 130, 246, 55)),
        (4860, 540, 400, (52, 211, 153, 50)),
    ]
    for cx, cy, rad, col in glow_spots:
        gd.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=col)
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(140))
    canvas = Image.alpha_composite(canvas, glow_layer)
    d = ImageDraw.Draw(canvas)

    # 2. Continuous glowing wave / journey ribbon flowing across ALL 5 slides
    ribbon_pts = []
    for x in range(0, TOTAL_W + 1, 12):
        y = 1140 + int(48 * math.sin(x / 340.0))
        ribbon_pts.append((x, y))
    for w, a in [(18, 28), (8, 85), (3, 220)]:
        d.line(ribbon_pts, fill=(59, 130, 246, a), width=w)

    # Nodes on the ribbon at each slide center + seam arrows
    for i in range(N_SLIDES):
        nx = i * SLIDE_W + SLIDE_W // 2
        ny = 1140 + int(48 * math.sin(nx / 340.0))
        d.ellipse((nx - 14, ny - 14, nx + 14, ny + 14), fill=(52, 211, 153, 255), outline=(255, 255, 255, 220), width=3)

    f_eyebrow = font(24, bold=True)
    f_h1 = font(64, bold=True)
    f_h2 = font(48, bold=True)
    f_card_t = font(30, bold=True)
    f_body = font(27, bold=False)
    f_small = font(22, bold=True)
    f_pct = font(42, bold=True)

    # ---------------- SLIDE 1: HOOK (x = 0..1080) ----------------
    x0 = 0
    draw_pill(d, x0 + 84, 110, "APPLIEDLY · JOB SEARCH DESK", f_small, (20, 36, 62, 255), (147, 197, 253, 255), outline=(59, 130, 246, 160))
    d.text((x0 + 84, 210), "Still tracking", font=f_h1, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 286), "job apps in a", font=f_h1, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 362), "messy sheet?", font=f_h1, fill=(96, 165, 250, 255))
    d.text((x0 + 84, 470), "Tabs everywhere. Forgotten follow-ups.", font=f_body, fill=(180, 198, 224, 255))
    d.text((x0 + 84, 512), "Zero clue why interviews stopped.", font=f_body, fill=(180, 198, 224, 255))

    # Bridge card crossing seam from Slide 1 -> Slide 2 cleanly below Slide 2's rows (y = 890..1045)
    d.rounded_rectangle((x0 + 84, 620, x0 + 996, 875), radius=28, fill=(14, 24, 40, 242), outline=(59, 130, 246, 170), width=2)
    d.text((x0 + 124, 655), "What replaces the chaos:", font=f_card_t, fill=(255, 255, 255, 255))
    d.text((x0 + 124, 718), "01  Living Application Pipeline", font=f_body, fill=(216, 228, 242, 255))
    d.text((x0 + 124, 768), "02  Steerable Job Inbox & AI Cover Letters", font=f_body, fill=(216, 228, 242, 255))
    d.text((x0 + 124, 818), "03  Peer Percentiles & Diagnosis Briefing", font=f_body, fill=(52, 211, 153, 255))
    d.line([(x0 + 700, 945), (SLIDE_W + 240, 945)], fill=(59, 130, 246, 200), width=4)
    draw_pill(d, x0 + 620, 922, "SWIPE TO SEE HOW IT WORKS  →", f_small, (20, 44, 82, 255), (147, 197, 253, 255), outline=(59, 130, 246, 200))

    # ---------------- SLIDE 2: PIPELINE (x = 1080..2160) ----------------
    x0 = SLIDE_W
    d.text((x0 + 84, 110), "01 / APPLICATIONS PIPELINE", font=f_eyebrow, fill=(96, 165, 250, 255))
    d.text((x0 + 84, 165), "Every role, round,", font=f_h2, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 225), "and follow-up in one desk.", font=f_h2, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 305), "Catch overdue follow-ups and attach your", font=f_body, fill=(180, 198, 224, 255))
    d.text((x0 + 84, 345), "exact resume & cover letter per company.", font=f_body, fill=(180, 198, 224, 255))

    rows = [
        ("Stripe · Backend Engineer", "ROUND 2 · 4D AGO", (52, 211, 153), (16, 48, 44, 255)),
        ("Linear · Product Engineer", "SCREEN · 2D AGO", (96, 165, 250), (20, 38, 68, 255)),
        ("Figma · Systems Engineer", "FOLLOW UP DUE", (245, 158, 11), (48, 32, 12, 255)),
    ]
    for idx, (role, badge, col, pill_bg) in enumerate(rows):
        ry = 435 + idx * 145
        d.rounded_rectangle((x0 + 84, ry, x0 + 996, ry + 118), radius=22, fill=(14, 24, 40, 242), outline=(*col, 140), width=2)
        d.text((x0 + 120, ry + 26), role, font=f_card_t, fill=(255, 255, 255, 255))
        draw_pill(d, x0 + 120, ry + 68, badge, font(18, bold=True), pill_bg, (*col, 255), outline=(*col, 180), h=32)

    # Seam connector crossing Slide 2 -> Slide 3
    d.line([(x0 + 700, 945), (SLIDE_W * 2 + 240, 945)], fill=(52, 211, 153, 190), width=4)
    draw_pill(d, x0 + 660, 922, "NEXT: STEERABLE MATCHING  →", f_small, (16, 40, 48, 255), (52, 211, 153, 255), outline=(52, 211, 153, 180))

    # ---------------- SLIDE 3: INBOX + COVER LETTERS (x = 2160..3240) ----------------
    x0 = SLIDE_W * 2
    d.text((x0 + 84, 110), "02 / INBOX & COVER LETTERS", font=f_eyebrow, fill=(52, 211, 153, 255))
    d.text((x0 + 84, 165), "No spray-and-pray.", font=f_h2, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 225), "Tailored letters in seconds.", font=f_h2, fill=(255, 255, 255, 255))

    # Card A: Steerable Criteria
    d.rounded_rectangle((x0 + 84, 320, x0 + 996, 610), radius=24, fill=(14, 24, 40, 242), outline=(96, 165, 250, 150), width=2)
    d.text((x0 + 120, 355), "Your Rules. Zero Spam.", font=f_card_t, fill=(255, 255, 255, 255))
    px = draw_pill(d, x0 + 120, 415, "Remote · $160k+", f_small, (24, 38, 62, 255), (147, 197, 253, 255), outline=(96, 165, 250, 140))
    draw_pill(d, px + 14, 415, "Exclude Agencies", f_small, (24, 38, 62, 255), (251, 191, 36, 255), outline=(245, 158, 11, 140))
    d.text((x0 + 120, 490), "Recommendations explain why each role fits", font=f_body, fill=(180, 198, 224, 255))
    d.text((x0 + 120, 530), "and exclude companies you reject.", font=f_body, fill=(180, 198, 224, 255))

    # Card B: Tailored Cover Letter PDF + seam connector into Slide 4
    d.rounded_rectangle((x0 + 84, 645, x0 + 996, 925), radius=24, fill=(14, 24, 40, 242), outline=(52, 211, 153, 160), width=2)
    d.text((x0 + 120, 680), "AI Cover Letter · Export PDF", font=f_card_t, fill=(52, 211, 153, 255))
    d.text((x0 + 120, 738), "Generated directly from the job you logged", font=f_body, fill=(216, 228, 242, 255))
    d.text((x0 + 120, 778), "and your saved resume in Documents.", font=f_body, fill=(216, 228, 242, 255))
    draw_pill(d, x0 + 120, 845, "TAILORED TO ROLE · READY IN SECONDS", f_small, (16, 48, 44, 255), (52, 211, 153, 255), outline=(52, 211, 153, 180))
    d.line([(x0 + 700, 1020), (SLIDE_W * 3 + 240, 1020)], fill=(96, 165, 250, 190), width=4)
    draw_pill(d, x0 + 640, 998, "NEXT: PEER PERCENTILES  →", f_small, (20, 38, 68, 255), (147, 197, 253, 255), outline=(96, 165, 250, 180))

    # ---------------- SLIDE 4: PEERS & DIAGNOSIS (x = 3240..4320) ----------------
    x0 = SLIDE_W * 3
    d.text((x0 + 84, 110), "03 / PEERS & DIAGNOSIS", font=f_eyebrow, fill=(96, 165, 250, 255))
    d.text((x0 + 84, 165), "Know what's broken", font=f_h2, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 225), "before you apply again.", font=f_h2, fill=(255, 255, 255, 255))

    gauges = [
        ("Screen Invite Rate", 72, "72nd", "Applications invited to interview", (96, 165, 250)),
        ("Funnel Progression", 64, "64th", "Advancing past 1st interview", (52, 211, 153)),
        ("Response Pacing", 92, "92nd", "Time to first response", (96, 165, 250)),
        ("Tailoring Depth", 17, "17th", "Custom letters or docs", (245, 158, 11)),
    ]
    for idx, (title, pct, pct_txt, cap, col) in enumerate(gauges):
        ci = idx % 2
        ri = idx // 2
        gx = x0 + 84 + ci * 468
        gy = 320 + ri * 340
        gw, gh = 444, 315
        d.rounded_rectangle((gx, gy, gx + gw, gy + gh), radius=24, fill=(14, 24, 40, 242), outline=(*col, 140), width=2)
        tb = d.textbbox((0, 0), title, font=font(26, bold=True))
        d.text((gx + (gw - (tb[2] - tb[0])) // 2, gy + 22), title, font=font(26, bold=True), fill=(255, 255, 255, 255))
        cx, cy, r = gx + gw // 2, gy + 150, 64
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(30, 48, 76, 255), width=12)
        d.arc((cx - r, cy - r, cx + r, cy + r), start=-90, end=-90 + int(360 * pct / 100), fill=(*col, 255), width=12)
        pb = d.textbbox((0, 0), pct_txt, font=f_pct)
        d.text((cx - (pb[2] - pb[0]) // 2, cy - 26), pct_txt, font=f_pct, fill=(*col, 255))
        cb = d.textbbox((0, 0), cap, font=font(18, bold=True))
        d.text((gx + (gw - (cb[2] - cb[0])) // 2, gy + 252), cap, font=font(18, bold=True), fill=(180, 198, 224, 255))

    # ---------------- SLIDE 5: CTA (x = 4320..5400) ----------------
    x0 = SLIDE_W * 4
    draw_pill(d, x0 + 84, 150, "START FREE · NO CREDIT CARD", f_small, (16, 48, 44, 255), (52, 211, 153, 255), outline=(52, 211, 153, 180))
    d.text((x0 + 84, 250), "Track every", font=f_h1, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 326), "application.", font=f_h1, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 412), "Land the right role.", font=f_h1, fill=(96, 165, 250, 255))

    d.rounded_rectangle((x0 + 84, 540, x0 + 996, 860), radius=28, fill=(14, 24, 40, 242), outline=(59, 130, 246, 180), width=2)
    d.text((x0 + 124, 585), "appliedly.app", font=font(56, bold=True), fill=(255, 255, 255, 255))
    d.text((x0 + 124, 670), "Web App · Desktop & Mobile Browser", font=f_body, fill=(147, 197, 253, 255))
    d.text((x0 + 124, 718), "Free pipeline tracking + AI career desk.", font=f_body, fill=(180, 198, 224, 255))
    draw_pill(d, x0 + 124, 780, "Save this post · Link in bio", f_small, (59, 130, 246, 255), (255, 255, 255, 255))

    # Slice into 5 seamless 1080x1350 PNGs + 1 LinkedIn PDF
    rgb_slides = []
    for i in range(N_SLIDES):
        crop = canvas.crop((i * SLIDE_W, 0, (i + 1) * SLIDE_W, SLIDE_H)).convert("RGB")
        out_png = os.path.join(OUT_DIR, f"slide_{i+1:02d}.png")
        crop.save(out_png, "PNG", optimize=True)
        rgb_slides.append(crop)
        print("Saved:", out_png)

    pdf_path = os.path.join(OUT_DIR, "appliedly_discovery_carousel_linkedin.pdf")
    rgb_slides[0].save(pdf_path, "PDF", resolution=144.0, save_all=True, append_images=rgb_slides[1:])
    print("Saved:", pdf_path)

    caption_path = os.path.join(OUT_DIR, "caption.txt")
    with open(caption_path, "w") as f:
        f.write(
            "Still tracking job applications in a messy spreadsheet? Swipe through to see how Appliedly "
            "keeps your pipeline, steerable job matches, tailored PDF cover letters, and peer percentiles in one calm desk.\n\n"
            "Start free at appliedly.app (link in bio on IG/TikTok).\n\n"
            "#jobsearch #jobtracker #careeradvice #interviewtips #appliedly #productivity\n"
        )
    print("Saved:", caption_path)


if __name__ == "__main__":
    main()
