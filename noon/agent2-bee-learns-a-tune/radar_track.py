"""radar_track.py VIDEO.mp4 NAME OUT.json SHEET.png -- a bee's track out of one of the paper's videos of radar tracks (Lihoreau and others 2012, Videos S2 to
S37; an untrusted file: ffmpeg decodes it to pictures, whose pixels are read; nothing of it is run).  Each video shows the field from above and draws
the track as a thin blue line that grows by one piece with each fix of the radar; a row of blue text at the foot gives the fix's number and clock time
("Frame No->153--Capture at->28/10/2010--Time->13:59:06") and changes with each fix.
What this does: goes through the video's pictures; takes a change of the text row as a new fix; for each fix takes the blue pixels of the field that
no earlier fix had, and that no arrow of the wind has ever covered (the picture has small arrows that turn with the wind and uncover old track); of
these the part that touches the track's head is the new piece, and its pixel farthest from where the head was is the new head (the rule is in the
program, at its place).  A fix with no such piece leaves the head where it was (she sat still, or was not seen, or went over her own track).  Under an
arrow the head can be short by the arrow's length.  At the end it holds the line through its heads against the video's own line on the last picture.
Writes OUT.json: for each fix its place in the video (the first picture that shows it), the number of new pixels and the head in pixels; and the middles
of the six rings (five flowers and the nest), found as radar_look.py finds them; and beside it OUT-text.npz, the blue of the text row's left part at each
fix (for radar_clock.py, which reads the fix's number there).  Writes SHEET.png: the text row of every tenth fix and of the last,
one above the other with the fix's count beside it, for reading the clock by eye (I have no reader of print on this machine)."""
import json, math, subprocess, sys
import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw
W, H = 993, 570; path, name, out, sheet = sys.argv[1:5]
SEEDS = {'1': (543, 347), '2': (464, 303), '3': (493, 236), '4': (585, 234), '5': (616, 303), 'nest': (630, 377)}
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
yy, xx = np.mgrid[0:H, 0:W]; prev_text = None; cum = None; everarrow = None; fixes = []; crops = []; masks = []; n = 0; C = None; field = None; head = None
while True:
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    a = np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 3).astype(int); n += 1
    if C is None:          # the rings' middles, from the first picture
        dark = a.max(axis=2) < 90; C = {}
        for k, (cx, cy) in SEEDS.items():
            for _ in range(2):
                m = dark & ((xx - cx) ** 2 + (yy - cy) ** 2 <= 27 ** 2); assert m.sum() > 150, (k, int(m.sum())); cx, cy = float(xx[m].mean()), float(yy[m].mean())
            C[k] = (cx, cy)
        mid = (sum(C[k][0] for k in '12345') / 5, sum(C[k][1] for k in '12345') / 5); field = ((xx - mid[0]) ** 2 + (yy - mid[1]) ** 2 <= 230 ** 2) & (yy > 95) & (yy < 525)
    blue = (a[:, :, 2] > 150) & (a[:, :, 0] < 90) & (a[:, :, 1] < 90); text = blue[530:566, 60:640]
    if prev_text is not None and (text != prev_text).sum() <= 6: continue
    prev_text = text.copy(); track = ((a[:, :, 2] - np.maximum(a[:, :, 0], a[:, :, 1])) > 70) & field; mag = (a[:, :, 0] > 190) & (a[:, :, 1] < 110) & (a[:, :, 2] > 190)
    # the new piece: blue that no earlier fix had, nor had within two pixels (the video's noise makes the line's edge flicker), and that no arrow of the
    # wind has ever covered (the arrows turn from fix to fix and uncover old track).  A thin line breaks into bits, so bits a pixel apart count as one part.
    # The parts that touch the head (within 9 pixels) are the new piece; if none does, the nearest part within 45 pixels (a gap under an arrow); then any
    # part within 30 pixels of the piece's far end is joined on.  The pixel of the piece farthest from the old head is the new head.
    fresh = track & ~ndimage.binary_dilation(cum, iterations=2) & ~everarrow if cum is not None else track & ~ndimage.binary_dilation(mag, iterations=1)
    lab, nl = ndimage.label(ndimage.binary_dilation(fresh, iterations=1), structure=np.ones((3, 3))); k = 0; parts = []
    for i in range(1, nl + 1):
        ys, xs = np.nonzero(fresh & (lab == i))
        if len(xs) >= 3: parts.append((xs, ys))
    if parts:
        ref = head if head is not None else C['nest']; dmin = [float(np.hypot(xs - ref[0], ys - ref[1]).min()) for xs, ys in parts]
        chosen = [i for i, d in enumerate(dmin) if d <= (9 if head is not None else 45)]
        if not chosen and head is not None and min(dmin) <= 45: chosen = [int(np.argmin(dmin))]
        if chosen:
            def far_end():
                xs = np.concatenate([parts[i][0] for i in chosen]); ys = np.concatenate([parts[i][1] for i in chosen]); j = int(np.hypot(xs - ref[0], ys - ref[1]).argmax()); return xs, ys, (int(xs[j]), int(ys[j]))
            grew = True
            while grew:
                grew = False; xs, ys, end = far_end()
                for i in range(len(parts)):
                    if i not in chosen and float(np.hypot(parts[i][0] - end[0], parts[i][1] - end[1]).min()) <= 30: chosen.append(i); grew = True
            xs, ys, end = far_end(); k = len(xs)
            if head is None:
                i0 = int(np.hypot(xs - C['nest'][0], ys - C['nest'][1]).argmin()); start = (int(xs[i0]), int(ys[i0])); j = int(np.hypot(xs - start[0], ys - start[1]).argmax()); head = (int(xs[j]), int(ys[j])); fixes.append({'picture': n, 'new': k, 'head': list(head), 'first_seen': list(start)})
            else: head = end; fixes.append({'picture': n, 'new': k, 'head': list(head)})
    if not k: fixes.append({'picture': n, 'new': 0, 'head': list(head) if head else None})
    cum = track.copy() if cum is None else (cum | track); everarrow = ndimage.binary_dilation(mag, iterations=1) if everarrow is None else (everarrow | ndimage.binary_dilation(mag, iterations=1)); last_track = track
    crops.append(a[530:566, 60:640].astype(np.uint8)); masks.append(((a[530:566, 60:360, 0] < 150) & (a[530:566, 60:360, 1] < 150) & (a[530:566, 60:360, 2] > 110)).copy())          # a softer blue than the track's: the print's thin strokes are paler
