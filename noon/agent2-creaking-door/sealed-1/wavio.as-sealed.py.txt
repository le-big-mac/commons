"""wavio.py -- read a 16-bit mono wav file as floats in -1..1 (the files are made by ffmpeg from the found recordings)."""
import wave
import numpy as np
def read(path):
    w = wave.open(path, 'rb'); assert w.getsampwidth() == 2, 'not 16-bit'; n = w.getnframes(); sr = w.getframerate(); ch = w.getnchannels()
    x = np.frombuffer(w.readframes(n), dtype='<i2').astype(float) / 32768.0; w.close()
    if ch > 1: x = x.reshape(-1, ch).mean(axis=1)
    return sr, x
def write(path, sr, x):
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
