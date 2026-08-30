import argparse
import os
import tempfile
import sys

import speech_recognition as sr
from pydub import AudioSegment


def convert_to_wav(input_path: str) -> str:
    """Convert input audio file to WAV if needed and return path to WAV file.

    If input is already WAV or FLAC, returns the original path.
    """
    ext = os.path.splitext(input_path)[1].lower()
    if ext in (".wav", ".flac"):
        return input_path

    audio = AudioSegment.from_file(input_path)
    fd, out_path = tempfile.mkstemp(suffix=".wav")
    os.close(fd)
    audio.export(out_path, format="wav")
    return out_path


def transcribe_file(path: str, recognizer: sr.Recognizer = None) -> str:
    if recognizer is None:
        recognizer = sr.Recognizer()

    wav_path = convert_to_wav(path)
    try:
        with sr.AudioFile(wav_path) as source:
            audio = recognizer.record(source)

        # Use Google's free Web Speech API by default (requires internet)
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        raise RuntimeError(f"Speech API request failed: {e}")
    finally:
        # remove temporary file if we created one
        if wav_path != path and os.path.exists(wav_path):
            try:
                os.remove(wav_path)
            except OSError:
                pass


def main():
    parser = argparse.ArgumentParser(description="Transcribe an audio file to text")
    parser.add_argument("audio", help="Path to the audio file to transcribe")
    parser.add_argument("-o", "--output", help="Write transcription to this file")
    args = parser.parse_args()

    if not os.path.exists(args.audio):
        print(f"File not found: {args.audio}", file=sys.stderr)
        sys.exit(2)

    try:
        result = transcribe_file(args.audio)
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
    else:
        print(result)


if __name__ == "__main__":
    main()
