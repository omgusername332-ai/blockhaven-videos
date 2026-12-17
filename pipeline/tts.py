# usage: python3 tts.py <story>  -> out/<story>/vo_<i>.wav, sets each scene's dur from the speech
# v5: full-precision Kokoro (the quantized model warbles/stutters), long silences inside a line are
# shortened so the narration flows, scenes butt up against each other (no dead air between cuts),
# and each scene gets a 30 fps mouth envelope (env) and per-word timings (words) for lip sync + captions.
import json, sys, os, re, warnings; warnings.filterwarnings('ignore')
import soundfile as sf, numpy as np, hashlib
from kokoro_onnx import Kokoro
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tts')
name = sys.argv[1]; root = os.path.dirname(os.path.abspath(__file__)); out = f"{root}/out/{name}"; os.makedirs(out, exist_ok=True)
p = f"{root}/stories/{name}.json"; st = json.load(open(p))
V5 = st.get('v', 0) >= 5
hsh = hashlib.md5(json.dumps([[re.sub(r'\*', '', x['text']), x.get('voice'), x.get('speed'), x.get('minDur')] for x in st['scenes']] + [st.get('voice'), st.get('speed'), 'v5' if V5 else 'v2']).encode()).hexdigest()
hp = f'{out}/vo.hash'
# the owner's own narration (narrate.py) wins while the text is unchanged: re-apply its timings and stop
NP = f'{out}/narr.json'
if os.path.exists(NP):
    nj = json.load(open(NP))
    th = hashlib.md5(json.dumps([re.sub(r'\*', '', x['text']) for x in st['scenes']]).encode()).hexdigest()
    if nj.get('texthash') == th:
        for sc, v in zip(st['scenes'], nj['scenes']): sc.update(v)
        json.dump(st, open(p, 'w'), indent=1); print('using owner narration', nj.get('source')); sys.exit(0)
    print('story text changed since the owner narration was aligned: re-voicing with Kokoro (run narrate.py again with a new recording)')
if os.path.exists(hp) and open(hp).read() == hsh and all(os.path.exists(f'{out}/vo_{i}.wav') for i in range(len(st['scenes']))):
    print('tts cached'); sys.exit(0)
model = 'model.onnx' if V5 and os.path.exists(f'{T}/model.onnx') else 'model_quantized.onnx'
k = Kokoro(f'{T}/{model}', f'{T}/voices.bin')
HOP = 0.01


