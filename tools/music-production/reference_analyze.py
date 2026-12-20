#!/usr/bin/env python3
"""Open-source reference-track analyser for the title vocal mix.
Uses only ffmpeg + numpy/scipy (already on this machine). No paid plugins.
Input: any wav/mp3/m4a file (local only, analysis only, never shipped to repo).
Output: duration, RMS/peak per section, LUFS (via ffmpeg ebur128), spectral
centroid per section, pitch median via autocorrelation, stereo width, crest factor.
Usage: python3 reference_analyze.py <audiofile> [label]
"""
import subprocess, sys, json, wave, os
import numpy as np

def to_wav(path, out):
    subprocess.run(["ffmpeg","-y","-v","error","-i",path,"-ac","1","-ar","44100",out], check=True)

def ebur128(path):
    r = subprocess.run(["ffmpeg","-i",path,"-af","ebur128=framelog=verbose","-f","null","-"],
                       capture_output=True, text=True)
    txt = r.stderr
    out = {}
    for key in ("I:", "LRA:", "TP:"):
        for line in txt.splitlines():
            if key in line:
                out[key] = line.strip()
    return out

def analyse(path, label):
    tmp = "/tmp/ref_analyze.wav"
    to_wav(path, tmp)
    w = wave.open(tmp); n = w.getnframes(); sr = w.getframerate()
    d = np.frombuffer(w.readframes(n), dtype=np.int16).astype(float)/32768
    dur = n/sr
    print(f"== {label} == {path}")
    print(f"duration {dur:.2f}s  sr {sr}  overall RMS {np.sqrt(np.mean(d**2)):.4f} "
          f"({20*np.log10(max(np.sqrt(np.mean(d**2)),1e-9)):.1f} dB)  peak {np.max(np.abs(d)):.3f} "
          f"({20*np.log10(max(np.max(np.abs(d)),1e-9)):.1f} dBFS)")
    print("ebur128:", ebur128(path))
    # per 10-second sections: RMS, spectral centroid, pitch median
    for start in range(0, int(dur), 10):
        seg = d[int(start*sr):int(min(start+10, dur)*sr)]
        if len(seg) < sr: continue
        rms = np.sqrt(np.mean(seg**2))
        spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
        freqs = np.fft.rfftfreq(len(seg), 1/sr)
        centroid = float(np.sum(freqs*spec)/max(np.sum(spec), 1e-9))
        # pitch: autocorrelation on a 1s slice in the middle
        mid = seg[int(len(seg)/2):int(len(seg)/2)+sr]
        mid = mid - np.mean(mid)
        corr = np.correlate(mid, mid, mode="full")[len(mid)-1:]
        corr[:int(sr/400)] = 0  # ignore >400 Hz
        lag = int(np.argmax(corr[int(sr/400):int(sr/50)])) + int(sr/400)
        pitch = sr/lag if lag else 0
        print(f"  {start:3d}-{min(start+10,int(dur)):3d}s RMS {rms:.4f} "
              f"({20*np.log10(max(rms,1e-9)):.1f} dB) centroid {centroid:.0f} Hz pitch~{pitch:.0f} Hz")
    # crest factor + stereo width (needs original channels)
    r = subprocess.run(["ffmpeg","-y","-v","error","-i",path,"-ac","2","-ar","44100","/tmp/ref_stereo.wav"], check=True)
    w2 = wave.open("/tmp/ref_stereo.wav"); n2 = w2.getnframes()
    d2 = np.frombuffer(w2.readframes(n2), dtype=np.int16).astype(float)/32768
    if d2.ndim == 1: d2 = d2.reshape(-1,1)
    if d2.shape[1] == 2:
        mid = (d2[:,0]+d2[:,1])/2; side = (d2[:,0]-d2[:,1])/2
        print(f"  stereo: mid RMS {np.sqrt(np.mean(mid**2)):.4f} side RMS {np.sqrt(np.mean(side**2)):.4f} "
              f"width(side/mid) {np.sqrt(np.mean(side**2))/max(np.sqrt(np.mean(mid**2)),1e-9):.2f} "
              f"L-R corr {np.corrcoef(d2[:,0],d2[:,1])[0,1]:.2f}")
    print(f"  crest factor {20*np.log10(max(np.max(np.abs(d)),1e-9)/max(np.sqrt(np.mean(d**2)),1e-9)):.1f} dB")

if __name__ == "__main__":
    analyse(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.basename(sys.argv[1]))
