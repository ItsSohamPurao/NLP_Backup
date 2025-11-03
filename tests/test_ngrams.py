from collections import Counter
import math

# tiny back-off: compare perplexity on 1 vs 2 sentences

def perplexity(text, train):
    toks = text.split()
    uni = Counter(train.split())
    V = len(uni)
    N = len(toks)
    logp = 0.0
    for w in toks:
        logp += -math.log((uni[w] + 1) / (sum(uni.values()) + V))
    return math.exp(logp / N)


def test_perplexity_decreases_with_more_training():
    train_small = "the cat sat"
    train_big   = "the cat sat on the mat the cat sat"
    test = "the cat sat"
    assert perplexity(test, train_big) <= perplexity(test, train_small)
