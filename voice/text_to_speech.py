
from TTS.api import TTS

MODEL = "tts_models/en/vctk/vits"
tts = TTS(model_name=MODEL, progress_bar=False, gpu=False)

def tts_coqui(text, file_path="coolbot_reply.wav", speaker=None, emotion=None):
    kwargs = {}
    if speaker:
        kwargs["speaker"] = speaker
    if emotion:
        kwargs["emotion"] = emotion
    tts.tts_to_file(text=text, file_path=file_path, **kwargs)
    return file_path
