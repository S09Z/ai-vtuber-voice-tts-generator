import soundfile as sf
import numpy as np

def save_wav(wav, path, sr=22050):
    # 🔥 handle ทุก case
    if isinstance(wav, list):
        wav = np.array(wav)

    elif hasattr(wav, "cpu"):
        wav = wav.cpu().numpy()

    sf.write(path, wav, sr)