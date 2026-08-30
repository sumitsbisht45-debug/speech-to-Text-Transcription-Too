"""Run a simple test: invoke the CLI on `example.wav` and check output is non-empty.

Usage:
    python run_test.py
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
# prefer spoken.wav if present (synthesized), fall back to example.wav
EXAMPLE = HERE / "spoken.wav" if (HERE / "spoken.wav").exists() else HERE / "example.wav"
CLI = HERE / "transcribe.py"

if not EXAMPLE.exists():
    print("Missing example.wav", file=sys.stderr)
    sys.exit(2)

cmd = [sys.executable, str(CLI), str(EXAMPLE)]
print("Running:", " ".join(cmd))
proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

if proc.returncode != 0:
    print("CLI failed:", proc.stderr, file=sys.stderr)
    sys.exit(proc.returncode)

out = proc.stdout.strip()
print("Transcription output:", out)
if not out:
    print("Transcription was empty", file=sys.stderr)
    sys.exit(1)

print("Test passed")
