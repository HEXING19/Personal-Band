"""Render the character lead-in and join the user's recording, retaining its audio."""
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

def run(args):
    subprocess.run([str(arg) for arg in args], check=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("script", type=Path)
    parser.add_argument("recording", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    spec = json.loads(args.script.read_text())
    cues = {}
    for name in ("look", "reach", "press", "zoom"):
        if spec.get(name) is not None:
            cues[name] = float(spec[name])
    times = list(cues.values())
    if not all(math.isfinite(n) and n >= 0 for n in times) or times != sorted(times) or "zoom" not in cues:
        parser.error("动作时间须为递增的非负秒数")
    duration = math.ceil((cues["zoom"] + .67) * 30) / 30
    source = args.recording.resolve(strict=True)
    target = args.output.resolve()
    if target == source:
        parser.error("输出与输入需要不同路径")
    target.parent.mkdir(parents=True, exist_ok=True)
    fit = "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1"
    cli = [os.environ["HYPERFRAMES"]] if os.environ.get("HYPERFRAMES") else ["npx","--yes","hyperframes@0.7.106"]
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        project = Path(temp)
        shutil.copytree(ROOT / "layers", project / "layers")
        shutil.copy(ROOT.parents[2] / "source/video/gsap.min.js", project)
        run(["ffmpeg","-loglevel","error","-i",source,"-vf",fit,"-frames:v","1",project/"screen.png"])
        template = (ROOT / "scene.html").read_text().replace("__END__", str(duration))
        for name in ("look", "reach", "press", "zoom"):
            marker = "__" + name.upper() + "__"
            if name in cues:
                template = template.replace(marker, str(cues[name]))
            else:
                template = "\n".join(line for line in template.splitlines() if marker not in line)
        (project/"index.html").write_text(template.replace("__TITLE__",html.escape(spec["title"])))
        intro = project/"intro.mp4"
        run([*cli,"render",project,"-o",intro,"--fps","30","--workers","1","--no-best-effort"])
        out = project/"result.mp4"
        run(["ffmpeg","-loglevel","error","-i",intro,"-i",source,"-filter_complex",
             f"[0:v]fps=30,setsar=1[i];[1:v]{fit},fps=30[r];[i][r]concat=n=2:v=1:a=0[v]",
             "-map","[v]","-map","1:a:0?","-af",f"adelay={round(duration*1000)}:all=1",
             "-c:a","aac","-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",out])
        os.replace(out,target)

if __name__ == "__main__":
    main()
