import math

def expected_calibration_error(probs, labels, bins=10):
    n = len(probs)
    if n == 0:
        return 0.0
    ece = 0.0
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        idx = [i for i, p in enumerate(probs) if (lo <= p < hi) or (b == bins - 1 and p == 1.0)]
        if not idx:
            continue
        avg_conf = sum(probs[i] for i in idx) / len(idx)
        avg_acc = sum(labels[i] for i in idx) / len(idx)
        ece += (len(idx) / n) * abs(avg_acc - avg_conf)
    return round(ece, 4)

def abstain_mask(probs, low=0.35, high=0.65):
    return [low <= p <= high for p in probs]

if __name__ == "__main__":
    sample_probs = [0.92, 0.81, 0.52, 0.14, 0.48, 0.88]
    sample_labels = [1, 1, 0, 0, 1, 1]
    ece = expected_calibration_error(sample_probs, sample_labels, bins=5)
    abstains = sum(abstain_mask(sample_probs))
    print({"ece": ece, "abstain_count": abstains, "finite": math.isfinite(ece)})
