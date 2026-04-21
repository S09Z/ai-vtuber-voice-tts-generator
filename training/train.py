from torch.utils.data import DataLoader
from training.dataset import TTSDataset


def train():
    dataset = TTSDataset("data/metadata.csv", "data/raw")
    loader = DataLoader(dataset, batch_size=4, shuffle=True)

    for batch in loader:
        print(batch)


if __name__ == "__main__":
    train()