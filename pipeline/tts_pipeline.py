from tts_models.tts_wrapper import SimpleTTS
from g2p.thai_g2p import simple_thai_g2p
from accent.thai_to_jp import thai_to_jp_accent


class TTSPipeline:
    def __init__(self, config):
        self.model = SimpleTTS()
        self.model.load()

    def run(self, text: str):
        text_input = "hello Ravy, how are you?"  # 🔥 FIX สำคัญ

        wav = self.model.synthesize(text_input)

        return wav

        # phonemes = simple_thai_g2p(text)
        # jp_phonemes = thai_to_jp_accent(phonemes)

        # # 🔥 FIX สำคัญ
        # text_input = " ".join(jp_phonemes)

        # wav = self.model.synthesize(text_input)
        # return wav