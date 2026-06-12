"""Test Jabra with pygame mixer."""

import pygame
import numpy as np
import sounddevice as sd
import os

print("=== Setting audio environment ===")
# Force SDL to use ALSA
os.environ['SDL_AUDIODRIVER'] = 'alsa'

# List available devices first
print("\n=== Available audio devices ===")
devices = sd.query_devices()
for i, device in enumerate(devices):
    if device['max_output_channels'] > 0:
        print(f"{i}: {device['name']} (OUTPUT)")

print("\n=== Initializing pygame mixer ===")
pygame.mixer.quit()  # Make sure it's not initialized
pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)

print("Creating test beep...")
# Create a beep sound
sample_rate = 44100
duration = 1.0
frequency = 440  # A note

# Generate beep
t = np.linspace(0, duration, int(sample_rate * duration), False)
beep = np.sin(2 * np.pi * frequency * t)

# Convert to 16-bit signed integers
beep = (beep * 32767).astype(np.int16)

# Create stereo (duplicate to both channels)
stereo_beep = np.column_stack((beep, beep))

print("Playing beep with pygame...")
try:
    sound = pygame.sndarray.make_sound(stereo_beep)
    sound.play()
    pygame.time.wait(int(duration * 1000) + 100)
    print("[OK] Beep should have played!")
except Exception as e:
    print(f"[ERROR] pygame failed: {e}")

print("\n=== Testing with sounddevice directly ===")
print("Trying to play with sounddevice...")
try:
    # Try with default device
    sd.default.samplerate = 44100
    beep_float = np.sin(2 * np.pi * 440 * t) * 0.5
    print("Playing...")
    sd.play(beep_float, blocking=True)
    print("[OK] Sounddevice played!")
except Exception as e:
    print(f"[ERROR] sounddevice failed: {e}")

print("\n=== Testing ALSA directly ===")
print("Trying aplay command...")
os.system("speaker-test -t sine -f 440 -l 1 2>&1 | head -5")

print("\n=== Check volume ===")
os.system("amixer sget Master | grep 'Front Left:'")
