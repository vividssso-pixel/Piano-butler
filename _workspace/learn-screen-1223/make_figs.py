#!/usr/bin/env python3
"""Cuts a chapter's pictures for the lesson screen from the Handbook's own page (the chapter's print PDF), so they stay
sharp when they fill the screen. Library, 23-24 Dec 2026. Run ON THE MAC, from the repo root (a picture sent to the Mac
through the file transfer arrives with an extra metadata chunk):

  pdftoppm -r 290.4 -png learn/print/hb-p2.pdf /tmp/hi         # 2400 x 3396 px a page (the reader's page images are 1000 x 1416)
  python3 _workspace/learn-screen-1223/make_figs.py p2 learn/scr /tmp/hi-1.png [/tmp/hi-2.png ...]

The boxes are in chapters.json beside this file: [x, y, w, h] as parts of the page ("pg": which page of the chapter's
PDF, counted from 1), the same numbers the screen's camera uses. Each was found by measuring where the picture's ink
starts and stops (rows with no ink between blocks), then set by hand and looked at.
Chapter 1: a = the two families with their labels (not the handwritten line under them: it is wider than the picture),
b = the long keyboard with its C and F, c = the lettered keyboard with its handwritten line, d = 'walk left'.
Chapter 2: a = all 88 keys with the eight Cs named (not the handwritten line).
"""
import sys, os, io, json
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
name, out, pages = sys.argv[1], sys.argv[2], [Image.open(p).convert('RGB') for p in sys.argv[3:]]
c = json.load(io.open(os.path.join(here, 'chapters.json'), encoding='utf8'))[name]
os.makedirs(out, exist_ok=True)
for f in c['figs']:
    if f.get('made'): print('made by', f['made']); continue
    im = pages[f['pg'] - 1]; W, H = im.size; x, y, w, h = f.get('from') or f['b']      # 'from': the picture is cut there and stands where b says (a sign from another chapter's page: its PDF's pages follow this chapter's on the command line)
    crop = im.crop((round(x * W), round(y * H), round((x + w) * W), round((y + h) * H)))
    if f.get('red'):      # one notehead in the example's red (its box in parts of the page): the voice says 'a red note'
        import numpy as np
        a = np.array(im); rx, ry, rw, rh = f['red']; q = a[round(ry * H):round((ry + rh) * H), round(rx * W):round((rx + rw) * W)].astype(float)
        k = np.clip((255 - q[..., :1]) / (255 - 0x26), 0, 1); q[:] = 255 - k * (255 - np.array([0xe4, 0x57, 0x2e]))
        a[round(ry * H):round((ry + rh) * H), round(rx * W):round((rx + rw) * W)] = q.round().astype('uint8')
        if f.get('blank'): rx, ry, rw, rh = f['blank']; a[round(ry * H):round((ry + rh) * H), round(rx * W):round((rx + rw) * W)] = 255      # the letters, while the question is asked
        crop = Image.fromarray(a).crop((round(x * W), round(y * H), round((x + w) * W), round((y + h) * H)))
    if f.get('paint'):    # printed marks painted out (a counted keyboard, used where the counting is the question): [box, colour]; None = only tints to white
        import numpy as np
        a = np.array(im)
        for (rx, ry, rw, rh), col in f['paint']:
            q = a[round(ry * H):round((ry + rh) * H), round(rx * W):round((rx + rw) * W)]
            if col is None: q[q[..., 0] > 200] = 255
            elif isinstance(col, str): q[:] = a[round(ry * H):round((ry + rh) * H), round(float(col[4:]) * W)][:, None]      # 'col:.262': the staff as it is at that x, over the box (a tie taken off its notes)
            else: q[:] = col
        crop = Image.fromarray(a).crop((round(x * W), round(y * H), round((x + w) * W), round((y + h) * H)))
    if f.get('copy'):     # small parts of the page set again inside the picture: [box, centre x, centre y, scale] (the letters of the sharps and flats, each under its own sign)
        im2 = Image.fromarray(a) if f.get('paint') else im.copy()      # with 'paint': set onto the painted page, taken from the page as it was
        for (rx, ry, rw, rh), cx, cy, k in f['copy']:
            q = im.crop((round(rx * W), round(ry * H), round((rx + rw) * W), round((ry + rh) * H))); q = q.resize((round(q.width * k), round(q.height * k)), Image.LANCZOS)
            im2.paste(q, (round(cx * W - q.width / 2), round(cy * H - q.height / 2)))
        crop = im2.crop((round(x * W), round(y * H), round((x + w) * W), round((y + h) * H)))
    if f.get('card'):     # a cut from an example card (books/read/pops), standing where b says: for a line with no picture on its page
        q = Image.open(os.path.join(here, '..', '..', 'books/read', f['card'] + '.webp')).convert('RGB'); u, v, k, l = f['cut']
        crop = q.crop((round(u * q.width), round(v * q.height), round((u + k) * q.width), round((v + l) * q.height)))
    if f.get('cols'):     # columns of one example card ('from'), moved close together and doubled in size: chords drawn too far apart to read on a phone
        q = Image.open(os.path.join(here, '..', '..', 'books/read', f['cols']['from'] + '.webp')); fr = f['cols'].get('frame', 0); q.seek(fr if fr >= 0 else q.n_frames + fr); q = q.convert('RGB')      # 'frame': which moment of a moving picture
        if f['cols'].get('fade'): g_ = q.convert('L').point(lambda v: 255 if v > f['cols']['fade'] else 0); q.paste((255, 255, 255), mask=g_)      # 'fade': its pale rows taken off
        for u, v, k, l, x_, y_ in f['cols'].get('patch', []): q.paste(q.crop((round(u * q.width), round(v * q.height), round((u + k) * q.width), round((v + l) * q.height))), (round(x_ * q.width), round(y_ * q.height)))      # 'patch': a clean piece of the card laid over another place (a name that gives the answer away)
        qs = [q.crop((round(u * q.width), round(v * q.height), round((u + k) * q.width), round((v + l) * q.height))) for u, v, k, l in f['cols']['cuts']]
        crop = Image.new('RGB', (sum(i.width for i in qs), qs[0].height), 'white'); X_ = 0
        for i in qs: crop.paste(i, (X_, 0)); X_ += i.width
        crop = crop.resize((crop.width * 2, crop.height * 2), Image.LANCZOS)
    path = os.path.join(out, '%s-%s.webp' % (c['key'], f['n'])); crop.save(path, 'WEBP', quality=88, method=6)
    print(path, crop.size, os.path.getsize(path) // 1024, 'KB')
