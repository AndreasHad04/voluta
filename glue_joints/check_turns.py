"""Do the turn numbers of an unrolled scroll hold over its whole height?

    python check_turns.py PHerc1451 path/to/surfaces

A glue joint runs straight up the roll, so at every height it has to lie on the same turn, at the same angle.
This lays the marks of the joints on your surfaces and prints the turn each mark falls on. Where the turn of a
joint changes between two heights, your numbers slip there.

The folder holds one tifxyz surface for a turn or a part of one (x.tif y.tif z.tif), in the scan named in README.md.
The turn is the last number in the name of the surface's folder (..._t023, w023, winding_23). If yours are named in
another way give --number with a regular expression whose first group is the turn. The turns may be cut at another
angle at every height, as long as it moves by less than a fifth of a turn. Heights are z in voxels of that scan.

Needs numpy, scipy and tifffile.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import tifffile
from scipy.spatial import cKDTree

UM = 2.4            # one voxel of the scans the marks stand in
FAR = 150 / UM      # a mark farther than this from every surface says nothing


def surfaces(folder, number):
    """(turn, points) of every surface below the folder, points are rows x columns x (z y x), nan where there is none"""
    for x in sorted(Path(folder).rglob('x.tif')):
        m = re.search(number, x.parent.name)
        if not m:
            continue
        p = np.stack([tifffile.imread(x.with_name(f'{a}.tif')) for a in 'zyx'], -1).astype(np.float32)
        p[~(p > 0).all(-1)] = np.nan
        if np.isfinite(p).any():
            yield int(m[1]), p


def nearest(p, marks):
    """distance of every mark to one surface and the nearest point on it"""
    ok = np.isfinite(p[..., 0])
    at = np.argwhere(ok)
    d, i = cKDTree(p[ok]).query(marks)
    best = p[ok][i].astype(float)
    step = np.nanmedian(np.linalg.norm(np.diff(p, axis=1), axis=-1))
    for n in np.flatnonzero(d < FAR + 2 * step):            # between the points of the grid
        r, c = at[i[n]]
        for a in (r - 1, r):
            for b in (c - 1, c):
                if a < 0 or b < 0 or a + 1 >= p.shape[0] or b + 1 >= p.shape[1]:
                    continue
                q = p[a:a + 2, b:b + 2].astype(float)
                if not np.isfinite(q).all():
                    continue
                u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 1, 9), indexing='ij')
                u, v = u[..., None], v[..., None]
                s = (q[0, 0] * (1 - u) * (1 - v) + q[1, 0] * u * (1 - v) + q[0, 1] * (1 - u) * v + q[1, 1] * u * v).reshape(-1, 3)
                e = np.linalg.norm(s - marks[n], axis=1)
                if e.min() < d[n]:
                    d[n], best[n] = e.min(), s[e.argmin()]
    return d, best


def centre_line(inner):
    """the middle of the innermost surfaces, height by height"""
    q = np.concatenate([p[np.isfinite(p[..., 0])] for p in inner])
    z = np.arange(q[:, 0].min(), q[:, 0].max() + 1, 400.)
    c = [q[np.abs(q[:, 0] - a) < 400].mean(0)[1:] if (np.abs(q[:, 0] - a) < 400).any() else [np.nan, np.nan] for a in z]
    c = np.array(c)
    g = np.isfinite(c[:, 0])
    return lambda h: np.stack([np.interp(h, z[g], c[g, a]) for a in (0, 1)], -1)


def angle(points, centre):
    c = centre(points[..., 0])
    return np.mod(np.arctan2(points[..., 1] - c[..., 0], points[..., 2] - c[..., 1]) / (2 * np.pi), 1)


def cut(all_surfaces, centre):
    """at which angle the turns begin, height by height, and whether the angle grows along a row"""
    first, way = [], []
    for _, p in all_surfaces:
        apart = np.nanmedian(np.linalg.norm(np.diff(p, axis=0), axis=-1))
        for row in p[::max(1, int(400 / apart))]:
            g = np.flatnonzero(np.isfinite(row[:, 0]))
            if len(g) < 20:
                continue
            a = np.unwrap(angle(row[g].astype(float), centre), period=1)
            way.append(a[-1] - a[0])
            first.append((row[g[0], 0], a[0] % 1 if a[-1] > a[0] else a[-1] % 1))
    height, first = np.array(first).T
    h, e = np.histogram(first, bins=100, range=(0, 1))
    usual = e[h.argmax()] + .005
    off = np.mod(first - usual + .5, 1) - .5
    at, shift = [], []
    for z in np.arange(height.min(), height.max() + 500, 500.):     # the cut can move a little from height to height
        here = off[(np.abs(height - z) < 500) & (np.abs(off) < .2)]
        if len(here) < 5:
            continue
        h, e = np.histogram(here, bins=40, range=(-.2, .2))
        h = np.convolve(h, [1, 1, 1], 'same')
        many = np.flatnonzero(h >= .5 * h.max())
        peak = e[many[np.abs(e[many] + .005).argmin()]] + .005
        at.append(z)
        shift.append(np.median(here[np.abs(here - peak) < .02]))
    if not at:
        at, shift = [0], [0]
    return lambda z: usual + np.interp(z, at, shift), np.sign(np.median(way)) or 1


def turns_of(marks, found, centre, start, way):
    """turn with its part of the round, for every mark that lies on a surface"""
    d = np.array([f[0] for f in found])
    n = np.array([f[1] for f in found], float)
    marks = np.asarray(marks, float)
    here, usual = start(marks[:, 0]), start(-np.inf)
    part = np.mod(way * (angle(marks, centre) - here), 1) + way * (here - usual)
    return np.where(d < FAR, n + part, np.nan)


def judge(rows, turn):
    """joint -> [(height, turn, sheet)], every change of a turn as (height before, height after, step, joint, sheet), and the joints
    at which only the second sheet changes"""
    joints, changes, second = defaultdict(list), [], set()
    for r, t in zip(rows, turn):
        if np.isfinite(t):
            joints[int(r['joint'])].append((float(r['z']), float(t), r['sheet']))
    for j, v in joints.items():
        v.sort()
        step = {}
        for sheet in ('ends', 'begins'):                    # the two sheets of a joint are followed one by one
            s = [m for m in v if m[2] == sheet]
            step[sheet] = [(p[0], q[0], int(round(q[1] - p[1]))) for p, q in zip(s[:-1], s[1:]) if round(q[1] - p[1])]
        changes += [(*c, j, 'ends') for c in step['ends']]
        # where the two sheets lie on each other the second one can land on the next turn at one height and not at another,
        # so it's a witness only where the first one says the same
        for c in step['begins']:
            if any(c[2] == d[2] and c[0] < d[1] and d[0] < c[1] for d in step['ends']):
                changes.append((*c, j, 'begins'))
            else:
                second.add(j)
    return dict(joints), changes, second


def holds(marks, lo, hi):
    """one of the two sheets has marks on both sides of these heights, on the same turn"""
    for sheet in ('ends', 'begins'):
        below = [t for z, t, s in marks if s == sheet and z <= lo]
        above = [t for z, t, s in marks if s == sheet and z >= hi]
        if below and above:
            return round(above[0] - below[-1]) == 0
    return False


def slips(joints, changes):
    """the heights at which most sheets change by the same step, which joints they belong to and which joints keep their turn there"""
    left, out = list(changes), []
    while left:
        best = max(([c for c in left if c[2] == b[2] and c[0] <= b[0] < c[1]] for b in left), key=lambda s: len({c[3:] for c in s}))
        lo, hi = max(c[0] for c in best), min(c[1] for c in best)
        moved = {c[3] for c in best}
        kept = [j for j, v in joints.items() if j not in moved and holds(v, lo, hi)]
        out.append((lo, hi, best[0][2], sorted(moved), kept, len({c[3:] for c in best})))
        left = [c for c in left if c not in best]
    return out


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('scroll', help='as in marks.csv: PHerc0332 PHerc1451 PHercMANB PHerc0139 PHercParis4')
    a.add_argument('folder')
    a.add_argument('--marks', default=Path(__file__).with_name('marks.csv'))
    a.add_argument('--number', default=r'(\d+)[a-z]?$')
    o = a.parse_args()
    rows = [r for r in csv.DictReader(open(o.marks)) if r['scroll'] == o.scroll and r['joint']]
    if not rows:
        sys.exit(f'no joint of {o.scroll} in {o.marks}')
    marks = np.array([[float(r[c]) for c in 'zyx'] for r in rows])
    found = [(np.inf, 0)] * len(rows)
    every = list(surfaces(o.folder, o.number))
    if not every:
        sys.exit('no surface found, see --number')
    every.sort(key=lambda s: s[0])
    for n, p in every:
        d, _ = nearest(p, marks)
        found = [(float(e), n) if e < f[0] else f for e, f in zip(d, found)]
    centre = centre_line([p for _, p in every[:3]])
    start, way = cut(every, centre)
    joints, changes, second = judge(rows, turns_of(marks, found, centre, start, way))
    at = {j: float(np.median([t for _, t, _ in v])) for j, v in joints.items()}
    print(f'{len(every)} surfaces, turns {every[0][0]} to {every[-1][0]}. {sum(f[0] < FAR for f in found)} of {len(rows)} marks lie on one of them')
    print('the turn of every joint, height by height (e: the sheet that ends, b: the one that begins)')
    for j in sorted(joints, key=at.get):
        print(f'{j:4d}:  ' + '  '.join(f'{t:.2f}{s[0]} at {z:.0f}' for z, t, s in joints[j]))
    name = lambda js: ', '.join(f'{at[j]:.0f}' for j in sorted(js, key=at.get))
    every_slip = slips(joints, changes)
    sure = [s for s in every_slip if s[5] > 1]              # two sheets or more say the same
    for lo, hi, step, moved, kept, _ in sure:
        print(f'SLIP of {step:+d} between heights {lo:.0f} and {hi:.0f}, seen at {len(moved)} joint{"s" * (len(moved) > 1)}, turns {name(moved)}.'
              + (f' The joints at turns {name(kept)} keep their number there.' if kept else ''))
    for lo, hi, step, moved, kept, _ in every_slip:
        if (lo, hi, step, moved, kept, _) not in sure:
            print(f'maybe a slip of {step:+d} between heights {lo:.0f} and {hi:.0f}, seen at one sheet of one joint only, turn {name(moved)}')
    if second:
        print(f'At turns {name(second)} your count takes the joint for a turn at some heights and not at others.')
    tall = [j for j, v in joints.items() if v[-1][0] - v[0][0] > 2000 and j not in second | {c[3] for c in changes} and holds(v, v[0][0] + 1000, v[-1][0] - 1000)]
    print(f'{len(tall)} joints keep their turn over all their heights' + (f', turns {name(tall)}.' if tall else '.'))


if __name__ == '__main__':
    main()
