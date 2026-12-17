import math

def precision_at_k(retrieved, relevant, k):
    top = retrieved[:k]
    return sum(1 for r in top if r in relevant) / k if k else 0.0

def recall_at_k(retrieved, relevant, k):
    return sum(1 for r in set(retrieved[:k]) if r in relevant) / len(relevant) if relevant else 0.0

def hit_rate(retrieved, relevant, k):
    return 1.0 if any(r in relevant for r in retrieved[:k]) else 0.0

def reciprocal_rank(retrieved, relevant):
    for i, r in enumerate(retrieved, 1):
        if r in relevant:
            return 1.0 / i
    return 0.0

def average_precision(retrieved, relevant):
    hits, total = 0, 0.0
    for i, r in enumerate(retrieved, 1):
        if r in relevant:
            hits += 1; total += hits / i
    return total / len(relevant) if relevant else 0.0

def ndcg_at_k(retrieved, relevant, k):
    dcg = sum(1.0 / math.log2(i + 1) for i, r in enumerate(retrieved[:k], 1) if r in relevant)
    ideal = sum(1.0 / math.log2(i + 1) for i in range(1, min(len(relevant), k) + 1))
    return dcg / ideal if ideal else 0.0

def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs) if xs else 0.0
