"""Trilha de fundo original para os Reels da APEP (sem direitos de terceiros).

Gera em Python (numpy) uma música instrumental suave: pad + piano elétrico em arpejo
+ baixo, com reverb simples, fade de entrada e saída e volume moderado.
Uso: python3 trilha.py <duracao_s> <saida.wav> [civico|acolhedor]
     ou from trilha import gerar_trilha; gerar_trilha(18.2, "trilha.wav", "civico")
"""
import sys, wave
import numpy as np

SR = 44100

ESTILOS = {
    # acordes em semitons a partir de C4 (MIDI 60)
    "civico": dict(bpm=96, prog=[[0, 4, 7, 11], [-3, 0, 4, 7], [-7, -3, 0, 4], [-5, -1, 2, 7]], brilho=0.6, pulso=True),
    "acolhedor": dict(bpm=76, prog=[[0, 4, 7, 14], [-5, -1, 2, 7], [-3, 0, 4, 9], [-7, -3, 0, 5]], brilho=0.4, pulso=False),
}


def _hz(semi):
    return 261.63 * 2 ** (semi / 12)


def _nota_piano(f, dur, vel=0.5):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * 3.2) * (1 - np.exp(-t * 200))
    s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 5)
         + 0.12 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 8))
    return vel * env * s


def _pad(freqs, dur):
    t = np.arange(int(dur * SR)) / SR
    att = np.clip(t / 0.8, 0, 1); rel = np.clip((dur - t) / 0.8, 0, 1)
    s = sum(np.sin(2 * np.pi * f * t) + np.sin(2 * np.pi * f * 1.003 * t + 1.0) for f in freqs)
    return 0.06 * att * rel * s


def _reverb(x, mix=0.25):
    out = x.copy()
    for d, g in [(0.031, .5), (0.047, .42), (0.071, .36), (0.113, .3), (0.167, .22), (0.239, .16)]:
        n = int(d * SR)
        y = np.zeros_like(x); y[n:] = x[:-n] * g
        out += y * mix * 2
    return out


def gerar_trilha(duracao, saida, estilo="civico", seed=21):
    e = ESTILOS[estilo]
    rng = np.random.default_rng(seed)
    beat = 60 / e["bpm"]; compasso = 4 * beat
    n = int((duracao + 2.5) * SR)
    L = np.zeros(n); R = np.zeros(n)

    def soma(buf, sinal, ini):
        i = int(ini * SR); j = min(n, i + len(sinal))
        if i < n:
            buf[i:j] += sinal[: j - i]

    t, k = 0.0, 0
    while t < duracao + 1:
        acorde = e["prog"][k % len(e["prog"])]
        freqs = [_hz(s) for s in acorde]
        pad = _pad([f / 2 for f in freqs[:3]], compasso + 0.6)
        soma(L, pad, t); soma(R, pad, t)
        baixo = _nota_piano(_hz(acorde[0] - 24), compasso, 0.32)
        soma(L, baixo, t); soma(R, baixo, t)
        if e["pulso"]:
            for b in range(4):
                soma(L, _nota_piano(_hz(acorde[0] - 12), beat, 0.10), t + b * beat)
        ordem = [0, 1, 2, 3, 2, 1, 2, 3]
        for i, idx in enumerate(ordem):
            f = freqs[idx] * (2 if i in (3, 7) and rng.random() < 0.5 else 1)
            nota = _nota_piano(f, beat * 2, 0.16 * (1 + e["brilho"] * (i % 2 == 0)))
            pan = 0.5 + 0.3 * np.sin(i)
            soma(L, nota * (1 - pan) * 1.4, t + i * beat / 2)
            soma(R, nota * pan * 1.4, t + i * beat / 2)
        t += compasso; k += 1

    L, R = _reverb(L), _reverb(R)
    st = np.stack([L, R], 1)[: int(duracao * SR)]
    tt = np.arange(len(st)) / SR
    fade = np.clip(tt / 1.0, 0, 1) * np.clip((duracao - tt) / 2.0, 0, 1)
    st *= fade[:, None]
    st *= 0.5 / np.max(np.abs(st))  # pico em -6 dBFS: fundo, sem competir com a leitura
    with wave.open(str(saida), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    return saida


if __name__ == "__main__":
    gerar_trilha(float(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "civico")
