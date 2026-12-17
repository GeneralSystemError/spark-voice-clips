from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse
import tempfile, os, shutil, soundfile as sf
from pathlib import Path

app = FastAPI(title="dots.tts API")
runtime = None
MODEL_NAME = os.environ.get("DOTS_MODEL", "rednote-hilab/dots.tts-mf")
OUTPUT_DIR = Path("/output")

@app.on_event("startup")
async def load_model():
    global runtime
    try:
        from dots_tts.runtime import DotsTtsRuntime
        runtime = DotsTtsRuntime.from_pretrained(MODEL_NAME)
        print(f"Model loaded: {MODEL_NAME}")
    except Exception as e:
        print(f"Model load failed: {e}")

@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL_NAME, "loaded": runtime is not None}

@app.post("/synthesize")
async def synthesize(
    text: str = Form(...),
    num_steps: int = Form(4),
    prompt_audio: UploadFile = File(None),
    prompt_text: str = Form(None),
):
    if runtime is None:
        return JSONResponse({"error": "Model not loaded"}, status_code=503)

    OUTPUT_DIR.mkdir(exist_ok=True)
    out_path = OUTPUT_DIR / "output.wav"

    kwargs = dict(text=text, num_steps=num_steps)

    tmp_path = None
    if prompt_audio:
        tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        shutil.copyfileobj(prompt_audio.file, tmp)
        tmp.close()
        tmp_path = tmp.name
        kwargs["prompt_audio_path"] = tmp_path
        if prompt_text:
            kwargs["prompt_text"] = prompt_text

    result = runtime.generate(**kwargs)
    sf.write(str(out_path), result["audio"].float().cpu().squeeze().numpy(), result["sample_rate"])

    if tmp_path:
        os.unlink(tmp_path)

    return FileResponse(str(out_path), media_type="audio/wav", filename="output.wav")
