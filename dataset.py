from tokenizer import CharacterTokenizer

import torch 
from torch.utils.data import Dataset, DataLoader


with open('data/input.txt', 'r', encoding='utf-8') as file:
    text = file.read()


tokenizer = CharacterTokenizer(text)
data = torch.tensor(tokenizer.encode(text),dtype=torch.long)

n1 = int(0.9 * len(data))
n2 = int(0.95 * len(data))

train_data = data[:n1]
val_data   = data[n1:n2]
test_data  = data[n2:]

class TextDataset(Dataset):
    def __init__(self, data, block_size):
        self.data = data
        self.block_size = block_size
    def __len__(self):
        return len(self.data) - self.block_size
    def __getitem__(self, idx):
        x = self.data[idx:idx+self.block_size]
        y = self.data[idx+1:idx+1+self.block_size]

        return x,y

block_size = 8

train_dataset = TextDataset(train_data,block_size)
val_dataset = TextDataset(val_data,block_size)
test_dataset = TextDataset(test_data,block_size)


train_loader = DataLoader(
    train_dataset,
    batch_size=32,
    shuffle=True
)
x, y = next(iter(train_loader))

print(x.shape)
print(y.shape)