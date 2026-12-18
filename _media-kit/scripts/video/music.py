"""Procedural ambient background music (original, no licence needed). python3 music.py <seconds> <out.wav> [seed]"""
import sys, numpy as np, wave
SR = 44100

def midi(n): return 440.0 * 2 ** ((n - 69) / 12)

def env_adsr(n, a, r):
    e = np.ones(n); A = min(n//2, int(a*SR)); R = min(n//2, int(r*SR))
    if A: e[:A] = np.linspace(0, 1, A) ** 1.5
    if R: e[-R:] *= np.linspace(1, 0, R) ** 1.5
    return e

def lowpass_fft(x, fc, slope=2.0):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)
    X *= 1 / (1 + (f/fc) ** (2*slope)) ** 0.5
    return np.fft.irfft(X, len(x))

def reverb(x, t60=3.2, mix=0.35, seed=1):
    rng = np.random.default_rng(seed)
    n = int(t60*SR); t = np.arange(n)/SR
    ir = rng.standard_normal(n) * np.exp(-6.9*t/t60); ir[:int(0.02*SR)] = 0
    ir = lowpass_fft(ir, 4500); ir /= np.sqrt((ir**2).sum())
    L = len(x) + n; N = 1 << (L-1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return (1-mix)*x + mix*y*0.9

def make(seconds, seed=0):
    rng = np.random.default_rng(seed)
    n = int(seconds*SR); t = np.arange(n)/SR
    # D minor reflective progression: Dm  Bb  F  C  (and variants)
    prog = [[50, 57, 62, 65, 69], [46, 53, 58, 62, 65], [41, 53, 57, 60, 65], [48, 55, 60, 64, 67]]
    if seed % 2: prog = [prog[0], prog[2], prog[1], prog[3]]
    bar = 6.0
    padL = np.zeros(n); padR = np.zeros(n)
    k = 0; st = 0.0
    while st < seconds:
        ch = prog[k % 4]; i0 = int(st*SR); i1 = min(n, int((st + bar + 2.5)*SR)); m = i1 - i0
        e = env_adsr(m, 2.2, 2.6)
        tt = np.arange(m)/SR
        for j, note in enumerate(ch):
            f = midi(note + (12 if j == 0 else 0) - 12 if j == 0 else note)
            for d, pan in ((-0.07, 0.25), (0.0, 0.5), (0.07, 0.75)):
                ff = f * 2 ** (d/12)
                w = (np.sin(2*np.pi*ff*tt + rng.uniform(0, 6)) + 0.35*np.sin(4*np.pi*ff*tt) + 0.12*np.sin(6*np.pi*ff*tt))
                amp = (0.05 if j else 0.07) * e
                padL[i0:i1] += w*amp*(1-pan); padR[i0:i1] += w*amp*pan
        st += bar; k += 1
    # slow breathing
    breath = 0.85 + 0.15*np.sin(2*np.pi*t/9.0)
    padL = lowpass_fft(padL*breath, 1600); padR = lowpass_fft(padR*breath, 1600)
    # soft pluck arpeggio from 4 s
    arpL = np.zeros(n); arpR = np.zeros(n)
    step = 0.5; st = 4.0; k = 0
    pattern = [0, 2, 3, 4, 3, 2, 1, 2]
    while st < seconds - 1:
        ch = prog[int(st // bar) % 4]
        note = ch[pattern[k % 8] % len(ch)] + 12
        if rng.random() < 0.82:
            i0 = int(st*SR); m = min(n - i0, int(2.2*SR)); tt = np.arange(m)/SR
            f = midi(note)
            w = (np.sin(2*np.pi*f*tt) + 0.3*np.sin(4*np.pi*f*tt) * np.exp(-tt*6)) * np.exp(-tt*2.6) * (1 - np.exp(-tt*300))
            pan = 0.3 + 0.4*rng.random(); g = 0.07 * (0.7 + 0.3*rng.random())
            arpL[i0:i0+m] += w*g*(1-pan); arpR[i0:i0+m] += w*g*pan
        st += step; k += 1
    arp_env = np.clip((t - 3.0)/4.0, 0, 1)
    arpL *= arp_env; arpR *= arp_env
    # sub bass on chord roots
    sub = np.zeros(n); st = 0.0; k = 0
    while st < seconds:
        i0 = int(st*SR); m = min(n - i0, int((bar + 0.5)*SR)); tt = np.arange(m)/SR
        sub[i0:i0+m] += np.sin(2*np.pi*midi(prog[k % 4][0] - 12)*tt) * env_adsr(m, 0.8, 1.5) * 0.08
        st += bar; k += 1
    L = padL + arpL + sub; R = padR + arpR + sub
    L = reverb(L, seed=seed+1); R = reverb(R, seed=seed+2)
    fade = env_adsr(n, 2.0, 3.5)
    out = np.stack([L*fade, R*fade], 1)
    out /= np.abs(out).max() + 1e-9
    return out * 0.85

def write(path, x):
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1)*32767).astype("<i2").tobytes())

if __name__ == "__main__":
    write(sys.argv[2], make(float(sys.argv[1]), int(sys.argv[3]) if len(sys.argv) > 3 else 0))
