import whisper


def transcribe(audio_path: str, model_name: str) -> dict:
    model = whisper.load_model(model_name)
    return model.transcribe(audio_path)
