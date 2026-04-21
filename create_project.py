import os

BASE = "tts-vtuber"

structure = {
    "": ["README.md", "pyproject.toml", "requirements.txt"],
    "data": ["metadata.csv"],
    "data/raw": [],
    "data/processed": [],
    "g2p": ["thai_g2p.py"],
    "accent": ["thai_to_jp.py"],
    "audio": ["features.py", "f0.py"],
    "models": ["styletts2_wrapper.py", "vocoder.py"],
    "pipeline": ["tts_pipeline.py"],
    "inference": ["synthesize.py"],
    "training": ["dataset.py", "train.py"],
    "configs": ["config.yaml"],
}

# TEMPLATES = {
#     "README.md": "# TTS VTuber Project\n",
#     "requirements.txt": "torch\ntorchaudio\nlibrosa\n",
#     "g2p/thai_g2p.py": "def g2p(text):\n    return []\n",
# }


def create():
    for folder, files in structure.items():
        dir_path = os.path.join(BASE, folder)
        os.makedirs(dir_path, exist_ok=True)

        for file in files:
            file_path = os.path.join(dir_path, file)

            if not os.path.exists(file_path):
                with open(file_path, "w") as f:
                    f.write("")
                print(f"Created: {file_path}")


if __name__ == "__main__":
    create()