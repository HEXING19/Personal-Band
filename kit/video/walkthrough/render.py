"""Build and render a He19 narrative-comic tool walkthrough video via HyperFrames."""
import argparse
import html
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
VIDEO_SRC = REPO / "source/video"


def probe_recording(path: Path):
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration:stream=codec_type",
        "-of", "json", str(path),
    ]
    data = json.loads(subprocess.check_output(cmd, text=True))
    dur = float(data["format"]["duration"])
    has_audio = any(s.get("codec_type") == "audio" for s in data.get("streams", []))
    return dur, has_audio


def build_project(spec: dict, recording: Path, dest_dir: Path):
    rec_dur, has_audio = probe_recording(recording)
    intro_dur = float(spec.get("intro_duration", 4.2))
    trans_t = round(intro_dur - 0.2, 3)
    rec_start = intro_dur
    total_dur = math.ceil((rec_start + rec_dur + 0.4) * 10) / 10

    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(VIDEO_SRC / "gsap.min.js", dest_dir / "gsap.min.js")
    for sub in ("styles", "fonts", "assets"):
        target = dest_dir / sub
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(VIDEO_SRC / sub, target)
    shutil.copy(recording, dest_dir / "recording.mp4")

    steps = spec["steps"]
    pills_html = []
    bubbles_html = []
    sprites_html = []
    subtitles_html = []
    tweens = []
    sfx_audio = []

    for i, step in enumerate(steps):
        opacity_0 = "1" if i == 0 else "0"
        cls_active = " step-pill--active" if i == 0 else ""
        pills_html.append(
            f'<div id="pill-{i}" class="step-pill{cls_active}">{html.escape(step["label"])}</div>'
        )
        bubbles_html.append(
            f'<div id="pbub-{i}" class="presenter-bubble-copy" style="opacity:{opacity_0};" data-layout-allow-overlap>{html.escape(step["bubble"])}</div>'
        )
        extra_cls = " presenter-sprite--wide" if "buddy" in step["sprite"] else ""
        sprites_html.append(
            f'<img id="pspr-{i}" class="presenter-sprite{extra_cls}" src="assets/comic/{html.escape(step["sprite"])}" alt="{html.escape(step["label"])}" style="opacity:{opacity_0};" data-layout-ignore />'
        )
        subtitles_html.append(
            f'<div id="w2sub-{i}" class="subtitle-text w2-sub-line" style="opacity:{opacity_0};" data-layout-allow-overlap>{html.escape(step["caption"])}</div>'
        )

        cue = round(rec_start + float(step["at"]), 3)
        if i > 0:
            prev = i - 1
            tweens.append(
                f'tl.to("#pill-{prev}", {{ backgroundColor: "#FFFDF7", opacity: 0.62, duration: 0.25 }}, {cue})\n'
                f'  .to("#pill-{i}", {{ backgroundColor: "#FFAE36", opacity: 1, duration: 0.28 }}, {cue})\n'
                f'  .to("#pbub-{prev}", {{ opacity: 0, duration: 0.2 }}, {cue})\n'
                f'  .fromTo("#pbub-{i}", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "back.out(1.4)" }}, {cue + 0.08})\n'
                f'  .to("#pspr-{prev}", {{ opacity: 0, duration: 0.22 }}, {cue})\n'
                f'  .fromTo("#pspr-{i}", {{ opacity: 0, scale: 0.92, y: 16 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.34, ease: "back.out(1.4)" }}, {cue + 0.06})\n'
                f'  .to("#w2sub-{prev}", {{ opacity: 0, duration: 0.2 }}, {cue})\n'
                f'  .fromTo("#w2sub-{i}", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "power2.out" }}, {cue + 0.08});'
            )
            sfx_name = "chime.mp3" if i == len(steps) - 1 else "click.mp3"
            sfx_dur = 1.6 if sfx_name == "chime.mp3" else 0.35
            sfx_audio.append(
                f'<audio id="wsfx-{i}" src="assets/sfx/{sfx_name}" data-start="{cue}" data-duration="{sfx_dur}" data-track-index="10" data-volume="0.48"></audio>'
            )

    sfx_intro = (
        f'<audio id="wsfx-pop" src="assets/sfx/pop.mp3" data-start="0.4" data-duration="0.7" data-track-index="10" data-volume="0.45"></audio>\n    '
        f'<audio id="wsfx-whoosh" src="assets/sfx/whoosh-short.mp3" data-start="{trans_t}" data-duration="0.55" data-track-index="10" data-volume="0.5"></audio>'
    )
    all_sfx = sfx_intro + ("\n    " + "\n    ".join(sfx_audio) if sfx_audio else "")
    rec_audio_html = (
        f'<audio id="rec-audio" src="recording.mp4" data-start="{rec_start}" data-duration="{rec_dur:.3f}" data-track-index="11" data-volume="1"></audio>'
        if has_audio else ""
    )

    page = (ROOT / "template.html").read_text()
    replacements = {
        "__PAGE_TITLE__": html.escape(spec["title"]),
        "__TOTAL_DURATION__": str(total_dur),
        "__KICKER__": html.escape(spec["kicker"]),
        "__TITLE__": html.escape(spec["title"]),
        "__SUBTITLE__": html.escape(spec["subtitle"]),
        "__BUG_BADGE__": html.escape(spec["bug_badge"]),
        "__BUG_BUTTON_TEXT__": html.escape(spec["bug_button_text"]),
        "__BUG_NOTE__": html.escape(spec["bug_note"]),
        "__HOOK_BUBBLE__": html.escape(spec["hook_bubble"]),
        "__HOOK_CAPTION__": html.escape(spec["hook_caption"]),
        "__STEPS_PILLS_HTML__": "\n        ".join(pills_html),
        "__PRESENTER_BUBBLES_HTML__": "\n          ".join(bubbles_html),
        "__PRESENTER_SPRITES_HTML__": "\n          ".join(sprites_html),
        "__WINDOW_TITLE__": html.escape(spec["window_title"]),
        "__REC_START__": str(rec_start),
        "__REC_DURATION__": f"{rec_dur:.3f}",
        "__STEP_SUBTITLES_HTML__": "\n        ".join(subtitles_html),
        "__OPTIONAL_REC_AUDIO__": rec_audio_html,
        "__SFX_AUDIO_HTML__": all_sfx,
        "__TRANSITION_T__": str(trans_t),
        "__STEP_TWEENS_JS__": "\n    ".join(tweens),
    }
    for key, val in replacements.items():
        page = page.replace(key, val)
    (dest_dir / "index.html").write_text(page)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("script", type=Path)
    parser.add_argument("recording", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--project-dir", type=Path, default=None, help="Optional persistent project dir")
    parser.add_argument("--quality", default="high", choices=["draft", "standard", "high"])
    parser.add_argument("--no-render", action="store_true", help="Only assemble and run hyperframes check")
    args = parser.parse_args()

    spec = json.loads(args.script.read_text())
    recording = args.recording.resolve(strict=True)
    cli = [os.environ["HYPERFRAMES"]] if os.environ.get("HYPERFRAMES") else ["npx", "--yes", "hyperframes@0.9.104"]

    if args.project_dir:
        build_project(spec, recording, args.project_dir)
        subprocess.run([*cli, "check", str(args.project_dir), "--no-cache"], check=True)
        if not args.no_render:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run([*cli, "render", str(args.project_dir), "--quality", args.quality, "--output", str(args.output.resolve())], check=True)
    else:
        with tempfile.TemporaryDirectory(dir=args.output.resolve().parent) as tmp:
            proj = Path(tmp) / "walkthrough"
            build_project(spec, recording, proj)
            subprocess.run([*cli, "check", str(proj), "--no-cache"], check=True)
            if not args.no_render:
                args.output.parent.mkdir(parents=True, exist_ok=True)
                subprocess.run([*cli, "render", str(proj), "--quality", args.quality, "--output", str(args.output.resolve())], check=True)


if __name__ == "__main__":
    main()
