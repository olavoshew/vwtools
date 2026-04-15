# Demo

## Before

A 10-minute raw video file. No chapters, no subtitles, no description.

```
input/
  my-talk.mp4   (10:23, 847 MB)
```

## After

Three output files, generated in under 2 minutes.

```
output/
  subtitles.srt
  chapters.md
  description.md
```

## Example: chapters.md

```markdown
## 00:00 Intro and Setup

## 01:45 The Problem with Manual Workflows

## 04:12 Building the Automation Pipeline

## 07:30 Live Demo

## 09:50 Wrap Up and Next Steps
```

## Example: description.md

```markdown
# Building a Video Workflow Automation Tool

This talk walks through building a CLI that processes raw video into a complete
content package. Covers FFmpeg audio extraction, local Whisper transcription,
and Claude-powered content analysis.

#python #automation #cli #whisper #claude
```

## Run It Yourself

```bash
vwtools process my-talk.mp4
```
