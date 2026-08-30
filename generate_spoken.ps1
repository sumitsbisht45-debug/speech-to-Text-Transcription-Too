Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SetOutputToWaveFile('C:\Users\HP\Downloads\Internship2\transcribe\spoken.wav')
$s.Speak('Hello world. This is a test transcription.')
$s.Dispose()
