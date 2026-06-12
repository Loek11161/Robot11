"""Speech recognition module using OpenAI Whisper."""

import sounddevice as sd
import soundfile as sf
import numpy as np
import sys
from pathlib import Path
from datetime import datetime
from openai import OpenAI

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from config import (
    OPENAI_API_KEY,
    WHISPER_MODEL,
    SAMPLE_RATE,
    CHANNELS,
    AUDIO_INPUT_DIR
)


class SpeechRecognizer:
    """Handle speech-to-text using OpenAI Whisper."""
    
    def __init__(self):
        """Initialize speech recognizer."""
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.is_recording = False
        self.audio_data = []
        
        # Find Jabra device
        self.audio_device = None
        devices = sd.query_devices()
        for i, device in enumerate(devices):
            if 'jabra' in device['name'].lower():
                if device['max_input_channels'] > 0:
                    self.audio_device = i
                    print(f"[AUDIO] Found Jabra input: {device['name']} (ID: {i})")
                    break
        
        if self.audio_device is None:
            print("[AUDIO] No Jabra found, using default input")
        
        # Set as default input device
        if self.audio_device is not None:
            sd.default.device = (self.audio_device, sd.default.device[1])
        
    def start_recording(self):
        """Start recording audio."""
        print("[MIC] Listening...")
        self.is_recording = True
        self.audio_data = []
        
    def stop_recording(self) -> str:
        """Stop recording and transcribe."""
        self.is_recording = False
        
        if not self.audio_data:
            print("[ERROR] No audio recorded")
            return ""
            
        # Save audio to file
        timestamp = datetime.now().strftime("%H%M%S")
        audio_file = AUDIO_INPUT_DIR / f"input_{timestamp}.wav"
        
        audio_array = np.concatenate(self.audio_data)
        sf.write(audio_file, audio_array, SAMPLE_RATE)
        print(f"[SAVE] Audio saved: {audio_file}")
        
        # Transcribe with Whisper
        try:
            with open(audio_file, "rb") as f:
                transcript = self.client.audio.transcriptions.create(
                    model=WHISPER_MODEL,
                    file=f,
                    language="nl"  # Dutch
                )
            
            text = transcript.text
            print(f"[TEXT] Transcribed: {text}")
            return text
            
        except Exception as e:
            print(f"[ERROR] Transcription error: {e}")
            return ""
    
    def record_audio_chunk(self, duration: float = 0.1):
        """Record a small audio chunk (called repeatedly during recording)."""
        if not self.is_recording:
            return
            
        try:
            audio = sd.rec(
                int(duration * SAMPLE_RATE),
                samplerate=SAMPLE_RATE,
                channels=CHANNELS,
                dtype='float32',
                device=self.audio_device
            )
            sd.wait()
            self.audio_data.append(audio)
        except Exception as e:
            print(f"[ERROR] Recording error: {e}")
