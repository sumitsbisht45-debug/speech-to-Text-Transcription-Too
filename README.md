# Simple Speech-to-Text Transcription Tool

This small utility transcribes audio files to text using the `SpeechRecognition` Python library and (by default) Google's free Web Speech API. It supports common formats (WAV, MP3, FLAC) by using `pydub` to convert to WAV when needed.

Prerequisites:

- Python 3.8+
- `ffmpeg` installed and on your PATH (required by `pydub` for non-WAV inputs)

Install dependencies:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Usage:

```bash
python transcribe.py path/to/audio.mp3
# write output to file
python transcribe.py path/to/audio.wav -o transcript.txt
```

Notes:
- The default recognizer uses Google's Web Speech API which requires an internet connection. For offline usage, install `pocketsphinx` and modify `transcribe.py` to call `recognize_sphinx` instead of `recognize_google`.
- This is a minimal example intended for small files and quick tests.
