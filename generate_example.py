"""Generate a short example WAV file (sine tone) for testing.

Usage:
    python generate_example.py

Will create `example.wav` in the same folder.
"""
import wave
import struct
import math
from pathlib import Path

OUT = Path(__file__).with_name("example.wav")
DURATION = 3.0  # seconds
FREQ = 440.0  # A4
RATE = 44100
AMPLITUDE = 0.5  # 0.0-1.0

n_samples = int(RATE * DURATION)
with wave.open(str(OUT), 'w') as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)  # 16-bit
    wf.setframerate(RATE)

    for i in range(n_samples):
        t = i / RATE
        sample = AMPLITUDE * math.sin(2 * math.pi * FREQ * t)
        val = int(sample * 32767.0)
        data = struct.pack('<h', val)
        wf.writeframesraw(data)

    wf.writeframes(b'')

print(f"Wrote example WAV to: {OUT}")
