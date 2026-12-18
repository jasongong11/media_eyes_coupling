import numpy as np
from scipy import signal as sps

HRF_1S = np.array([
    0, 0.000354107958396228, 0.0220818694830938, 0.116001537001027,
    0.221299059999514, 0.242353095826523, 0.186831750619196,
    0.113041009515928, 0.0572809597709863, 0.0253492394574127,
    0.0100814114758446, 0.00367740475539297, 0.00124901102357508,
    0.000399543113110135, 0])


def hrf_weights(TR=1.5):
    if TR == int(TR):
        return HRF_1S.copy()
    from fractions import Fraction
    fr = Fraction(TR).limit_denominator(100)
    return sps.resample_poly(HRF_1S, fr.denominator, fr.numerator)


def window_matrix(nT, wsize=30, sigma=3.0, convention="song"):
    if nT % 2:
        m, x = int(np.ceil(nT / 2)), np.arange(0, nT + 1)
    else:
        m, x = nT // 2, np.arange(0, nT)
    w = int(round(wsize / 2))
    gw = np.exp(-((x - m) ** 2) / (2 * sigma * sigma))
    b = np.zeros(nT)
    b[(m - w):(m + w)] = 1.0
    c = np.convolve(gw, b)
    c = c / c.max()
    c = c[m:]
    c = c[:nT]

    plus1 = (convention == "gaze")
    Nwin = nT - wsize + (1 if plus1 else 0)
    out = np.zeros((Nwin, nT))
    total = c.sum()
    lo_i = 0 if plus1 else 1
    for i in range(lo_i, lo_i + Nwin):
        sh = int(round(-nT / 2)) + int(round(wsize / 2)) + i
        A = np.roll(c, sh)
        if i < np.floor(Nwin / 2) and A[-1] != 0:
            A[int(np.ceil(Nwin / 2)) - 1:] = 0
            s = A[:int(np.floor(Nwin / 2))].sum()
            if s != 0:
                A = A * (total / s)
        elif i > np.floor(Nwin / 2) and A[0] != 0:
            A[:int(np.floor(Nwin / 2))] = 0
            s = A[int(np.ceil(Nwin / 2)) - 1:].sum()
            if s != 0:
                A = A * (total / s)
        out[i - lo_i] = A
    return out


def phase_randomize(ts, n_surr, seed=1234):
    rng = np.random.default_rng(seed)
    x = np.asarray(ts, float).copy()
    n0 = x.size
    even = (n0 % 2 == 0)
    n = n0 - 1 if even else n0
    x = x[:n]
    half = (n - 1) // 2
    F = np.fft.fft(x)
    out = np.zeros((n0, n_surr))
    for k in range(n_surr):
        ph = np.exp(2j * np.pi * rng.random(half))
        G = F.copy()
        G[1:half + 1] *= ph
        G[half + 1:] *= np.conj(ph[::-1])
        r = np.real(np.fft.ifft(G))
        if even:
            out[1:, k] = r
        else:
            out[:, k] = r
    return out


def song_taper_for_gaze(fs=500.0, window_sec=45.0, TR=1.5, sigma=3.0):
    W = int(round(window_sec * fs))
    sd = sigma * TR * fs
    t = np.arange(W) - (W - 1) / 2.0
    g = np.exp(-(t ** 2) / (2 * sd * sd))
    b = np.ones(W)
    c = np.convolve(b, g, mode="same")
    return c / c.max()
