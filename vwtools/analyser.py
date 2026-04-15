import json
import os

import anthropic


ANALYSIS_PROMPT = """Analyse this video transcript and return a JSON object with exactly this structure:
{
  "chapters": [{"timestamp": "MM:SS", "title": "Chapter title"}],
  "thumbnail_moments": [{"timestamp": "MM:SS", "description": "Why this moment works as a thumbnail"}],
  "description": {"title": "Video title", "summary": "2-3 sentence summary", "hashtags": ["#tag1", "#tag2"]}
}

Rules:
- Chapters should mark major topic shifts. First chapter must start at 00:00.
- Pick 2-3 thumbnail moments that are visually interesting or emotionally engaging.
- Keep the summary concise and the title catchy.
- Return ONLY valid JSON, no markdown fences, no extra text.

Transcript:
"""


async def analyse(transcript: dict) -> dict:
    client = anthropic.AsyncAnthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    text = transcript.get("text", "")

    message = await client.messages.create(
        model="claude-3-5-haiku-latest",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": ANALYSIS_PROMPT + text},
        ],
    )

    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    return json.loads(raw)
