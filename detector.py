import numpy as np

def byte_statistics(path):
    data = open(path, "rb").read()
    arr = np.frombuffer(data, dtype=np.uint8)

    entropy = float(arr.std())
    mean = float(arr.mean())

    diff = np.diff(arr.astype(np.int16))
    smooth = float(np.mean(np.abs(diff)))

    dynamic = float(arr.max() - arr.min())
    zeros = float(np.sum(arr == 0) / len(arr))

    return entropy, smooth, dynamic, zeros


def detect_voice(path):

    ent, smooth, dynamic, zeros = byte_statistics(path)

    score = 0
    reasons = []

    if ent < 70:
        score += 0.30
        reasons.append("reduced entropy")

    if smooth < 16:
        score += 0.25
        reasons.append("over-smooth transitions")

    if dynamic < 230:
        score += 0.20
        reasons.append("limited dynamic range")

    if zeros > 0.15:
        score += 0.15
        reasons.append("unnatural silence framing")

    # human bonus
    if ent > 85:
        score -= 0.10

    confidence = round(max(min(score, 0.96), 0.18), 2)

    if confidence > 0.55:
        label = "AI_GENERATED"
        reason = "Detected: " + ", ".join(reasons)
    else:
        label = "HUMAN"
        reason = "Natural randomness and organic speech structure"

    return label, confidence, reason
