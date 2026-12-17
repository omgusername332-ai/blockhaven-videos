# usage: python3 narrate.py <story> <audio file>
# Use the owner's own narration recording (e.g. made with a TTS voice in CapCut/TikTok, or recorded by a person)
# instead of the Kokoro voice. The story must already have been voiced once with tts.py: that Kokoro read is used
# only as a timing reference. The owner's audio is aligned to it (MFCC + dynamic time warping), cut into scenes at
# the quietest point near each scene boundary, and every scene gets new durations, mouth envelopes and word timings,
# so lip sync, captions and cuts follow the owner's voice. The story is then marked so tts.py won't overwrite it.
import sys, os, json, subprocess, warnings; warnings.filterwarnings('ignore')
import numpy as np, soundfile as sf, librosa

root = os.path.dirname(os.path.abspath(__file__))
name, src = sys.argv[1], os.path.abspath(sys.argv[2])
out = f'{root}/out/{name}'; p = f'{root}/stories/{name}.json'; st = json.load(open(p))
SR = 24000; HOP = 0.02
sys.path.insert(0, root)


def load(fn):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def rms(a, hop):
    h = int(SR * hop); n = len(a) // h
    return np.sqrt((a[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12)


def feats(a):
    m = librosa.feature.mfcc(y=a, sr=SR, n_mfcc=20, hop_length=int(SR * HOP), n_fft=1024)[1:]
    m = (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-6)
    return m


def envelope(a, fps=30):
    h = int(SR / fps); n = len(a) // h + 1; a2 = np.pad(a, (0, n * h - len(a)))
    r = np.sqrt((a2.reshape(n, h) ** 2).mean(1)); ref = np.percentile(r[r > 1e-4], 90) if (r > 1e-4).any() else 1
    return [int(round(x)) for x in np.clip(r / ref * 8, 0, 9)]


import re, hashlib
NP = f'{out}/narr.json'
texthash = hashlib.md5(json.dumps([re.sub(r'\*', '', x['text']) for x in st['scenes']]).encode()).hexdigest()
old = json.load(open(NP)) if os.path.exists(NP) else None
fresh_ref = not (old and old.get('texthash') == texthash and all(os.path.exists(f'{out}/ref_{i}.wav') for i in range(len(st['scenes']))))
if fresh_ref:  # the current vo_i.wav must be the Kokoro read (run tts.py first)
    REF = [{'vo': sc['vo'], 'words': sc.get('words', [])} for sc in st['scenes']]
else: REF = old['ref']
# reference = the Kokoro read, scene by scene (vo_i.wav already include the short gap after each line)
refs = []
for i in range(len(st['scenes'])):
    fn = f'{out}/vo_{i}.wav' if fresh_ref else f'{out}/ref_{i}.wav'
    a, sr = sf.read(fn, dtype='float32')
    if sr != SR: a = librosa.resample(a, orig_sr=sr, target_sr=SR)
    if fresh_ref: sf.write(f'{out}/ref_{i}.wav', a, SR)  # keep the reference for re-runs
    refs.append(a)
starts = np.cumsum([0] + [len(a) / SR for a in refs])
ref = np.concatenate(refs)
usr = load(src)
r = rms(usr, .01); thr = max(.003, np.percentile(r, 95) * .03); v = np.where(r >= thr)[0]
usr = usr[max(0, v[0] * 240 - 480):(v[-1] + 1) * 240 + 2400]

# DTW on MFCCs -> monotonic map reference time -> owner time
A, B = feats(ref), feats(usr)
D, wp = librosa.sequence.dtw(X=A, Y=B, metric='cosine', subseq=False, backtrack=True)
wp = wp[::-1].astype(float) * HOP
rt, ut = wp[:, 0], wp[:, 1]
rt_u, idx = np.unique(rt, return_index=True)
ut_u = np.maximum.accumulate(ut[idx])
def m(t): return float(np.interp(t, rt_u, ut_u))

# scene cuts: the quietest 10 ms window near each mapped boundary (between the end of one line and the next line)
ur = rms(usr, .01); L = len(usr) / SR
cuts = [0.0]
for i in range(1, len(refs)):
    sc0 = st['scenes'][i - 1]
    a_end = m(starts[i - 1] + REF[i - 1]['vo']); b_start = m(starts[i])
    lo, hi = min(a_end, b_start) - .15, max(a_end, b_start) + .15
    j0, j1 = int(max(cuts[-1] + .2, lo) / .01), int(min(L - .1, hi) / .01) + 1
    if j1 <= j0: cuts.append(max(cuts[-1] + .2, b_start)); continue
    seg = ur[j0:j1]; k = int(np.argmin(seg + np.linspace(0, 1e-4, len(seg))))
    qth = max(seg[k] * 3, np.percentile(ur, 95) * .04); e = k
    while j0 + e + 1 < len(ur) and ur[j0 + e + 1] < qth: e += 1  # end of that pause: cut just before the next line starts
    cuts.append(max((j0 + k) * .01, (j0 + e) * .01 - .06))
cuts.append(L)

tot = 0
for i, sc in enumerate(st['scenes']):
    c0, c1 = cuts[i], cuts[i + 1]; a = usr[int(c0 * SR):int(c1 * SR)].copy()
    f = int(.008 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    # speech length inside the segment
    rr = rms(a, .01); th = max(.003, np.percentile(rr, 95) * .04); vv = np.where(rr >= th)[0]
    vo = (vv[-1] + 1) * .01 if len(vv) else len(a) / SR
    dur = max(sc.get('minDur', 0), len(a) / SR)
    a = np.concatenate([a, np.zeros(int((dur - len(a) / SR) * SR), np.float32)])
    sf.write(f'{out}/vo_{i}.wav', a, SR)
    sc['vo'] = round(vo, 3); sc['dur'] = round(dur, 3); sc['voOff'] = 0
    sc['env'] = envelope(a[:int(vo * SR)])
    sc['words'] = [[round(max(0, m(starts[i] + w0) - c0), 3), round(max(0, m(starts[i] + w1) - c0), 3)] for w0, w1 in REF[i]['words']]
    tot += dur
import shutil
if os.path.abspath(src) != os.path.abspath(f'{out}/narration_src' + os.path.splitext(src)[1]): shutil.copy(src, f'{out}/narration_src' + os.path.splitext(src)[1])
json.dump({'texthash': texthash, 'source': os.path.basename(src), 'ref': REF,
           'scenes': [{k: sc[k] for k in ('vo', 'dur', 'voOff', 'env', 'words')} for sc in st['scenes']]}, open(NP, 'w'))
json.dump(st, open(p, 'w'), indent=1)
for fn in ('raw.mp4', 'final.mp4'):
    if os.path.exists(f'{out}/{fn}'): os.remove(f'{out}/{fn}')
print('narration aligned', round(tot, 2), 's over', len(cuts) - 1, 'scenes')
