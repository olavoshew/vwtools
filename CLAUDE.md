# CLAUDE.md — Video Workflow Automation CLI

<!-- .claude-governance-start -->
## .claude Governance (Mandatory)

**Do NOT start coding until this boot sequence is complete.**

1. Read `c:\Code\.claude\GOVERNANCE.md` -- rules, skill resolution, boundaries
2. Read `c:\Code\.claude\skills-registry.md` -- per-project skill mappings
3. Read `c:\Code\.claude\vault\CHANGELOG.md` -- what evolved since last session

For first session on this project, also read:
4. `c:\Code\.claude\vault\04-projects\04-video-automation.md` -- current phase, session log
5. Each SKILL.md listed below
6. `c:\Code\.claude\vault\03-patterns\` -- reusable patterns from earlier projects

All rules, skill resolution, evolution protocol, and session end protocol are in GOVERNANCE.md.
<!-- .claude-governance-end -->

## Skills to Read Before Starting
```
c:\Code\Skills\antigravity-awesome-skills\skills\python-cli\SKILL.md
c:\Code\Skills\antigravity-awesome-skills\skills\click\SKILL.md
c:\Code\Skills\antigravity-awesome-skills\skills\anthropic-sdk\SKILL.md
```

## Phase 1 — Setup (~1hr)

**Goal:** `pip install -e .` works. `vwtools --help` shows commands. `.env` loads.

**Prompt:**
```
I'm building a Video Workflow Automation CLI called vwtools. It processes a video file through FFmpeg + Whisper + Claude and outputs chapters, subtitles, and a YouTube description.

Working directory: c:\Code\Portfolio\04-video-automation\

Phase 1: project setup only. No video processing yet.

Create:
1. `pyproject.toml` — Python 3.11+, entry point `vwtools = "src.cli:cli"`, dependencies: click, rich, anthropic, python-dotenv. No whisper/ffmpeg in deps yet (installed separately).
2. `.env.example` — ANTHROPIC_API_KEY=
3. `src/__init__.py` (empty)
4. `src/cli.py` — click group `cli` with two commands:
   - `process` — takes VIDEO_PATH as argument, options: --whisper-model (default: base), --output-dir (default: ./output), --no-description (flag, skip Claude)
   - `version` — prints "vwtools 0.1.0"
   Loads .env with python-dotenv at group level.
5. `src/pipeline.py` — stub async function `run(video_path, options)` that prints "Pipeline: [video_path]" and returns

Verify: `pip install -e . && vwtools --help && vwtools version`

Rules: no comments, no docstrings, no em dashes.
```

## Phase 2 — Extract + Transcribe (~3hr)

**Goal:** Audio extracted from video via FFmpeg. Text transcript + timestamps from Whisper.

**Prompt:**
```
Continue vwtools. CLI skeleton works. Phase 2: audio extraction and transcription.

Working directory: c:\Code\Portfolio\04-video-automation\

1. `src/extract.py` — function `extract_audio(video_path: str, output_dir: str) -> str`:
   - Runs FFmpeg via subprocess to extract audio to a temp .wav file in output_dir
   - Command: ffmpeg -i [input] -ar 16000 -ac 1 -c:a pcm_s16le [output.wav]
   - Raises ValueError with clear message if FFmpeg returns non-zero exit code
   - Returns path to the .wav file

2. `src/transcriber.py` — function `transcribe(audio_path: str, model_name: str) -> dict`:
   - Loads Whisper model (openai-whisper package) with the given model name
   - Returns Whisper's output dict: has "text" (full transcript) and "segments" (list with "start", "end", "text" per segment)
   - Use model.transcribe(audio_path) — no extra options

3. Update `src/pipeline.py` to call extract_audio then transcribe, print a Rich progress status for each step.

4. Add `tests/fixtures/` folder note in README — tests will need a short .mp4 or .wav file here.

Prerequisite check: what exact pip commands install openai-whisper and its torch dependency correctly on Windows?

Rules: no comments, no docstrings, no em dashes.
```

## Phase 3 — Analyse + Format (~2hr)

**Goal:** Claude produces chapters, thumbnail moments, and YT description. Three output files written.

**Prompt:**
```
Continue vwtools. Audio extraction and transcription work. Phase 3: Claude analysis and output formatting.

Working directory: c:\Code\Portfolio\04-video-automation\

1. `src/analyser.py` — async function `analyse(transcript: dict) -> dict`:
   - Calls Claude API (claude-3-5-haiku) with the transcript text
   - Returns: {"chapters": [{"timestamp": "00:00", "title": str}], "thumbnail_moments": [{"timestamp": str, "description": str}], "description": {"title": str, "summary": str, "hashtags": list[str]}}
   - Use structured output (tool_use or JSON mode)
   - Load ANTHROPIC_API_KEY from env

2. `src/formatters.py` — three functions:
   - `write_srt(segments: list, output_path: str)` — writes valid SRT format from Whisper segments
   - `write_chapters(chapters: list, output_path: str)` — writes chapters.md: "## [timestamp] [title]" per chapter
   - `write_description(description: dict, output_path: str)` — writes description.md with title, summary, hashtags

3. Update `src/pipeline.py`:
   - Call analyser.analyse() unless --no-description flag set
   - Call all three formatters, write to output_dir
   - Rich progress for each step, print final summary: paths of all 3 output files

Rules: no comments, no docstrings, no em dashes, no AI vocabulary.
```

## Phase 4 — Test + Demo (~2hr)

**Goal:** Tests pass. --dry-run works. README has before/after. GitHub public.

**Prompt:**
```
Final phase for vwtools. Full pipeline works end-to-end.

Working directory: c:\Code\Portfolio\04-video-automation\

1. `tests/test_pipeline.py` — pytest tests:
   - test that extract_audio raises ValueError on a non-existent file path
   - test that write_srt produces valid SRT format given mock Whisper segments
   - test that write_chapters produces correct markdown given mock chapters
   Mock all subprocess/Whisper/Claude calls — no real API calls in tests.

2. `tests/test_formatters.py` — test each formatter function independently with known inputs/outputs

3. Add --dry-run flag to the process command in `src/cli.py`:
   - Prints each pipeline step that WOULD run but makes no changes (no files written, no FFmpeg, no API calls)
   - Shows: "Would extract audio to [path]", "Would transcribe with model [model]", "Would write 3 files to [output_dir]"

4. `docs/DEMO.md` — before/after section: "10-minute raw video → 3 output files in under 2 minutes". Paste example chapters.md output and description.md output.

5. Update `README.md`:
   - Line 1: link to screen-capture demo (placeholder)
   - Before/after summary
   - Install instructions (FFmpeg + pip)
   - CLI usage examples from PROJECT.md

Rules: no em dashes, no AI vocabulary, no filler phrases.
```
