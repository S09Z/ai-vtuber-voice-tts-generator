import sys
import os

sys.path.append(os.path.abspath("../bert_vits2"))

from infer import infer

text = "สวัสดีค่ะ วันนี้เป็นวันที่น่ารักมากเลยนะ"

audio = infer(
    text=text,
    model_path="../bert_vits2/pretrained_models/your_model/G.pth",
    config_path="../bert_vits2/pretrained_models/your_model/config.json",
    speaker_id=0,
)

import soundfile as sf
sf.write("../output/output.wav", audio, 44100)