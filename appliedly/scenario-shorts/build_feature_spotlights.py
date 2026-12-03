#!/usr/bin/env python3
"""
Build brief, UI-first feature-spotlight Shorts (NO AI video beats, 0 video API calls):
  1. Animated Appliedly UI feature card from 0.0s
  2. Usual TV-commercial outro ("Track every application. Land the right role." + appliedly.app)
  3. East Asian late-20s male creator TTS voiceover ("Introducing ... our feature to help you ... appliedly.app")
"""
import os
import subprocess

ENV = os.environ.copy()
ENV["PATH"] = os.path.expanduser("~/.local/bin") + ":" + ENV.get("PATH", "")

CARDS_SCRIPT = "/Users/enmirth/Documents/Projects/social/appliedly/scenario-shorts/render_feature_cards.py"
OUTRO_SCRIPT = "/Users/enmirth/Documents/Projects/social/appliedly/scenario-shorts/render_outro_and_captions.py"
BASE_OUT = "/Users/enmirth/Documents/Projects/social/appliedly/videos/feature-spotlights"
WORK_OUT = "/Users/enmirth/Documents/Projects/social/appliedly/scenario-shorts/out/spotlights"

VOICE_STYLE = "Conversational, crisp, confident, and helpful—like a creator demoing one clean feature."

SPOTLIGHTS = [
    {
        "slug": "01_introducing_peers_diagnosis",
        "card_type": "peers_diagnosis",
        "kicker": "PEERS & DIAGNOSIS",
        "voice_prompt": "27-year-old East Asian man speaking clear, warm, conversational English with a subtle natural East Asian cadence and relatable tech-creator energy.",
        "vo": (
            "Introducing Peers and Diagnosis, our feature to help you benchmark your invite rate, "
            "response speed, and tailoring depth against sector peers, with clear steps to fix what is broken. "
            "See where you stand at appliedly dot app. Appliedly. Track every application. Land the right role."
        ),
        "caption": "Introducing Peers & Diagnosis — see your job-search percentiles against active sector peers + a 5-section AI briefing on what to fix next. Start free at appliedly.app\n\n#jobsearch #careeradvice #analytics #appliedly #interviewtips",
    },
    {
        "slug": "02_introducing_applications",
        "card_type": "applications",
        "kicker": "APPLICATIONS PIPELINE",
        "voice_prompt": "27-year-old Southeast Asian woman speaking warm, clear, upbeat conversational English with friendly tech-creator energy.",
        "vo": (
            "Introducing Applications, our pipeline feature to help you track every role, interview round, "
            "and overdue follow-up in one calm desk instead of messy spreadsheets. "
            "Start free at appliedly dot app. Appliedly. Track every application. Land the right role."
        ),
        "caption": "Introducing Applications — track every role, interview round, and overdue follow-up in one calm desk. No more messy spreadsheets. Start free at appliedly.app\n\n#jobsearch #jobtracker #productivity #appliedly #career",
    },
    {
        "slug": "03_introducing_cover_letter",
        "card_type": "cover_letter",
        "kicker": "AI COVER LETTERS",
        "voice_prompt": "29-year-old South Asian man speaking clear, confident, conversational English with a natural Indian English cadence and helpful product-creator energy.",
        "vo": (
            "Introducing AI Cover Letters, our feature to help you turn any logged application and your saved resume "
            "into a tailored PDF cover letter in seconds. "
            "Try it at appliedly dot app. Appliedly. Track every application. Land the right role."
        ),
        "caption": "Introducing AI Cover Letters — generate a tailored PDF straight from your logged role and saved resume in seconds. Start free at appliedly.app\n\n#coverletter #jobsearch #resumetips #appliedly #careertips",
    },
    {
        "slug": "04_introducing_criteria_inbox",
        "card_type": "criteria",
        "kicker": "STEERABLE INBOX",
        "voice_prompt": "26-year-old Latina woman speaking bright, natural, conversational English with a subtle warm Hispanic cadence and relatable creator energy.",
        "vo": (
            "Introducing Steerable Recommendations, our inbox feature to help you filter out job spam "
            "and match only the roles, pay, and exclusions you set. "
            "Take control at appliedly dot app. Appliedly. Track every application. Land the right role."
        ),
        "caption": "Introducing Steerable Recommendations — set your exact role, pay, and company exclusions so your inbox never feels like spam. Start free at appliedly.app\n\n#jobsearch #remotework #career #appliedly #jobhunt",
    },
    {
        "slug": "05_introducing_briefing_insights",
        "card_type": "insights",
        "kicker": "BRIEFING INSIGHTS",
        "voice_prompt": "31-year-old British woman speaking crisp, warm, conversational English with a natural modern London accent and sharp analytical creator energy.",
        "vo": (
            "Introducing Briefing Insights, our market feature to help you check sector hiring velocity, "
            "pay quartiles, and rising skills before you apply. "
            "Explore it at appliedly dot app. Appliedly. Track every application. Land the right role."
        ),
        "caption": "Introducing Briefing Insights — sector hiring velocity, 25th-90th pay quartiles, and rising skills before you apply or negotiate. Explore at appliedly.app\n\n#salarynegotiation #jobmarket #careeradvice #appliedly #techjobs",
    },
    {
        "slug": "06_introducing_dossier",
        "card_type": "dossier",
        "kicker": "BRIEFINGS & DOSSIERS",
        "voice_prompt": "31-year-old North American man speaking relaxed, clear, conversational English with friendly tech-founder energy.",
        "vo": (
            "Introducing Briefings and Dossiers, our prep feature to help you walk into every interview "
            "with printable role fit, gate checks, and company intelligence. "
            "Prep smarter at appliedly dot app. Appliedly. Track every application. Land the right role."
        ),
        "caption": "Introducing Briefings & Dossiers — printable interview prep, role fit, and company intelligence for every round. Start free at appliedly.app\n\n#interviewprep #jobsearch #careeradvice #appliedly #jobhunt",
    },
]


