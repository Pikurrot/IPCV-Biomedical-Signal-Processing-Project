"""Build 120 s (2 min) cyclic auditory stimuli from the source audio.
Usage: uv run --with numpy --with scipy python make_stimuli.py <dir with relax/pop/rap/scream .wav> <out dir>
Design: pure references (continuous 120 s) + mixes that CYCLE every P=30 s (4 cycles per file).
Each cycle replays the full pattern (calm -> abrupt arousal / escalation) then resets.
Sources keep advancing across cycles, so no audio is repeated.
"""
import sys, subprocess, numpy as np
from scipy.io import wavfile
SR, DUR = 44100, 120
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
scream = level(load('scream', 14), -16)

fade = env([(0,0),(1,1),(119,1),(120,0)])
hard = env([(0,0),(0.5,1),(119.5,1),(120,0)])
P = 30.0   # cycle length (s)
def cenv(pieces):  # gain envelope defined over one cycle [0,P), tiled over the whole file
    t = (np.arange(N)/SR) % P
    return np.interp(t, [p[0] for p in pieces], [p[1] for p in pieces])[:, None]

# pure references (continuous)
save('01_silence', np.zeros((N,2), np.float32))
save('02_relaxing', relax*fade)
save('03_pop', pop*fade)
save('04_rap', rap*hard)
save('05_screaming', scream*hard)

# calm (15 s) -> abrupt stimulus (15 s), repeated every 30 s; relaxing bed stays low under the stimulus
C = 15.0
bed = cenv([(0,0),(1,1),(C,1),(C+0.5,0.15),(P-0.5,0.15),(P,0)])
on  = cenv([(0,0),(C-0.02,0),(C,1),(P-0.5,1),(P,0)])
save('06_cyclic_calm_then_scream', relax*bed + scream*on)
save('07_cyclic_calm_then_rap',    relax*bed + rap*on)
save('08_cyclic_calm_then_pop',    relax*bed + pop*on)

# escalation per cycle: 10 s calm, rap 10-20 s, scream joins abruptly at 20 s, resets at 30 s
e_bed = cenv([(0,0),(1,1),(10,1),(10.5,0.1),(P-0.5,0.1),(P,0)])
e_rap = cenv([(0,0),(9.98,0),(10,1),(P-0.5,1),(P,0)])
e_scr = cenv([(0,0),(19.98,0),(20,0.8),(P-0.5,0.8),(P,0)])
save('09_cyclic_escalation_rap_then_scream', relax*e_bed + rap*e_rap + scream*e_scr)
