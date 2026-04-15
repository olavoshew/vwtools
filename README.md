# vwtools

[Screen-capture demo](https://example.com/demo-placeholder)

Raw video in, content package out. Extracts audio, transcribes with Whisper, and generates chapters, subtitles, and a YouTube description with Claude.

**Before:** A 10-minute raw video file. No metadata, no subtitles, no description.

**After:** Three output files in under 2 minutes: `subtitles.srt`, `chapters.md`, `description.md`.

## Install

### Prerequisites

- Python 3.11+
- [FFmpeg](https://ffmpeg.org/download.html) installed and on PATH
- An [Anthropic API key](https://console.anthropic.com/) (optional, only needed for `--no-description` bypass)

### Setup

```bash
git clone https://github.com/your-username/vwtools.git
cd vwtools
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e .
```

Copy `.env.example` to `.env` and add your API key:

```
ANTHROPIC_API_KEY=sk-ant-...
```

## Usage

Process a video (full pipeline):

```bash
vwtools process video.mp4
```

Use a larger Whisper model for better accuracy:

```bash
vwtools process video.mp4 --whisper-model medium
```

Skip Claude analysis (local transcription only):

```bash
vwtools process video.mp4 --no-description
```

Custom output directory:

```bash
vwtools process video.mp4 --output-dir ./my-output
```

Preview what would happen without running anything:

```bash
vwtools process video.mp4 --dry-run
```

Check version:

```bash
vwtools version
```

## Output

```
output/
  subtitles.srt      Valid SRT subtitle file from Whisper
  chapters.md        Timestamped chapter markers from Claude
  description.md     YouTube title, summary, and hashtags from Claude
```

## Tech Stack

- Python, Click, Rich
- FFmpeg (subprocess)
- OpenAI Whisper (local model)
- Anthropic Claude API
