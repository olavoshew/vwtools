import pytest
from unittest.mock import patch, MagicMock

from vwtools.extract import extract_audio


class TestExtractAudio:
    def test_raises_on_nonexistent_file(self, tmp_path):
        fake_stderr = "No such file or directory"
        mock_result = MagicMock()
        mock_result.returncode = 1
        mock_result.stderr = fake_stderr

        with patch("vwtools.extract.subprocess.run", return_value=mock_result):
            with pytest.raises(ValueError, match="FFmpeg failed"):
                extract_audio("nonexistent.mp4", str(tmp_path))

    def test_returns_wav_path(self, tmp_path):
        mock_result = MagicMock()
        mock_result.returncode = 0

        with patch("vwtools.extract.subprocess.run", return_value=mock_result):
            result = extract_audio("my_video.mp4", str(tmp_path))
            assert result.endswith("my_video.wav")
