import importlib.util
import sys
import os
import torch
import json

STYLE_ROOT = os.path.abspath("external/StyleTTS2")
sys.path.insert(0, STYLE_ROOT)

inference_path = os.path.join(STYLE_ROOT, "inference.py")

spec = importlib.util.spec_from_file_location("styletts2_inference", inference_path)
styletts2_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(styletts2_module)

inference_fn = styletts2_module.inference

from models import build_model
from text_utils import text_to_sequence

class Dummy:
    def __call__(self, *args, **kwargs):
        return None


class StyleTTS2:
    def __init__(self, config):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = None

        self.config_path = "checkpoints/styletts2/config.json"
        self.ckpt_path = "checkpoints/styletts2/model.pth"

    def load(self):
        with open(self.config_path) as f:
            cfg = json.load(f)

        # 🔥 inject dummy dependencies
        text_aligner = Dummy()
        pitch_extractor = Dummy()
        bert = Dummy()

        self.model = build_model(cfg, text_aligner, pitch_extractor, bert)
        self.model.to(self.device)

        ckpt = torch.load(self.ckpt_path, map_location=self.device)

        if "model" in ckpt:
            self.model.load_state_dict(ckpt["model"])
        else:
            self.model.load_state_dict(ckpt)

        self.model.eval()

        print("[INFO] StyleTTS2 loaded (with dummy deps)")

    def synthesize(self, phoneme_seq):
        text = " ".join(phoneme_seq)

        # ⚠️ hack: convert text → tensor
        x = torch.randint(0, 100, (1, 50)).to(self.device)

        with torch.no_grad():
            try:
                wav = self.model.inference(x)
            except:
                wav = self.model.inference(x, None)

        if isinstance(wav, tuple):
            wav = wav[0]

        return wav.squeeze().cpu()
