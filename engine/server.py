import os
import uuid
import textwrap
import subprocess
from pathlib import Path
from typing import Literal

from fastmcp import FastMCP
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(os.getenv("AUTO_MESIN_HOME", "./auto-mesin-data")).resolve()
OUT = ROOT / "renders"
OUT.mkdir(parents=True, exist_ok=True)
WIDTHS = {"9:16": (720, 1280), "16:9": (1280, 720), "1:1": (900, 900)}
FPS = 24
mcp = FastMCP("Auto Mesin Video Renderer")


def _font(size: int):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size=size)
    return ImageFont.load_default()


def _wrap(draw, text, font, max_width):
    words = str(text).split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textbbox((0, 0), trial, font=font)[2] <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def _render(payload):
    scenes = payload["scenes"]
    ratio = payload.get("aspect_ratio", "9:16")
    width, height = WIDTHS[ratio]
    fps = int(payload.get("fps", FPS))
    fps = max(12, min(fps, 30))
    seconds = float(payload.get("seconds_per_scene", 3))
    seconds = max(1.0, min(seconds, 12.0))
    job_id = uuid.uuid4().hex[:12]
    work = ROOT / f"work-{job_id}"
    work.mkdir(parents=True, exist_ok=False)
    frame_no = 0

    for index, scene in enumerate(scenes):
        bg = tuple(scene.get("background_rgb", [15, 23, 42]))
        if len(bg) != 3 or any(not isinstance(v, int) or v < 0 or v > 255 for v in bg):
            raise ValueError("background_rgb must be three integers from 0 to 255")
        title = str(scene.get("title", ""))[:100]
        body = str(scene.get("text", ""))[:500]
        image = Image.new("RGB", (width, height), bg)
        draw = ImageDraw.Draw(image)
        title_font = _font(max(28, int(min(width, height) * 0.055)))
        body_font = _font(max(20, int(min(width, height) * 0.032)))
        margin = int(width * 0.09)
        max_width = width - margin * 2
        title_lines = _wrap(draw, title, title_font, max_width)
        body_lines = _wrap(draw, body, body_font, max_width)
        title_heights = [draw.textbbox((0, 0), line, font=title_font)[3] + 14 for line in title_lines]
        body_heights = [draw.textbbox((0, 0), line, font=body_font)[3] + 12 for line in body_lines]
        total = sum(title_heights) + int(height * 0.035) + sum(body_heights)
        y = max(int(height * 0.12), (height - total) // 2)
        for line, line_h in zip(title_lines, title_heights):
            draw.text((margin, y), line, font=title_font, fill=(255, 255, 255))
            y += line_h
        y += int(height * 0.035)
        for line, line_h in zip(body_lines, body_heights):
            draw.text((margin, y), line, font=body_font, fill=(220, 226, 235))
            y += line_h
        # A simple scene progress marker, not a claim of generated character animation.
        bar_y = height - max(28, int(height * 0.045))
        draw.rounded_rectangle((margin, bar_y, width - margin, bar_y + 8), radius=4, fill=(70, 80, 100))
        progress = int((index + 1) / len(scenes) * (width - margin * 2))
        draw.rounded_rectangle((margin, bar_y, margin + progress, bar_y + 8), radius=4, fill=(70, 180, 255))
        count = max(1, round(seconds * fps))
        for _ in range(count):
            image.save(work / f"frame_{frame_no:06d}.png", optimize=False)
            frame_no += 1

    output = OUT / f"{job_id}.mp4"
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-framerate", str(fps), "-i", str(work / "frame_%06d.png"),
        "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(output),
    ]
    try:
        subprocess.run(cmd, check=True, timeout=1800)
    finally:
        for frame in work.glob("*.png"):
            frame.unlink(missing_ok=True)
        work.rmdir()
    return job_id, output, round(frame_no / fps, 2), width, height


@mcp.tool()
def engine_status() -> dict:
    """Check whether the Auto Mesin renderer and its dependencies are ready."""
    def version(command):
        try:
            result = subprocess.run(command, capture_output=True, text=True, timeout=10)
            return (result.stdout or result.stderr).splitlines()[0][:160]
        except Exception as exc:
            return f"unavailable: {exc}"
    return {
        "engine": "Auto Mesin starter renderer",
        "ffmpeg": version(["ffmpeg", "-version"]),
        "blender": version(["blender", "--version"]),
        "renderer": "scene-based kinetic typography MP4",
        "output_directory": str(OUT),
        "note": "Blender is detected separately; this starter renderer does not yet create Blender scenes."
    }


@mcp.tool()
def render_video(
    title: str,
    scenes: list[dict],
    aspect_ratio: Literal["9:16", "16:9", "1:1"] = "9:16",
    seconds_per_scene: float = 3,
    fps: int = 24,
) -> dict:
    """Render a text-led MP4 from a list of scenes. Each scene needs title and text; optional background_rgb is [R,G,B]."""
    if not title.strip():
        raise ValueError("title is required")
    if not scenes or len(scenes) > 40:
        raise ValueError("Provide between 1 and 40 scenes")
    normalized = []
    for scene in scenes:
        if not isinstance(scene, dict):
            raise ValueError("Each scene must be an object")
        normalized.append({
            "title": str(scene.get("title", ""))[:100],
            "text": str(scene.get("text", ""))[:500],
            "background_rgb": scene.get("background_rgb", [15, 23, 42]),
        })
    job_id, output, duration, width, height = _render({
        "scenes": normalized,
        "aspect_ratio": aspect_ratio,
        "seconds_per_scene": seconds_per_scene,
        "fps": fps,
    })
    return {
        "status": "completed",
        "job_id": job_id,
        "title": title[:120],
        "file": str(output),
        "duration_seconds": duration,
        "resolution": f"{width}x{height}",
        "format": "mp4",
        "note": "This is a kinetic-typography starter render, not AI-generated character footage."
    }


if __name__ == "__main__":
    # Keep this service on a private network until an authenticated HTTPS gateway is configured.
    mcp.run(transport="http", host=os.getenv("MCP_HOST", "127.0.0.1"), port=int(os.getenv("MCP_PORT", "8000")))
