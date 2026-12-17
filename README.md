# spark-voice-clips

Voice clips generated locally on The Spark (NVIDIA GB10 DGX) using
[dots.tts](https://github.com/rednote-hilab/dots.tts) with voice-clone
reference prompts. No cloud TTS was used.

## Clips

| File | Voice | Topic | Length |
|------|-------|-------|--------|
| `clips/datadog_pitch_nickai.wav` | NickAI narrator | Datadog sales pitch | 43s, 48kHz mono |

## Using on macOS

```bash
git clone https://github.com/GeneralSystemError/spark-voice-clips.git
# or grab just one file:
curl -LO https://raw.githubusercontent.com/GeneralSystemError/spark-voice-clips/main/clips/datadog_pitch_nickai.wav
afplay datadog_pitch_nickai.wav
```

Format is standard WAV (PCM mono 48000 Hz) - plays everywhere, imports into
Keynote, QuickTime, ffmpeg, anything.
