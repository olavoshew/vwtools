from pathlib import Path


def write_srt(segments: list, output_path: str):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    lines = []
    for i, seg in enumerate(segments, start=1):
        start = _format_srt_time(seg["start"])
        end = _format_srt_time(seg["end"])
        text = seg["text"].strip()
        lines.append(f"{i}")
        lines.append(f"{start} --> {end}")
        lines.append(text)
        lines.append("")
    Path(output_path).write_text("\n".join(lines), encoding="utf-8")


def write_chapters(chapters: list, output_path: str):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    lines = []
    for ch in chapters:
        lines.append(f"## {ch['timestamp']} {ch['title']}")
    Path(output_path).write_text("\n\n".join(lines) + "\n", encoding="utf-8")


def write_description(description: dict, output_path: str):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    title = description.get("title", "")
    summary = description.get("summary", "")
    hashtags = description.get("hashtags", [])
    lines = [
        f"# {title}",
        "",
        summary,
        "",
        " ".join(hashtags),
        "",
    ]
    Path(output_path).write_text("\n".join(lines), encoding="utf-8")


def _format_srt_time(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int((seconds - int(seconds)) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
