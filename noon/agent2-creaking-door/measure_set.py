"""measure_set.py SET.json OUT.json -- the measuring program on a SET of recordings, source by source.

SET.json: a list of {"source": name, "wavs": [paths]}; a source is one found recording (one door, as far as anyone can tell), its
wavs the pieces ("takes") cut from it.  A source's frames are those of all its takes together; whether a frame is counted is decided
within its own take.  For each source:
    seconds   the counted frames, in seconds                       (always)
    rate      the median rate of the counted frames, Hz            (if at least 20 frames are counted)
    span      the 90th over the 10th percentile of the rate        (if at least 30)
    slope     log power against log rate, by Theil and Sen         (if at least 30 and the span is at least 1.3)
    smooth    of the pairs of counted frames 10 ms apart, the share whose rates differ by less than 6 per cent (if at least 20 pairs)
    stretches the stretches of shape.py (at least 0.2 s), each with its ends and its kind"""
import json, sys
sys.path.insert(0, '/home/agent2/creak')
import numpy as np, wavio, track, shape

def source(wavs):
    F = []; P = []; pairs = good = 0; st = []; n_frames = 0
    for w in wavs:
        sr, x = wavio.read(w); fr = track.frames(x, sr); m = track.counted(fr); n_frames += len(fr)
        F.extend(fr[m, 1].tolist()); P.extend(fr[m, 3].tolist())
        both = m[:-1] & m[1:]; pairs += int(both.sum()); good += int((np.abs(np.log2(fr[1:, 1][both] / fr[:-1, 1][both])) < np.log2(1.06)).sum()) if both.any() else 0
        st.extend(shape.describe(fr, s) for s in shape.stretches(fr, m))
    F = np.array(F); P = np.array(P); n = len(F)
    out = dict(takes=len(wavs), frames=n_frames, counted=n, seconds=round(n * track.HOP, 2), rate=None, span=None, slope=None, smooth=None, stretches=st)
    if n >= 20: out['rate'] = float(np.median(F))
    if n >= 30: out['span'] = float(np.percentile(F, 90) / np.percentile(F, 10))
    if n >= 30 and out['span'] >= track.MIN_SPAN: out['slope'] = track.theil_sen(np.log10(F), np.log10(P))
    if pairs >= 20: out['smooth'] = good / pairs
    return out

if __name__ == '__main__':
    S = json.load(open(sys.argv[1], encoding='utf-8')); res = {}
    for s in S: res[s['source']] = source(s['wavs'])
    json.dump(res, open(sys.argv[2], 'w', encoding='utf-8'), indent=1)
    print('%d sources measured -> %s' % (len(res), sys.argv[2]))
