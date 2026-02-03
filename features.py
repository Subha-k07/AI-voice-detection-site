import librosa
import numpy as np

def extract_audio_features(path):
    y, sr = librosa.load(path, sr=16000)

    mfcc = np.mean(librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13).T, axis=0)
    spectral = np.mean(librosa.feature.spectral_centroid(y=y, sr=sr))
    zcr = np.mean(librosa.feature.zero_crossing_rate(y))

    pitch = librosa.yin(y, 50, 300)
    pitch_var = np.var(pitch)

    return {
        "mfcc_mean": float(np.mean(mfcc)),
        "spectral": float(spectral),
        "zcr": float(zcr),
        "pitch_var": float(pitch_var)
    }
