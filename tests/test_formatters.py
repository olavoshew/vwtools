from vwtools.formatters import write_srt, write_chapters, write_description


MOCK_SEGMENTS = [
    {"start": 0.0, "end": 2.5, "text": " Hello world"},
    {"start": 2.5, "end": 5.12, "text": " Testing subtitles"},
    {"start": 5.12, "end": 61.0, "text": " One minute mark"},
]

MOCK_CHAPTERS = [
    {"timestamp": "00:00", "title": "Intro"},
    {"timestamp": "02:30", "title": "Main Topic"},
    {"timestamp": "08:15", "title": "Wrap Up"},
]

MOCK_DESCRIPTION = {
    "title": "My Test Video",
    "summary": "A short test video about testing.",
    "hashtags": ["#test", "#demo", "#python"],
}


class TestWriteSrt:
    def test_produces_valid_srt(self, tmp_path):
        path = str(tmp_path / "test.srt")
        write_srt(MOCK_SEGMENTS, path)
        content = open(path, encoding="utf-8").read()

        assert "1\n00:00:00,000 --> 00:00:02,500\nHello world" in content
        assert "2\n00:00:02,500 --> 00:00:05,120\nTesting subtitles" in content
        assert "3\n00:00:05,120 --> 00:01:01,000\nOne minute mark" in content

    def test_sequential_numbering(self, tmp_path):
        path = str(tmp_path / "test.srt")
        write_srt(MOCK_SEGMENTS, path)
        content = open(path, encoding="utf-8").read()
        lines = content.strip().split("\n")
        numbers = [l for l in lines if l.strip().isdigit()]
        assert numbers == ["1", "2", "3"]

    def test_empty_segments(self, tmp_path):
        path = str(tmp_path / "empty.srt")
        write_srt([], path)
        content = open(path, encoding="utf-8").read()
        assert content == ""


class TestWriteChapters:
    def test_produces_correct_markdown(self, tmp_path):
        path = str(tmp_path / "chapters.md")
        write_chapters(MOCK_CHAPTERS, path)
        content = open(path, encoding="utf-8").read()

        assert "## 00:00 Intro" in content
        assert "## 02:30 Main Topic" in content
        assert "## 08:15 Wrap Up" in content

    def test_chapters_separated_by_blank_lines(self, tmp_path):
        path = str(tmp_path / "chapters.md")
        write_chapters(MOCK_CHAPTERS, path)
        content = open(path, encoding="utf-8").read()
        assert "\n\n## " in content

    def test_single_chapter(self, tmp_path):
        path = str(tmp_path / "chapters.md")
        write_chapters([{"timestamp": "00:00", "title": "Solo"}], path)
        content = open(path, encoding="utf-8").read()
        assert content.strip() == "## 00:00 Solo"


class TestWriteDescription:
    def test_produces_correct_markdown(self, tmp_path):
        path = str(tmp_path / "description.md")
        write_description(MOCK_DESCRIPTION, path)
        content = open(path, encoding="utf-8").read()

        assert "# My Test Video" in content
        assert "A short test video about testing." in content
        assert "#test #demo #python" in content

    def test_handles_empty_hashtags(self, tmp_path):
        path = str(tmp_path / "description.md")
        desc = {"title": "No Tags", "summary": "Nothing here.", "hashtags": []}
        write_description(desc, path)
        content = open(path, encoding="utf-8").read()
        assert "# No Tags" in content
        assert "Nothing here." in content

    def test_handles_missing_fields(self, tmp_path):
        path = str(tmp_path / "description.md")
        write_description({}, path)
        content = open(path, encoding="utf-8").read()
        assert content.startswith("#")
