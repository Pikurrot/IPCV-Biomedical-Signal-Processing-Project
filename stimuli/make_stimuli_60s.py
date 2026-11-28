"""Build 60 s auditory stimuli from the source audio.
Usage: uv run --with numpy --with scipy python make_stimuli.py <dir with relax/pop/rap/scream .wav> <out dir>
Design: pure references + "calm then abrupt arousal" mixes with the switch at 30 s,
so each recording has ~30 s of baseline and ~30 s of stimulus even if the device starts late.
"""
import sys, subprocess, numpy as np
from scipy.io import wavfile
SR, DUR = 44100, 60
src, out = sys.argv[1], sys.argv[2]
N = SR*DUR

def load(name, start, dur=DUR):
    cmd = ['ffmpeg','-v','error','-ss',str(start),'-t',str(dur),'-i',f'{src}/{name}.wav',
           '-ac','2','-ar',str(SR),'-f','f32le','-']
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)
    return x.reshape(-1, 2).copy()
def rms_db(x): return 20*np.log10(np.sqrt((x**2).mean()) + 1e-12)
def level(x, db): return x * 10**((db - rms_db(x))/20)
def env(pieces):  # piecewise-linear gain envelope, pieces = [(seconds, gain), ...]
    t = np.arange(N)/SR
    return np.interp(t, [p[0] for p in pieces], [p[1] for p in pieces])[:, None]
def save(name, x):
    pk = np.abs(x).max()
    if pk > 0.89: x = x * 0.89/pk
    wavfile.write(f'{out}/{name}.wav', SR, (x*32767).astype(np.int16))
    print(f'{name:30s} RMS {rms_db(x):6.1f} dBFS  peak {20*np.log10(np.abs(x).max()+1e-12):6.1f}')

relax  = level(load('relax', 2*60), -30)
pop    = level(load('pop', 23), -18)
rap    = level(load('rap', 3*60+19), -16)
scream = level(load('scream', 30), -16)

fade = env([(0,0),(1,1),(59,1),(60,0)])
hard = env([(0,0),(0.5,1),(59.5,1),(60,0)])
T = 30.0   # switch time

# pure references
save('01_silence', np.zeros((N,2), np.float32))
save('02_relaxing', relax*fade)
save('03_pop', pop*fade)
save('04_rap', rap*hard)
save('05_screaming', scream*hard)

# calm -> abrupt stimulus at 30 s (relaxing bed stays at low level underneath)
rel_bed = env([(0,0),(1,1),(T,1),(T+0.5,0.15),(60,0.15)])
on = env([(0,0),(T-0.02,0),(T,1),(59.5,1),(60,0)])
save('06_calm_then_scream', relax*rel_bed + scream*on)
save('07_calm_then_rap',    relax*rel_bed + rap*on)
save('08_calm_then_pop',    relax*rel_bed + pop*on)

# optional escalation: 20 s calm, rap 20-40 s, scream joins abruptly at 40 s
e_bed = env([(0,0),(1,1),(20,1),(21,0.1),(60,0.1)])
e_rap = env([(0,0),(19.98,0),(20,1),(59.5,1),(60,0)])
e_scr = env([(0,0),(39.98,0),(40,0.8),(59.5,0.8),(60,0)])
save('09_escalation_rap_then_scream', relax*e_bed + rap*e_rap + scream*e_scr)
