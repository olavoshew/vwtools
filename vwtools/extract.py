import subprocess
from pathlib import Path


def extract_audio(video_path: str, output_dir: str) -> str:
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    stem = Path(video_path).stem
    output_path = str(Path(output_dir) / f"{stem}.wav")

    result = subprocess.run(
        [
            "ffmpeg", "-i", video_path,
            "-ar", "16000",
            "-ac", "1",
            "-c:a", "pcm_s16le",
            "-y",
            output_path,
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise ValueError(f"FFmpeg failed (exit {result.returncode}): {result.stderr.strip()}")

    return output_path
