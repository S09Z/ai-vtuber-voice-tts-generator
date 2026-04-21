import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pipeline.tts_pipeline import TTSPipeline
from tts_models.vocoder import save_wav

def main():
    config = {}
    pipeline = TTSPipeline(config)

    # text = "สวัสดีครับ นี่คือการทดสอบระบบ TTS ของเรา"
    text = "hello my name is vtuber"
    wav = pipeline.run(text)

    save_wav(wav, "output.wav")


if __name__ == "__main__":
    main()