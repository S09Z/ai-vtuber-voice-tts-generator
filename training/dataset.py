import os
import pandas as pd
import torch
from torch.utils.data import Dataset


class TTSDataset(Dataset):
    def __init__(self, metadata_path, audio_dir):
        self.df = pd.read_csv(metadata_path, sep="|", names=["file", "text"])
        self.audio_dir = audio_dir

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        return {
            "audio_path": os.path.join(self.audio_dir, row["file"]),
            "text": row["text"]
        }