# PROJECT.md — Video Workflow Automation CLI

## Concept
A CLI tool that takes a raw video file and outputs a complete content package: auto-generated chapters, cleaned subtitles, thumbnail-moment suggestions, and a YouTube description draft.

## Target User / Problem
Video editors and solo content creators drowning in post-production admin. The back-story is authentic — built because real video workflows are slow and repetitive.

## Key Features
- Input: local video file path
- FFmpeg extracts audio track
- Whisper transcribes audio to text
- Claude analyses transcript and outputs:
  - Timestamped chapter markers
  - Suggested thumbnail moments (with timestamp + description)
  - YouTube description draft (title, summary, hashtags)
- Outputs: `.srt` subtitle file, `chapters.md`, `description.md`
- Works offline for transcription (local Whisper model) with Claude for content generation

## Tech Stack
- Python 3.11+
- FFmpeg (subprocess, must be installed separately)
- `openai-whisper` (local model) or Whisper API
- Anthropic SDK (`anthropic`)
- `click` (CLI argument handling)
- `rich` (progress display)

## CLI Interface
```bash
vwtools process video.mp4
vwtools process video.mp4 --whisper-model medium --output-dir ./output
vwtools process video.mp4 --no-description   # skip Claude, local only
```

## File Structure
```
src/
  cli.py             click CLI entry point
  pipeline.py        orchestrates extract → transcribe → analyse
  extract.py         FFmpeg audio extraction
  transcriber.py     Whisper transcription
  analyser.py        Claude API calls + prompt templates
  formatters.py      Output formatters (SRT, markdown)
tests/
  test_pipeline.py
  test_formatters.py
  fixtures/          Short test audio clips
docs/
  SETUP.md           FFmpeg install instructions per OS
  DEMO.md            Before/after example
```

## Environment Variables
```
ANTHROPIC_API_KEY=
```

## Definition of Done
- [ ] `pip install -e .` works, `vwtools --help` shows commands
- [ ] Process a 5-minute test video end-to-end locally
- [ ] All three output files generated correctly
- [ ] Tests pass on video fixture
- [ ] README includes before/after: raw video → packaged output in < 2 minutes
- [ ] GitHub repo public

## Why This Impresses Recruiters
Uniquely bridges video production expertise with automation and AI. No one else builds this specific combination. The personal story is authentic. Demonstrates pipeline thinking, subprocess handling, and Claude API integration together.

## Stand Out Further
Record a screen-capture demo: 10-minute raw recording processed live in under 2 minutes. Show all three output files at the end. This is the kind of demo people share.
