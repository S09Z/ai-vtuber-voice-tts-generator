import soundfile as sf
import numpy as np

wav, sr = sf.read("output/debug/tts.wav")

# fake vtuber effect (MVP)
wav = wav * 0.9

sf.write("output/debug/rvc.wav", wav, sr)

print("[DONE] RVC mock complete")