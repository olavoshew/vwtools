from pathlib import Path

from rich.console import Console
from rich.status import Status

from vwtools.analyser import analyse
from vwtools.extract import extract_audio
from vwtools.formatters import write_chapters, write_description, write_srt
from vwtools.transcriber import transcribe

console = Console()


async def run(video_path, options):
    output_dir = options["output_dir"]
    whisper_model = options["whisper_model"]
    no_description = options.get("no_description", False)
    dry_run = options.get("dry_run", False)

    if dry_run:
        _dry_run(video_path, output_dir, whisper_model, no_description)
        return

    with Status("[bold blue]Extracting audio...", console=console):
        audio_path = extract_audio(video_path, output_dir)
    console.print(f"[green]Audio extracted:[/green] {audio_path}")

    with Status("[bold blue]Transcribing audio...", console=console):
        result = transcribe(audio_path, whisper_model)
    segments = result.get("segments", [])
    console.print(f"[green]Transcription complete:[/green] {len(segments)} segments")

    srt_path = str(Path(output_dir) / "subtitles.srt")
    with Status("[bold blue]Writing subtitles...", console=console):
        write_srt(segments, srt_path)
    console.print(f"[green]Subtitles written:[/green] {srt_path}")

    if not no_description:
        with Status("[bold blue]Analysing with Claude...", console=console):
            analysis = await analyse(result)

        chapters_path = str(Path(output_dir) / "chapters.md")
        description_path = str(Path(output_dir) / "description.md")

        write_chapters(analysis["chapters"], chapters_path)
        console.print(f"[green]Chapters written:[/green] {chapters_path}")

        write_description(analysis["description"], description_path)
        console.print(f"[green]Description written:[/green] {description_path}")

    console.print()
    console.rule("[bold green]Done")
    console.print(f"  Subtitles: {srt_path}")
    if not no_description:
        console.print(f"  Chapters:  {chapters_path}")
        console.print(f"  Description: {description_path}")


def _dry_run(video_path, output_dir, whisper_model, no_description):
    stem = Path(video_path).stem
    audio_path = str(Path(output_dir) / f"{stem}.wav")
    console.print(f"[yellow]Would extract audio to[/yellow] {audio_path}")
    console.print(f"[yellow]Would transcribe with model[/yellow] {whisper_model}")
    files = ["subtitles.srt"]
    if not no_description:
        files.extend(["chapters.md", "description.md"])
    console.print(f"[yellow]Would write {len(files)} files to[/yellow] {output_dir}")
    for f in files:
        console.print(f"  - {f}")
