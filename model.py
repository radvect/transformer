import torch
import torch.nn as nn
import torch.nn.functional as F


class BigramLanguageModel(nn.Module):
    def __init__(self, vocab_size):
        super().__init__()

        self.token_embedding_table = nn.Embedding(vocab_size, vocab_size)

    def forward(self, idx, targets):
        logits = self.token_embedding_table(idx)
        B, T, C = logits.shape

        logits_flat = logits.view(B * T, C)
        targets_flat = targets.view(B * T)

        loss = F.cross_entropy(logits_flat, targets_flat)

        return logits, loss

