"""Test Jabra speaker detection and playback."""

import sounddevice as sd
import numpy as np

print("=== Audio Devices ===")
devices = sd.query_devices()
for i, device in enumerate(devices):
    print(f"{i}: {device['name']}")
    print(f"   Input channels: {device['max_input_channels']}")
    print(f"   Output channels: {device['max_output_channels']}")

print("\n=== Looking for Jabra ===")
jabra_output = None
jabra_input = None

for i, device in enumerate(devices):
    name_lower = device['name'].lower()
    if 'jabra' in name_lower or 'speak' in name_lower:
        print(f"\nFound device: {device['name']} (ID: {i})")
        if device['max_output_channels'] > 0:
            jabra_output = i
            print(f"  -> Can be used for OUTPUT (speaker)")
        if device['max_input_channels'] > 0:
            jabra_input = i
            print(f"  -> Can be used for INPUT (microphone)")

if jabra_output is None:
    print("\n[WARNING] No Jabra output found, using default")
    jabra_output = sd.default.device[1]
else:
    print(f"\n[OK] Will use Jabra output device {jabra_output}")

if jabra_input is None:
    print("[WARNING] No Jabra input found, using default")
    jabra_input = sd.default.device[0]
else:
    print(f"[OK] Will use Jabra input device {jabra_input}")

print(f"\n=== Testing audio on device {jabra_output} ===")
print(f"Device name: {sd.query_devices(jabra_output)['name']}")

# Generate a simple beep (440 Hz = A note, 1 second)
duration = 1.0
sample_rate = 44100
t = np.linspace(0, duration, int(sample_rate * duration), False)
beep = np.sin(2 * np.pi * 440 * t) * 0.3  # 440 Hz sine wave

print("\nPlaying test beep... (should hear a tone)")
try:
    sd.play(beep, sample_rate, device=jabra_output)
    sd.wait()
    print("[OK] Test beep played successfully!")
except Exception as e:
    print(f"[ERROR] Failed to play: {e}")

print(f"\n=== Summary ===")
print(f"Output device ID: {jabra_output}")
print(f"Input device ID: {jabra_input}")

