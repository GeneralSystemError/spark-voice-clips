# spark-voice-clips

Local TTS kit: the **NickAI voice** plus everything needed to generate new
speech on a Mac with [dots.tts](https://github.com/rednote-hilab/dots.tts)
(2B-parameter continuous autoregressive TTS). No cloud TTS anywhere - the
voice is just a reference clip and the model runs on your own hardware.

## Contents

| File | What it is |
|------|-----------|
| `NickAI_ref.wav` | The voice itself: ~15s reference clip for zero-shot voice cloning |
| `clips/datadog_pitch_nickai.wav` | Example output (43s, 48kHz mono, made on The Spark) |
| `generate.sh` | One-shot generation script for macOS (Apple Silicon) |
| `server/server.py` | The FastAPI wrapper we run on the Linux GPU box, for reference |

## Listen first

```bash
curl -LO https://raw.githubusercontent.com/GeneralSystemError/spark-voice-clips/main/clips/datadog_pitch_nickai.wav
afplay datadog_pitch_nickai.wav
```

## Generate on your Mac (Apple Silicon)

The fast path is the community **MLX port** (Metal GPU, int4 quantized
weights, supports `--ref-audio` cloning):

```bash
python3 -m venv ~/.dots-tts && source ~/.dots-tts/bin/activate
pip install "git+https://github.com/sb1992/dots-tts-mlx.git@v0.2.0"
hf download shraey/dots-tts-mlx --include "int4/*" --local-dir ./dots-tts-mlx-weights

git clone https://github.com/GeneralSystemError/spark-voice-clips.git
cd spark-voice-clips
chmod +x generate.sh
./generate.sh "Testing one two three. This voice is running locally on my Mac." hello.wav
afplay hello.wav
```

Or call the CLI directly without the script:

```bash
dots-tts --model ./dots-tts-mlx-weights/int4 \
  --text "Your sentence here" \
  --ref-audio NickAI_ref.wav \
  --language EN --out-path . --out-prefix my_clip
```

Honest notes, so nothing surprises you:
- The MLX port (`sb1992/dots-tts-mlx`) and its quantized weights
  (`shraey/dots-tts-mlx`) are community projects, not official
  rednote-hilab releases. They document ref-audio cloning and are the reason
  a Mac can run this at usable speed, but we have not test-run them on
  macOS ourselves yet.
- Official fallback: `pip install dots.tts` does support macOS, but only on
  CPU, and the model is 2B parameters - budget minutes per sentence.
- On our Linux box we run bf16 on GPU. CPU bf16 crashes with a
  `mat1 and mat2 must have the same dtype` error, so if you hit dtype trouble
  on the Mac, force fp32.
- Do not edit or re-encode `NickAI_ref.wav`; the clone quality follows it
  directly.

## Server option

`server/server.py` is the FastAPI wrapper we use on the GPU box
(`POST /synthesize` with `text`, `num_steps`, `prompt_audio`). If you would
rather hit an HTTP endpoint from the Mac than run the model locally, the
Spark already serves this on the LAN - ask me for the key.
