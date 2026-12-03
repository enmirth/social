#!/usr/bin/env python3
"""
Build 5 feature-focused continuous panoramic swipe carousels (each 5x 1080x1350 PNGs + LinkedIn PDF + caption.txt)
at $0.00 API cost for TikTok Photo Mode, Instagram Feed Carousel, Facebook Multi-Photo, and LinkedIn PDF.
"""
import os
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_OUT = "/Users/enmirth/Documents/Projects/social/appliedly/social-graphics/carousels"
SLIDE_W = 1080
SLIDE_H = 1350
N_SLIDES = 5
TOTAL_W = SLIDE_W * N_SLIDES

FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_REG
    if not os.path.exists(path):
        path = "/System/Library/Fonts/Helvetica.ttc"
    return ImageFont.truetype(path, size)


def draw_pill(d: ImageDraw.ImageDraw, x: int, y: int, text: str, f, bg, fg, outline=None, pad_x=22, h=42) -> int:
    bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    w = tw + pad_x * 2
    d.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=bg, outline=outline, width=2 if outline else 0)
    d.text((x + pad_x, y + (h - th) // 2 - 2), text, font=f, fill=fg)
    return x + w


CAROUSELS = [
    {
        "slug": "02_peers_diagnosis",
        "accent": (96, 165, 250),
        "accent2": (52, 211, 153),
        "tag": "PEERS & DIAGNOSIS",
        "hook_l1": "Getting rejected",
        "hook_l2": "with zero",
        "hook_l3": "feedback?",
        "hook_sub1": "You send 40 applications and hear nothing.",
        "hook_sub2": "Here is how to see what is actually broken.",
        "prob_title": "Guessing hurts your odds",
        "prob_bullets": [
            "Is your resume missing keywords?",
            "Are you applying too late or skipping cover letters?",
            "Without a benchmark, every tweak is a blind guess.",
        ],
        "sol_eyebrow": "02 / PEER PERCENTILES",
        "sol_title1": "See where you rank",
        "sol_title2": "against sector peers.",
        "sol_cards": [
            ("Screen Invite Rate · 72nd pctl", "Applications invited to interview", (96, 165, 250), (20, 38, 68, 255)),
            ("Response Pacing · 92nd pctl", "Time to first response (5d vs 13.5d)", (52, 211, 153), (16, 48, 44, 255)),
            ("Tailoring Depth · 17th pctl", "Applications with custom letters or docs", (245, 158, 11), (48, 32, 12, 255)),
        ],
        "proof_eyebrow": "03 / AI DIAGNOSIS BRIEFING",
        "proof_title1": "A 5-section briefing",
        "proof_title2": "in your preferred voice.",
        "proof_box_title": "Diagnosis: Fix Tailoring Depth First",
        "proof_lines": [
            "1. Tailor cover letters for priority roles",
            "2. Archive dormant 100+ day applications",
            "3. Refresh top resume summary for core skills",
        ],
        "proof_badge": "5 COMPANION VOICES · REAL DATA",
        "cta_sub": "Free peer benchmarks + 5-section diagnosis.",
        "caption": "Getting rejected with zero feedback? Swipe through to see how Appliedly benchmarks your invite rate, progression, response speed, and tailoring depth against sector peers.\n\nStart free at appliedly.app (link in bio).\n\n#jobsearch #careeradvice #interviewtips #analytics #appliedly",
    },
    {
        "slug": "03_applications_pipeline",
        "accent": (52, 211, 153),
        "accent2": (96, 165, 250),
        "tag": "APPLICATIONS PIPELINE",
        "hook_l1": "Still using a",
        "hook_l2": "spreadsheet for",
        "hook_l3": "job hunting?",
        "hook_sub1": "Broken columns. Lost links. Missed follow-ups.",
        "hook_sub2": "There is a much calmer way to run your search.",
        "prob_title": "Why spreadsheets fail fast",
        "prob_bullets": [
            "You forget which resume PDF you sent to whom.",
            "Interview prep notes live in 6 different tabs.",
            "Overdue follow-ups slip through the cracks.",
        ],
        "sol_eyebrow": "02 / LIVING PIPELINE",
        "sol_title1": "Every role, round,",
        "sol_title2": "and file in one desk.",
        "sol_cards": [
            ("Stripe · Backend Engineer", "ROUND 2 · .ICS CALENDAR READY", (52, 211, 153), (16, 48, 44, 255)),
            ("Linear · Product Engineer", "SCREEN · RESUME V4 ATTACHED", (96, 165, 250), (20, 38, 68, 255)),
            ("Figma · Systems Engineer", "FOLLOW UP DUE · 14D NO REPLY", (245, 158, 11), (48, 32, 12, 255)),
        ],
        "proof_eyebrow": "03 / HUNT PULSE",
        "proof_title1": "Real conversion stats,",
        "proof_title2": "updated automatically.",
        "proof_box_title": "Pipeline Health at a Glance",
        "proof_lines": [
            "• Track interview rate & offer rate live",
            "• Auto-spot ghosted or unfollowed roles",
            "• Download .ics interview invites in 1 click",
        ],
        "proof_badge": "CALM WEB DESK · DESKTOP & MOBILE",
        "cta_sub": "Ditch the spreadsheet. Track every role free.",
        "caption": "Still wrestling a messy job-hunt spreadsheet? Swipe to see how Appliedly keeps every application, interview round, attached file, and follow-up in one calm desk.\n\nStart free at appliedly.app\n\n#jobtracker #jobsearch #productivity #career #appliedly",
    },
    {
        "slug": "04_ai_cover_letters",
        "accent": (96, 165, 250),
        "accent2": (52, 211, 153),
        "tag": "AI COVER LETTERS",
        "hook_l1": "Stop spending",
        "hook_l2": "an hour on one",
        "hook_l3": "cover letter.",
        "hook_sub1": "Generic templates get ignored by recruiters.",
        "hook_sub2": "Writing from scratch burns out your evenings.",
        "prob_title": "The cover letter trap",
        "prob_bullets": [
            "Copy-pasting the same letter signals low effort.",
            "Rewriting every paragraph takes 45+ minutes.",
            "Formatting PDFs breaks right before you submit.",
        ],
        "sol_eyebrow": "02 / ROLE-GROUNDED AI",
        "sol_title1": "Built straight from",
        "sol_title2": "the role you logged.",
        "sol_cards": [
            ("1. Pick your logged application", "Uses exact job description & company", (96, 165, 250), (20, 38, 68, 255)),
            ("2. Pulls from your Documents", "Matches your real resume & projects", (52, 211, 153), (16, 48, 44, 255)),
            ("3. Export clean PDF in seconds", "Zero robot buzzwords · Ready to attach", (147, 197, 253), (20, 38, 68, 255)),
        ],
        "proof_eyebrow": "03 / HIGHER TAILORING DEPTH",
        "proof_title1": "Send custom letters",
        "proof_title2": "without the burnout.",
        "proof_box_title": "Ready-to-Send Tailored PDF",
        "proof_lines": [
            "• Grounded in your actual experience",
            "• Saved directly to your application row",
            "• Boosts your Tailoring Depth percentile",
        ],
        "proof_badge": "TAILORED TO ROLE · EXPORT PDF",
        "cta_sub": "Turn logged roles into tailored PDFs fast.",
        "caption": "Stop spending an hour writing each cover letter. Swipe to see how Appliedly turns your logged role + saved resume into a tailored PDF in seconds.\n\nTry it free at appliedly.app\n\n#coverletter #resumetips #jobsearch #careertips #appliedly",
    },
    {
        "slug": "05_steerable_inbox",
        "accent": (52, 211, 153),
        "accent2": (245, 158, 11),
        "tag": "STEERABLE INBOX",
        "hook_l1": "Tired of spammy",
        "hook_l2": "job boards wasting",
        "hook_l3": "your time?",
        "hook_sub1": "Wrong pay. Wrong location. Reposted agency spam.",
        "hook_sub2": "Here is what a steerable job inbox looks like.",
        "prob_title": "Why job feeds burn you out",
        "prob_bullets": [
            "Same irrelevant roles keep popping up daily.",
            "Hidden exclusions force you to scroll junk.",
            "No explanation of why a role actually fits you.",
        ],
        "sol_eyebrow": "02 / CRITERIA YOU CONTROL",
        "sol_title1": "Set your rules once.",
        "sol_title2": "Keep spray out.",
        "sol_cards": [
            ("Target Roles & Pay Floor", "Remote · $150k+ · Senior / Staff", (52, 211, 153), (16, 48, 44, 255)),
            ("Strict Exclusion Contract", "Auto-hide agencies & unfollowed firms", (245, 158, 11), (48, 32, 12, 255)),
            ("Clear Match Notes", "See exact fit & missing gates before applying", (96, 165, 250), (20, 38, 68, 255)),
        ],
        "proof_eyebrow": "03 / DOCUMENTS + INBOX",
        "proof_title1": "Pin your resume so",
        "proof_title2": "matches fit your skills.",
        "proof_box_title": "Focused Inbox, Not Noise",
        "proof_lines": [
            "• Run on a schedule or on demand",
            "• Archive or unfollow with 1 click",
            "• Move strong matches straight to Pipeline",
        ],
        "proof_badge": "ZERO SPRAY-AND-PRAY",
        "cta_sub": "Steer your job search on your own terms.",
        "caption": "Tired of spammy job feeds? Swipe to see how Appliedly's steerable inbox filters out noise, honors your exclusions, and explains why each role fits.\n\nStart free at appliedly.app\n\n#remotework #jobsearch #career #jobhunt #appliedly",
    },
    {
        "slug": "06_insights_and_dossiers",
        "accent": (96, 165, 250),
        "accent2": (52, 211, 153),
        "tag": "INSIGHTS & DOSSIERS",
        "hook_l1": "Walking into",
        "hook_l2": "interviews",
        "hook_l3": "guessing pay?",
        "hook_sub1": "Most candidates negotiate blind and prep from",
        "hook_sub2": "scattered browser tabs 10 minutes before the call.",
        "prob_title": "Flying blind costs offers",
        "prob_bullets": [
            "You do not know if your sector is hiring fast or slow.",
            "You guess salary ranges instead of using quartiles.",
            "Company research gets lost across messy notes.",
        ],
        "sol_eyebrow": "02 / BRIEFING INSIGHTS",
        "sol_title1": "Market velocity &",
        "sol_title2": "25th–90th pay quartiles.",
        "sol_cards": [
            ("30-Day Hiring Velocity", "See requisition trends & median time-to-fill", (96, 165, 250), (20, 38, 68, 255)),
            ("Skill Momentum Matrix", "Spot rising vs. cooling skills in your sector", (52, 211, 153), (16, 48, 44, 255)),
            ("Negotiation Benchmark", "Compare your target against real pay quartiles", (147, 197, 253), (20, 38, 68, 255)),
        ],
        "proof_eyebrow": "03 / PRINTABLE DOSSIERS",
        "proof_title1": "Take a clean PDF",
        "proof_title2": "into the interview room.",
        "proof_box_title": "Role Briefing & Company Dossier",
        "proof_lines": [
            "• Fit score & potential interview gates",
            "• Tailored prep questions & next steps",
            "• Exportable PDF from Saved Desk Briefings",
        ],
        "proof_badge": "PORTABLE PDF BRIEFINGS",
        "cta_sub": "Know the market. Walk in prepared.",
        "caption": "Never walk into an interview guessing pay or scrambling through tabs. Swipe to see Appliedly's Briefing Insights & Printable Company Dossiers.\n\nExplore at appliedly.app\n\n#salarynegotiation #interviewprep #jobmarket #appliedly #careeradvice",
    },
]


def render_carousel(cfg: dict) -> None:
    out_dir = os.path.join(BASE_OUT, cfg["slug"])
    os.makedirs(out_dir, exist_ok=True)
    c1 = cfg["accent"]
    c2 = cfg["accent2"]

    canvas = Image.new("RGBA", (TOTAL_W, SLIDE_H), (8, 14, 26, 255))
    d = ImageDraw.Draw(canvas)
    for gx in range(0, TOTAL_W, 90):
        d.line([(gx, 0), (gx, SLIDE_H)], fill=(20, 34, 58, 90), width=1)
    for gy in range(0, SLIDE_H, 90):
        d.line([(0, gy), (TOTAL_W, gy)], fill=(20, 34, 58, 90), width=1)

    glow_layer = Image.new("RGBA", (TOTAL_W, SLIDE_H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_layer)
    for i in range(N_SLIDES):
        col = c1 if i % 2 == 0 else c2
        cx = i * SLIDE_W + SLIDE_W // 2
        cy = 480 if i % 2 == 0 else 720
        gd.ellipse((cx - 380, cy - 380, cx + 380, cy + 380), fill=(*col, 50))
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(140))
    canvas = Image.alpha_composite(canvas, glow_layer)
    d = ImageDraw.Draw(canvas)

    # Continuous wave across all 5 slides
    pts = [(x, 1150 + int(44 * math.sin(x / 340.0))) for x in range(0, TOTAL_W + 1, 12)]
    for w, a in [(16, 30), (7, 85), (3, 220)]:
        d.line(pts, fill=(*c1, a), width=w)
    for i in range(N_SLIDES):
        nx = i * SLIDE_W + SLIDE_W // 2
        ny = 1150 + int(44 * math.sin(nx / 340.0))
        d.ellipse((nx - 14, ny - 14, nx + 14, ny + 14), fill=(*c2, 255), outline=(255, 255, 255, 220), width=3)

    f_eyebrow = font(24, bold=True)
    f_h1 = font(66, bold=True)
    f_h2 = font(48, bold=True)
    f_card_t = font(30, bold=True)
    f_body = font(27, bold=False)
    f_small = font(22, bold=True)

    # Slide 1: Hook
    x0 = 0
    draw_pill(d, x0 + 84, 110, f"APPLIEDLY · {cfg['tag']}", f_small, (20, 36, 62, 255), (147, 197, 253, 255), outline=(*c1, 170))
    d.text((x0 + 84, 215), cfg["hook_l1"], font=f_h1, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 293), cfg["hook_l2"], font=f_h1, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 371), cfg["hook_l3"], font=f_h1, fill=(*c1, 255))
    d.text((x0 + 84, 485), cfg["hook_sub1"], font=f_body, fill=(180, 198, 224, 255))
    d.text((x0 + 84, 527), cfg["hook_sub2"], font=f_body, fill=(180, 198, 224, 255))
    d.line([(x0 + 620, 940), (SLIDE_W + 240, 940)], fill=(*c1, 200), width=4)
    draw_pill(d, x0 + 580, 918, "SWIPE TO SEE THE FIX  →", f_small, (20, 44, 82, 255), (147, 197, 253, 255), outline=(*c1, 200))

    # Slide 2: Problem
    x0 = SLIDE_W
    d.text((x0 + 84, 110), "01 / THE PROBLEM", font=f_eyebrow, fill=(245, 158, 11, 255))
    d.text((x0 + 84, 165), cfg["prob_title"], font=f_h2, fill=(255, 255, 255, 255))
    for idx, b in enumerate(cfg["prob_bullets"]):
        ry = 310 + idx * 175
        d.rounded_rectangle((x0 + 84, ry, x0 + 996, ry + 135), radius=24, fill=(14, 24, 40, 242), outline=(245, 158, 11, 140), width=2)
        d.text((x0 + 124, ry + 48), f"×   {b}", font=f_body, fill=(226, 232, 240, 255))
    d.line([(x0 + 620, 940), (SLIDE_W * 2 + 240, 940)], fill=(*c2, 200), width=4)
    draw_pill(d, x0 + 620, 918, "HOW APPLIEDLY FIXES IT  →", f_small, (16, 40, 48, 255), (*c2, 255), outline=(*c2, 200))

    # Slide 3: Solution
    x0 = SLIDE_W * 2
    d.text((x0 + 84, 110), cfg["sol_eyebrow"], font=f_eyebrow, fill=(*c2, 255))
    d.text((x0 + 84, 165), cfg["sol_title1"], font=f_h2, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 225), cfg["sol_title2"], font=f_h2, fill=(255, 255, 255, 255))
    for idx, (title, sub, col, pill_bg) in enumerate(cfg["sol_cards"]):
        ry = 340 + idx * 175
        d.rounded_rectangle((x0 + 84, ry, x0 + 996, ry + 140), radius=24, fill=(14, 24, 40, 242), outline=(*col, 150), width=2)
        d.text((x0 + 122, ry + 26), title, font=f_card_t, fill=(255, 255, 255, 255))
        draw_pill(d, x0 + 122, ry + 76, sub, font(19, bold=True), pill_bg, (*col, 255), outline=(*col, 170), h=36)
    d.line([(x0 + 620, 940), (SLIDE_W * 3 + 240, 940)], fill=(*c1, 200), width=4)
    draw_pill(d, x0 + 680, 918, "REAL OUTCOME  →", f_small, (20, 38, 68, 255), (147, 197, 253, 255), outline=(*c1, 200))

    # Slide 4: Proof / Outcome
    x0 = SLIDE_W * 3
    d.text((x0 + 84, 110), cfg["proof_eyebrow"], font=f_eyebrow, fill=(*c1, 255))
    d.text((x0 + 84, 165), cfg["proof_title1"], font=f_h2, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 225), cfg["proof_title2"], font=f_h2, fill=(255, 255, 255, 255))
    d.rounded_rectangle((x0 + 84, 340, x0 + 996, 820), radius=28, fill=(14, 24, 40, 242), outline=(*c2, 160), width=2)
    d.text((x0 + 124, 385), cfg["proof_box_title"], font=f_card_t, fill=(*c2, 255))
    for idx, line in enumerate(cfg["proof_lines"]):
        d.text((x0 + 124, 470 + idx * 72), line, font=f_body, fill=(226, 232, 240, 255))
    draw_pill(d, x0 + 124, 725, cfg["proof_badge"], f_small, (16, 48, 44, 255), (*c2, 255), outline=(*c2, 180))
    d.line([(x0 + 620, 940), (SLIDE_W * 4 + 240, 940)], fill=(*c2, 200), width=4)
    draw_pill(d, x0 + 680, 918, "TRY IT FREE  →", f_small, (16, 48, 44, 255), (*c2, 255), outline=(*c2, 200))

    # Slide 5: CTA
    x0 = SLIDE_W * 4
    draw_pill(d, x0 + 84, 150, "START FREE · NO CREDIT CARD", f_small, (16, 48, 44, 255), (52, 211, 153, 255), outline=(52, 211, 153, 180))
    d.text((x0 + 84, 250), "Track every", font=f_h1, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 326), "application.", font=f_h1, fill=(255, 255, 255, 255))
    d.text((x0 + 84, 412), "Land the right role.", font=f_h1, fill=(*c1, 255))
    d.rounded_rectangle((x0 + 84, 540, x0 + 996, 860), radius=28, fill=(14, 24, 40, 242), outline=(*c1, 180), width=2)
    d.text((x0 + 124, 585), "appliedly.app", font=font(56, bold=True), fill=(255, 255, 255, 255))
    d.text((x0 + 124, 670), "Web App · Desktop & Mobile Browser", font=f_body, fill=(147, 197, 253, 255))
    d.text((x0 + 124, 718), cfg["cta_sub"], font=f_body, fill=(180, 198, 224, 255))
    draw_pill(d, x0 + 124, 780, "Save this post · Link in bio", f_small, (59, 130, 246, 255), (255, 255, 255, 255))

    rgb = []
    for i in range(N_SLIDES):
        s = canvas.crop((i * SLIDE_W, 0, (i + 1) * SLIDE_W, SLIDE_H)).convert("RGB")
        p = os.path.join(out_dir, f"slide_{i+1:02d}.png")
        s.save(p, "PNG", optimize=True)
        rgb.append(s)
    pdf_p = os.path.join(out_dir, f"{cfg['slug']}_linkedin.pdf")
    rgb[0].save(pdf_p, "PDF", resolution=144.0, save_all=True, append_images=rgb[1:])
    with open(os.path.join(out_dir, "caption.txt"), "w") as f:
        f.write(cfg["caption"] + "\n")
    print(f"Saved carousel -> {out_dir}")


if __name__ == "__main__":
    for cfg in CAROUSELS:
        render_carousel(cfg)
    print("ALL 5 FEATURE CAROUSELS DONE.")
