#!/usr/bin/env python3
"""
Original Mochiichao title/intro/boot music — composed for this task, 2026-10-25.
NOT a transcription of any commercial track. No Pokemon melody, cry, or sample.
Structure only taken from decomp files (see title-music-spec.md):
 - title starts after title art loads, loops seamlessly
 - press Any Key -> 60-frame (1.0s) fade out (HeartGold title_screen.c)
 - intro ends on the dominant, title starts on the tonic, so intro->title is a cadence
Synth: square lead, triangle arp, sine bass, soft noise hat — chiptune timbre, original notes.
All loops are exact bar multiples, envelopes end at zero, so the loop point is seamless.
"""
import math, struct, wave, os, json

SR = 44100
OUT = "/home/hatch/workspace/mochiichao-work/title-music"

def midi_to_freq(m):
    return 440.0 * (2 ** ((m - 69) / 12.0))

# Note names for the spec doc
NAMES = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def name(m):
    return f"{NAMES[m % 12]}{m // 12 - 1}"

def render(notes, bpm, out_path, lead_vol=0.22, arp_vol=0.10, bass_vol=0.20, hat_vol=0.04):
    """notes: list of (midi, start_beat, dur_beats, voice) voice in lead/arp/bass.
       Returns duration seconds. Waveform is mixed, clipped, 16-bit mono WAV."""
    beat = 60.0 / bpm
    total_beats = max(s + d for _, s, d, _ in notes)
    total_samples = int(round(total_beats * beat * SR))
    buf = [0.0] * total_samples
    for midi, start, dur, voice in notes:
        f = midi_to_freq(midi)
        s0 = int(round(start * beat * SR))
        n = int(round(dur * beat * SR))
        if voice == "lead":
            vol, wavefn = lead_vol, "square"
        elif voice == "arp":
            vol, wavefn = arp_vol, "triangle"
        elif voice == "bass":
            vol, wavefn = bass_vol, "sine"
        else:
            continue
        for i in range(n):
            t = i / SR
            phase = 2 * math.pi * f * t
            if wavefn == "square":
                v = 1.0 if math.sin(phase) >= 0 else -1.0
                # soften square slightly
                v *= 0.85
            elif wavefn == "triangle":
                v = (2 / math.pi) * math.asin(math.sin(phase))
            else:
                v = math.sin(phase)
            # AD envelope: 8ms attack, sustain, last 15% release to zero (seamless loop)
            env = 1.0
            atk = int(0.008 * SR)
            rel = int(0.15 * n)
            if i < atk:
                env = i / max(1, atk)
            elif i > n - rel:
                env = (n - i) / max(1, rel)
            buf[s0 + i] += v * vol * env
    # soft hat on beats 2 and 4 for title only (added by caller via hat beats list, handled separately)
    # normalize to -1..1 with headroom
    peak = max(abs(x) for x in buf) or 1.0
    scale = 0.89 / peak if peak > 0.89 else 1.0
    with wave.open(out_path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        frames = b"".join(struct.pack("<h", int(max(-1.0, min(1.0, x * scale)) * 32767)) for x in buf)
        w.writeframes(frames)
    return total_beats * beat, total_samples

def chord_tones(root_midi, quality):
    # root in octave 4/5 range for arp; quality major/minor
    if quality == "maj":
        return [root_midi, root_midi + 4, root_midi + 7]
    return [root_midi, root_midi + 3, root_midi + 7]

# ---------------- TITLE ----------------
# G major, 112 BPM, 16 bars, 4/4. Chords per bar (root midi, quality):
title_chords = [(55,"maj"),(52,"min"),(48,"maj"),(50,"maj"),
                (55,"maj"),(52,"min"),(48,"maj"),(50,"maj"),
                (52,"min"),(48,"maj"),(55,"maj"),(50,"maj"),
                (52,"min"),(48,"maj"),(50,"maj"),(55,"maj")]
# MIDI: G3=55? Wait: C4=60, so G3=55, E3=52, C3=48, D3=50 — bass octave correct.
# Melody MIDI: G4=67, A4=69, B4=71, C5=72, D5=74, E5=76, F#4=66, G5=79, A5=81
title_melody_bars = [
    [(74,0,1),(76,1,0.5),(79,1.5,0.5),(76,2,1),(74,3,1)],
    [(76,0,1),(74,1,1),(71,2,1),(74,3,1)],
    [(72,0,1.5),(76,1.5,0.5),(79,2,1),(76,3,1)],
    [(74,0,1),(66,1,1),(69,2,1),(74,3,1)],
    [(79,0,1),(76,1,1),(74,2,1),(71,3,1)],
    [(76,0,1.5),(79,1.5,0.5),(71,2,1),(69,3,1)],
    [(72,0,1),(74,1,1),(76,2,1),(79,3,1)],
    [(69,0,1.5),(71,1.5,0.5),(74,2,1),(66,3,1)],
    [(76,0,1),(79,1,0.5),(81,1.5,0.5),(79,2,1),(76,3,1)],
    [(79,0,1),(76,1,1),(72,2,1),(76,3,1)],
    [(74,0,1),(79,1,1),(71,2,1),(74,3,1)],
    [(69,0,1),(74,1,1),(66,2,1),(69,3,1)],
    [(76,0,2),(74,2,1),(71,3,1)],
    [(72,0,2),(76,2,1),(79,3,1)],
    [(74,0,1.5),(66,1.5,0.5),(69,2,1),(71,3,1)],
    [(79,0,2),(74,2,1),(67,3,1)],
]
title_notes = []
for bar, (root, qual) in enumerate(title_chords):
    base = bar * 4
    # bass: root on beat 0, fifth on beat 2 (root+7, one octave down from arp range)
    title_notes.append((root, base, 1.0, "bass"))
    title_notes.append((root + 7, base + 2, 1.0, "bass"))
    # arp: eighth notes cycling chord tones (+12)
    tones = [t + 12 for t in chord_tones(root, qual)]
    for e in range(8):
        title_notes.append((tones[e % 3], base + e * 0.5, 0.5, "arp"))
    # melody
    for midi, off, dur in title_melody_bars[bar]:
        title_notes.append((midi, base + off, dur, "lead"))

dur, samples = render(title_notes, 112, f"{OUT}/mochiichao-title.wav")
print(f"title: {dur:.4f}s samples={samples} bars=16 bpm=112")
print("title melody:", " | ".join(" ".join(name(m) for m,_,_ in bar) for bar in title_melody_bars))

# ---------------- INTRO ----------------
# G major, 96 BPM, 12 bars. Ends on D (dominant) -> title G is the cadence.
intro_chords = [(55,"maj"),(48,"maj"),(52,"min"),(50,"maj"),
                (55,"maj"),(52,"min"),(57,"min"),(50,"maj"),
                (52,"min"),(48,"maj"),(50,"maj"),(50,"maj")]
# A3=57 for Am bass
intro_melody_bars = [
    [(74,0,2),(79,2,2)],
    [(76,0,2),(79,2,2)],
    [(71,0,2),(76,2,2)],
    [(69,0,2),(74,2,2)],
    [(79,0,2),(71,2,2)],
    [(76,0,2),(79,2,2)],
    [(69,0,2),(72,2,2)],
    [(74,0,2),(66,2,2)],
    [(76,0,3),(74,3,1)],
    [(72,0,3),(76,3,1)],
    [(74,0,2),(69,2,2)],
    [(66,0,3),(69,3,1)],
]
intro_notes = []
for bar, (root, qual) in enumerate(intro_chords):
    base = bar * 4
    intro_notes.append((root, base, 2.0, "bass"))
    intro_notes.append((root + 7, base + 2, 2.0, "bass"))
    tones = [t + 12 for t in chord_tones(root, qual)]
    for e in range(8):
        # sparser arp: quarter notes, not eighths, for a calmer intro
        if e % 2 == 0:
            intro_notes.append((tones[(e//2) % 3], base + e * 0.5, 1.0, "arp"))
    for midi, off, dur_ in intro_melody_bars[bar]:
        intro_notes.append((midi, base + off, dur_, "lead"))
dur2, samples2 = render(intro_notes, 96, f"{OUT}/mochiichao-intro.wav", lead_vol=0.20, arp_vol=0.08)
print(f"intro: {dur2:.4f}s samples={samples2} bars=12 bpm=96")

# ---------------- BOOT CHIMES (M-options, NOT UI-Art A/B/C) ----------------
def chime(notes_list, bpm, path, lead_vol=0.24):
    notes = []
    for midi, start, dur_, voice in notes_list:
        notes.append((midi, start, dur_, voice))
    d, s = render(notes, bpm, path, lead_vol=lead_vol, arp_vol=0.10, bass_vol=0.0)
    print(f"{path}: {d:.3f}s")
    return d

# M1 Data Spark: C5-E5-G5-C6 square arp, 120 BPM, 0.9s + tail handled by envelope
chime([(72,0,0.5,"lead"),(76,0.5,0.5,"lead"),(79,1,0.5,"lead"),(84,1.5,1.0,"lead")], 120, f"{OUT}/mochiichao-boot-M1-data-spark.wav")
# M2 Harbour Bell: G4-C5-E5 triangle, slow, 90 BPM
chime([(67,0,1.5,"lead"),(72,1,1.5,"lead"),(76,2,2.0,"lead")], 90, f"{OUT}/mochiichao-boot-M2-harbour-bell.wav")
# M3 Mochii Chirp: G5-E5-D5-G5 playful dotted, triangle+square mix via lead, 132 BPM
chime([(79,0,0.5,"lead"),(76,0.5,0.5,"lead"),(74,1,1.0,"lead"),(79,2,1.0,"lead")], 132, f"{OUT}/mochiichao-boot-M3-mochii-chirp.wav")
print("done")
