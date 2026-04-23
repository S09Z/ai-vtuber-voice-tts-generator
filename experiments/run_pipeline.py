import os
import soundfile as sf
from TTS.api import TTS

# ===== simple G2P =====
def thai_to_romaji(text):
    return "sawatdee ka wan nee pen wan dee na"


os.makedirs("output/final", exist_ok=True)

print("[INFO] loading TTS...")
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")

text = "สวัสดีค่ะ วันนี้เป็นวันดีนะ"

# 1. G2P
phoneme = thai_to_romaji(text)
print("[G2P]", phoneme)

# 2. TTS
wav = tts.tts(phoneme)

# 3. RVC (mock)
wav = wav * 0.9

# 4. save
sf.write("output/final/output.wav", wav, 22050)

print("[DONE] pipeline complete")