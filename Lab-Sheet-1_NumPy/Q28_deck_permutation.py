"""Q28: Generate a random permutation of a deck of 52 cards and deal the first 5 as a hand."""
import numpy as np
import sys

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
deck = [f"{rank} of {suit}" for suit in suits for rank in ranks]
shuffled_indices = np.random.permutation(52)
hand = [deck[i] for i in shuffled_indices[:5]]
print("Five-card hand:")
for card in hand:
    print(card)