def frames_rms(a, sr):
    h = int(sr * HOP); n = len(a) // h
    return np.sqrt((a[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12)


def tighten(a, sr, short=.09, long=.16):
    """Shorten silent gaps: commas/short gaps -> `short`, sentence gaps (>0.28 s) -> `long`."""
    r = frames_rms(a, sr); thr = max(.004, np.percentile(r, 95) * .035); sil = r < thr
    h = int(sr * HOP); keep = []; i = 0; n = len(sil); gaps = []
    while i < n:
        j = i
        while j < n and sil[j] == sil[i]: j += 1
        seg = a[i * h:j * h]
        if sil[i] and i > 0 and j < n:
            L = (j - i) * HOP; tgt = long if L > .28 else short
            if L > tgt:
                m = int(tgt * sr); f = int(.012 * sr)
                seg = np.concatenate([seg[:m // 2], seg[-(m - m // 2):]])
                seg[m // 2 - f:m // 2 + f] *= np.concatenate([np.linspace(1, 0, f), np.linspace(0, 1, f)])
        keep.append(seg); i = j
    return np.concatenate(keep + [a[n * h:]])


def gaps_of(a, sr):
    r = frames_rms(a, sr); thr = max(.004, np.percentile(r, 95) * .05); sil = r < thr
    out = []; i = 0; n = len(sil)
    while i < n:
        j = i
        while j < n and sil[j] == sil[i]: j += 1
        if sil[i] and i > 0 and j < n and (j - i) >= 5:
            if out and i * HOP - out[-1][3] < .14:  # a blip inside one pause: merge
                a0 = out[-1][2]; out[-1] = ((a0 + j * HOP) / 2, j * HOP - a0, a0, j * HOP)
            else: out.append(((i + j) / 2 * HOP, (j - i) * HOP, i * HOP, j * HOP))
        i = j
    return out


def word_times(text, a, sr):
    """Align words: phrase breaks (punctuation) go to the longest pauses, words inside a phrase by length."""
    words = text.split(); L = len(a) / sr
    r = frames_rms(a, sr); thr = max(.004, np.percentile(r, 95) * .05); voiced = np.where(r >= thr)[0]
    s0 = voiced[0] * HOP if len(voiced) else 0; s1 = (voiced[-1] + 1) * HOP if len(voiced) else L
    br = [i for i, w in enumerate(words[:-1]) if re.search(r'[,.!?;:…—]["\'”’*]*$', w)]
    # punctuation breaks -> pauses by DP (in order; a break may have no audible pause, then it is interpolated)
    G = gaps_of(a, sr); tot = sum(len(w) + 1 for w in words); span = max(.1, s1 - s0)
    cfr = [sum(len(w) + 1 for w in words[:b + 1]) / tot for b in br]; exp = [s0 + span * c for c in cfr]
    n, m = len(br), len(G); INF = 1e9; PEN = .35
    dp = [[INF] * (m + 1) for _ in range(n + 1)]; bk = [[None] * (m + 1) for _ in range(n + 1)]
    for j in range(m + 1): dp[0][j] = 0
    for i in range(1, n + 1):
        for j in range(m + 1):  # j = number of gaps available (gaps 0..j-1)
            best = (dp[i - 1][j] + PEN, ('v', j))
            if j > 0:
                best = min(best, (dp[i][j - 1], ('s', j - 1)))
                g = G[j - 1]; c = dp[i - 1][j - 1] + abs(g[0] - exp[i - 1]) / span * 2.5 - min(g[1], .3) * 2
                best = min(best, (c, ('g', j - 1)))
            dp[i][j], bk[i][j] = best
    asg = [None] * n; i, j = n, m
    while i > 0:
        kind, jj = bk[i][j]
        if kind == 's': j = jj; continue
        if kind == 'g': asg[i - 1] = G[jj]; j = jj
        i -= 1
    cuts = []
    for i in range(n):
        if asg[i]: cuts.append((asg[i][2], asg[i][3])); continue
        # interpolate between neighbouring real cuts by character position
        lo_t, lo_c = s0, 0.0
        for k2 in range(i - 1, -1, -1):
            if asg[k2]: lo_t, lo_c = asg[k2][3], cfr[k2]; break
        hi_t, hi_c = s1, 1.0
        for k2 in range(i + 1, n):
            if asg[k2]: hi_t, hi_c = asg[k2][2], cfr[k2]; break
        t = lo_t + (hi_t - lo_t) * (cfr[i] - lo_c) / max(1e-6, hi_c - lo_c); cuts.append((t - .005, t + .005))
    idx = [0] + [b + 1 for b in br] + [len(words)]
    if br:
        starts = [s0] + [c[1] for c in cuts]; ends = [c[0] for c in cuts] + [s1]
    else:  # fall back: spread phrases by character weight over the whole speech
        tot = sum(len(w) + 2 for w in words); acc = 0; starts = []; ends = []
        for pi in range(len(idx) - 1):
            ww = words[idx[pi]:idx[pi + 1]]; wl = sum(len(w) + 2 for w in ww)
            starts.append(s0 + (s1 - s0) * acc / tot); acc += wl; ends.append(s0 + (s1 - s0) * acc / tot)
    res = []
    for pi in range(len(idx) - 1):
        ww = words[idx[pi]:idx[pi + 1]]; a0, a1 = starts[pi], ends[pi]
        wts = [len(re.sub(r'\W', '', w)) + 1.5 for w in ww]; tot = sum(wts); c = 0
        for w, wt in zip(ww, wts):
            res.append([round(a0 + (a1 - a0) * c / tot, 3), round(a0 + (a1 - a0) * (c + wt) / tot, 3)]); c += wt
    return res


def envelope(a, sr, fps=30):
    h = int(sr / fps); n = len(a) // h + 1; a2 = np.pad(a, (0, n * h - len(a)))
    r = np.sqrt((a2.reshape(n, h) ** 2).mean(1)); ref = np.percentile(r[r > 1e-4], 90) if (r > 1e-4).any() else 1
    e = np.clip(r / ref * 8, 0, 9)
    return [int(round(x)) for x in e]


for i, sc in enumerate(st['scenes']):
    txt = re.sub(r'\*', '', sc['text']); voice = sc.get('voice', st.get('voice', 'am_michael')); sp = sc.get('speed', st.get('speed', 1.16))
    a, sr = k.create(txt, voice=voice, speed=sp, lang='en-us')
    a = np.asarray(a, dtype=np.float32)
    if V5:
        a = tighten(a, sr)
        r = frames_rms(a, sr); thr = max(.004, np.percentile(r, 95) * .03); v = np.where(r >= thr)[0]
        h = int(sr * HOP)
        if len(v): a = a[max(0, v[0] * h - int(.02 * sr)):(v[-1] + 1) * h + int(.03 * sr)]
        tail = sc.get('gap', .12)  # breath between scenes
        L = len(a) / sr; dur = max(sc.get('minDur', 0), L + tail)
        a = np.concatenate([a, np.zeros(int((dur - L) * sr), np.float32)])
        fade = int(.01 * sr); a[:fade] *= np.linspace(0, 1, fade)
        sf.write(f"{out}/vo_{i}.wav", a, sr)
        sc['vo'] = round(L, 3); sc['dur'] = round(len(a) / sr, 3); sc['voOff'] = 0
        sc['env'] = envelope(a[:int(L * sr)], sr)
        sc['words'] = word_times(sc['text'], a[:int(L * sr)], sr)
    else:
        nz = np.where(np.abs(a) > 0.01)[0]
        if len(nz): a = a[max(0, nz[0] - 400):nz[-1] + 800]
        sf.write(f"{out}/vo_{i}.wav", a, sr); L = len(a) / sr
        sc['vo'] = round(L, 3); sc['dur'] = round(max(sc.get('minDur', 0), L + 0.32), 2)
fresh = json.load(open(p))
for a, b in zip(fresh['scenes'], st['scenes']):
    for key in ('vo', 'dur', 'voOff', 'env', 'words'):
        if key in b: a[key] = b[key]
json.dump(fresh, open(p, 'w'), indent=1)
open(hp, 'w').write(hsh)
for f in ('raw.mp4', 'final.mp4'):
    fp = f'{out}/{f}'
    if os.path.exists(fp): os.remove(fp)
print('tts done', round(sum(s['dur'] for s in st['scenes']), 2), 's', model)
