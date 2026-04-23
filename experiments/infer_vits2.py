import sys
import os

sys.path.append(os.path.abspath("bert_vits2"))

import torch
import soundfile as sf

from infer import infer

MODEL_PATH = "bert_vits2/model.pth"
CONFIG_PATH = "bert_vits2/config.json"

TEXT = "Hello, this is a test vtuber voice"

audio = infer(
    text=TEXT,
    model_path=MODEL_PATH,
    config_path=CONFIG_PATH,
    speaker_id=0
)

sf.write("output.wav", audio, 44100)

print("Done → output.wav")