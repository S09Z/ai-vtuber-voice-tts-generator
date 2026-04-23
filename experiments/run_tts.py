from TTS.api import TTS
import soundfile as sf
import os

os.makedirs("output/debug", exist_ok=True)

tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")

text = "hello my name is vtuber"

wav = tts.tts(text)

sf.write("output/debug/tts.wav", wav, 22050)

print("[DONE] TTS generated")