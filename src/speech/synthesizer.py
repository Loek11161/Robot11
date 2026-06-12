"""Text-to-speech module using OpenAI TTS."""

import sounddevice as sd
import soundfile as sf
from pathlib import Path
from datetime import datetime
from openai import OpenAI
from ..config import (
    OPENAI_API_KEY,
    TTS_MODEL,
    TTS_VOICE,
    SAMPLE_RATE,
    AUDIO_OUTPUT_DIR
)


class SpeechSynthesizer:
    """Handle text-to-speech using OpenAI TTS."""
    
    def __init__(self):
        """Initialize speech synthesizer."""
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        
    def speak(self, text: str):
        """Convert text to speech and play it."""
        if not text:
            print("⚠️  No text to speak")
            return
            
        print(f"🤖 Speaking: {text}")
        
        try:
            # Generate speech with OpenAI TTS
            response = self.client.audio.speech.create(
                model=TTS_MODEL,
                voice=TTS_VOICE,
                input=text
            )
            
            # Save to file
            timestamp = datetime.now().strftime("%H%M%S")
            audio_file = AUDIO_OUTPUT_DIR / f"output_{timestamp}.mp3"
            response.stream_to_file(audio_file)
            print(f"💾 Audio saved: {audio_file}")
            
            # Play audio through Jabra speaker
            data, samplerate = sf.read(audio_file)
            sd.play(data, samplerate)
            sd.wait()  # Wait until playback is finished
            
            print("✅ Speech completed")
            
        except Exception as e:
            print(f"❌ TTS error: {e}")
