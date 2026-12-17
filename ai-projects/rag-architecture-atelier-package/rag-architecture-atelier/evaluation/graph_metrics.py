def triple_prf(predicted, gold):
    p, g = set(map(tuple, predicted)), set(map(tuple, gold))
    tp = len(p & g)
    prec = tp / len(p) if p else 0.0
    rec = tp / len(g) if g else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return {"precision": prec, "recall": rec, "f1": f1, "missing": sorted(g - p), "extra": sorted(p - g)}
