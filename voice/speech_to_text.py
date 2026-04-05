import os
import whisper

# Load the model only once to keep it fast
# "base" is a good balance between speed and quality
model = None

def stt_whisper(audio_path: str) -> str:
    global model
    if not os.path.isfile(audio_path):
        return f"[Error] Audio file not found: {audio_path}"

    try:
        # Lazy loading of model
        if model is None:
            print("[STT] Loading Whisper model (one-time setup)...")
            model = whisper.load_model("base")
            print("[STT] Model loaded! ✅")

        # Transcribe the audio
        result = model.transcribe(audio_path)
        transcript = result.get("text", "").strip()
        
        return transcript

    except Exception as e:
        return f"[Error] Transcription failed: {str(e)}"

# Keep old name as alias for backward compatibility with your other files
stt_whispercpp = stt_whisper
