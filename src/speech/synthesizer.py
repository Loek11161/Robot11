"""Text-to-speech module using OpenAI TTS."""

import sounddevice as sd
import soundfile as sf
import sys
from pathlib import Path
from datetime import datetime
from openai import OpenAI

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from config import (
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
        
        # Find Jabra device
        self.audio_device = None
        devices = sd.query_devices()
        for i, device in enumerate(devices):
            if 'jabra' in device['name'].lower():
                if device['max_output_channels'] > 0:
                    self.audio_device = i
                    print(f"[AUDIO] Found Jabra output: {device['name']} (ID: {i})")
                    break
        
        if self.audio_device is None:
            print("[AUDIO] No Jabra found, using default output")
        
        # Set as default output device
        if self.audio_device is not None:
            sd.default.device = (sd.default.device[0], self.audio_device)
        
    def speak(self, text: str):
        """Convert text to speech and play it."""
        if not text:
            print("[WARN]  No text to speak")
            return
            
        print(f"[ROBOT] Speaking: {text}")
        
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
            print(f"[SAVE] Audio saved: {audio_file}")
            
            # Play audio through specified device (Jabra or default)
            data, samplerate = sf.read(audio_file)
            print(f"[AUDIO] Playing on device: {self.audio_device}")
            sd.play(data, samplerate, device=self.audio_device)
            sd.wait()  # Wait until playback is finished
            
            print("[OK] Speech completed")
            
        except Exception as e:
            print(f"[ERROR] TTS error: {e}")
