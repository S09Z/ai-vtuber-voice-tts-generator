import librosa
import numpy as np


def load_audio(path, sr=22050):
    wav, _ = librosa.load(path, sr=sr)
    return wav


def mel_spectrogram(wav, sr=22050):
    mel = librosa.feature.melspectrogram(
        y=wav,
        sr=sr,
        n_fft=1024,
        hop_length=256,
        n_mels=80
    )
    return np.log(mel + 1e-5)