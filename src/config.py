"""
Robot configuration settings.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
AUDIO_INPUT_DIR = PROJECT_ROOT / "audio_logs" / "input"
AUDIO_OUTPUT_DIR = PROJECT_ROOT / "audio_logs" / "output"

# Create directories if they don't exist
AUDIO_INPUT_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# OpenAI API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Audio settings
SAMPLE_RATE = 16000  # 16kHz for Whisper
CHANNELS = 1  # Mono
CHUNK_SIZE = 1024

# Speech recognition (Whisper)
WHISPER_MODEL = "whisper-1"

# Text-to-speech (OpenAI TTS)
TTS_MODEL = "tts-1"
TTS_VOICE = "onyx"  # Options: alloy, echo, fable, onyx, nova, shimmer

# Chat settings
CHAT_MODEL = "gpt-4o-mini"
CHAT_TEMPERATURE = 0.7
MAX_CHAT_HISTORY = 20

# Robot personality
ROBOT_NAME = "Galaxy Bot"
ROBOT_PERSONALITY = """You are a friendly and helpful robot assistant named Galaxy Bot.
You are running on a Raspberry Pi 5 with a touchscreen and Jabra speaker.
You have a warm, enthusiastic personality and love helping your owner Loek.
Keep your responses conversational and concise."""