def run(cmd):
    return subprocess.run(cmd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def build_one(item):
    slug = item["slug"]
    out_dir = os.path.join(BASE_OUT, slug)
    work_dir = os.path.join(WORK_OUT, slug)
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(work_dir, exist_ok=True)

    vo = os.path.join(work_dir, "voiceover.wav")
    card_mp4 = os.path.join(work_dir, "feature_card.mp4")
    outro_mp4 = os.path.join(work_dir, "beat3_outro.mp4")
    final_mp4 = os.path.join(out_dir, "video.mp4")

    print(f"[{slug}] Generating TTS...", flush=True)
    run([
        "gemini-api", "tts", item["vo"],
        "-m", "gemini-3.8-flash-tts",
        "--voice-prompt", item["voice_prompt"],
        "--style", VOICE_STYLE,
        "--out", vo,
    ])
    vo_dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", vo]))
    outro_dur = 4.6
    total_dur = round(max(vo_dur + 0.4, outro_dur + 4.5), 2)
    card_dur = round(total_dur - outro_dur, 2)

    print(f"[{slug}] Rendering UI card ({card_dur}s) + outro ({outro_dur}s)...", flush=True)
    run(["python3", CARDS_SCRIPT, item["card_type"], card_mp4, "--duration", str(card_dur)])
    run([
        "python3", OUTRO_SCRIPT, work_dir,
        "--kicker", item["kicker"],
        "--duration", str(outro_dur),
        "--cap1", "", "--cap2", "", "--cap3", "", "--cap4", "",
    ])

    filter_complex = (
        f"[0:v]trim=duration={card_dur},setpts=PTS-STARTPTS,fps=30,setsar=1[v0]; "
        f"[1:v]trim=duration={outro_dur},setpts=PTS-STARTPTS,fps=30,setsar=1[v1]; "
        f"[v0][v1]concat=n=2:v=1:a=0[vout]; "
        f"[2:a]aresample=48000,apad=whole_dur={total_dur}[aout]"
    )
    run([
        "ffmpeg", "-y",
        "-i", card_mp4, "-i", outro_mp4, "-i", vo,
        "-filter_complex", filter_complex,
        "-map", "[vout]", "-map", "[aout]",
        "-t", str(total_dur),
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        final_mp4,
    ])

    with open(os.path.join(out_dir, "caption.txt"), "w") as f:
        f.write(item["caption"])
    print(f"[{slug}] DONE -> {final_mp4} ({total_dur}s)", flush=True)


def main():
    for item in SPOTLIGHTS:
        build_one(item)
    print("ALL 6 SPOTLIGHTS DONE.")


if __name__ == "__main__":
    main()