pick = sorted(set(list(range(0, len(crops), 10)) + [len(crops) - 1])); S = Image.new('RGB', (580 + 70, 36 * len(pick)), (255, 255, 255)); dr = ImageDraw.Draw(S)
for j, i in enumerate(pick): S.paste(Image.fromarray(crops[i]), (70, 36 * j)); dr.text((2, 36 * j + 4), 'fix %d' % (i + 1), fill=(0, 0, 0)); dr.text((2, 36 * j + 18), 'pic %d' % fixes[i]['picture'], fill=(0, 0, 0))
S = S.resize((S.width * 2, S.height * 2), Image.LANCZOS); S.save(sheet)
# a check of the whole: the line drawn through my heads, one after the other, against the video's own line on its last picture
canvas = Image.new('L', (W, H), 0); dr2 = ImageDraw.Draw(canvas); hs = [tuple(next(f for f in fixes if 'first_seen' in f)['first_seen'])] + [tuple(f['head']) for f in fixes if f['new']]; dr2.line(hs, fill=255, width=1); mine = np.asarray(canvas) > 0
final = cum & ~everarrow; near_mine = ndimage.binary_dilation(mine, iterations=4); near_final = ndimage.binary_dilation(cum, iterations=4)
cover = 100.0 * (final & near_mine).sum() / max(1, final.sum()); stray = 100.0 * (mine & ~near_final & ~ndimage.binary_dilation(everarrow, iterations=4)).sum() / max(1, mine.sum())
json.dump({'name': name, 'pictures': n, 'rings': C, 'fixes': fixes, 'cover': cover, 'stray': stray}, open(out, 'w')); np.savez_compressed(out[:-5] + '-text.npz', masks=np.array(masks))          # the blue of the text row's left part at each fix, for radar_clock.py
moved = sum(1 for f in fixes if f['new']); print('%s: %d pictures; %d fixes (changes of the text row); the track grew at %d of them; of the video\'s own line on its last picture (where no arrow ever lay) %.0f in 100 pixels lie within 4 pixels of the line through my heads, and %.0f in 100 of mine lie farther than that from the video\'s; the sheet shows fixes %s' % (name, n, len(fixes), moved, cover, stray, ' '.join(str(i + 1) for i in pick)))
