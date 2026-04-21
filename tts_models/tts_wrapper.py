import numpy as np
from TTS.api import TTS


class SimpleTTS:
    def __init__(self):
        self.tts = TTS(
            model_name="tts_models/en/ljspeech/tacotron2-DDC",
            progress_bar=False
        )

    def load(self):
        print("[INFO] Coqui TTS loaded")

    def synthesize(self, text):
        wav = self.tts.tts(text)
        wav = np.array(wav, dtype=np.float32)

        # 🔥 normalize
        wav = wav / (np.max(np.abs(wav)) + 1e-6)

        # =========================
        # 🔥 ANIME EFFECT (SAFE)
        # =========================

        # 1. pitch up (แบบ simple)
        factor = 1.2
        indices = np.round(np.arange(0, len(wav), factor))
        indices = indices[indices < len(wav)].astype(int)
        wav = wav[indices]

        # 2. padding กลับให้ยาวขึ้น (ไม่ให้เร็วเกิน)
        wav = np.interp(
            np.linspace(0, len(wav), int(len(wav) * 1.1)),
            np.arange(len(wav)),
            wav
        )

        return wav