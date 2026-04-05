import subprocess
import sys
from pathlib import Path

# We'll provide both mock and real implementations

def pronounce_with_edge_tts(text: str, voice: str = "pt-BR-FranciscaNeural"):
    """Synthesize speech using edge-tts (if installed)."""
    try:
        import edge_tts
        output_file = Path("/tmp/target.mp3")
        communicate = edge_tts.Communicate(text, voice)
        communicate.save(str(output_file))
        # Play audio (platform dependent)
        if sys.platform == "darwin":
            subprocess.run(["afplay", str(output_file)])
        elif sys.platform == "linux":
            subprocess.run(["aplay", str(output_file)])
        return str(output_file)
    except ImportError:
        print(f"[Mock] edge-tts would say: {text}")
        return None

def transcribe_with_whisper(audio_file: str):
    """Transcribe using OpenAI Whisper (if installed)."""
    try:
        import whisper
        model = whisper.load_model("base")
        result = model.transcribe(audio_file, language="pt")
        return result["text"]
    except ImportError:
        # Mock: ask user to type what they said
        return input("Mock whisper: Type what you just said in Portuguese: ")

def pronunciation_feedback_loop(phrase: str):
    print(f"Target phrase: {phrase}")
    audio_file = pronounce_with_edge_tts(phrase)
    if audio_file:
        print("Listening to your pronunciation... (press Enter after speaking)")
        input()
        user_text = transcribe_with_whisper(audio_file)  # In real, record new file
        # Simple comparison
        if user_text.lower() == phrase.lower():
            print("✓ Excellent pronunciation!")
        else:
            print(f"✗ You said: {user_text}. Try again.")