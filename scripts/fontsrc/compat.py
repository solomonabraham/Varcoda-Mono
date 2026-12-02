"""Point-compatible masters for the variable fonts.

Every weight is drawn by the same program, but its outline is resolved by
boolean operations, so a join can gain or lose a point from one weight to the
next, and the start point and contour order are whatever the operations
return (97 of 649 upright glyphs differed in 1.8.0).  This pass gives the five
drawings of a glyph one structure without changing any of their shapes:

1. contours are paired across weights by position and size;
2. each contour's start point is rotated to the corresponding point;
3. the on-curve points are aligned (dynamic programming; the cost is the
   distance between two points plus the difference of their tangents).  A
   point that one weight has and its neighbour lacks is inserted into the
   neighbour at the same fraction of the arc length between the matched points
   on either side: a line or a curve is split in two, the outline stays;
4. where one weight has a curve and another a line, the line becomes a curve
   with its handles on the line.

Weights are aligned in a chain of neighbours (Medium to Regular, SemiBold to
Medium, Bold to SemiBold, Light to Regular), so that the points compared are
never far apart.  The static fonts do not use this pass: they keep their
minimal outlines.
"""
from __future__ import annotations

import itertools
import math

from .geom import Shape

REF = 1                                        # index of Regular in params.WEIGHTS
CHAIN = [(2, 1), (3, 2), (4, 3), (0, 1)]       # (weight joining the group, its neighbour already in it)
GAP = 12.0                                     # cost of leaving a point unmatched (font units)
TAN = 0.25                                     # cost per degree of tangent difference


class Incompatible(ValueError):
    """the drawings differ in a way no point insertion can repair"""


# --------------------------------------------------------------------------
# contours as cyclic node lists: node k = [P_k, seg_k]; seg_k runs from P_k to
# P_k+1 and is None (line) or (c1, c2) (cubic)
# --------------------------------------------------------------------------
def _nodes(cont):
    start = tuple(cont[0][1])
    pts, segs = [start], []
    for s in cont[1:]:
        segs.append(None if s[0] == "L" else (tuple(s[1]), tuple(s[2])))
        pts.append(tuple(s[-1]))
    if len(pts) > 1 and pts[-1] == start:
        pts.pop()
    else:
        segs.append(None)                      # implicit closing line
    return [[p, sg] for p, sg in zip(pts, segs)]


def _to_contour(nodes, rnd=True):
    def r(p):
        return (round(p[0]), round(p[1])) if rnd else p

    out = [("M", r(nodes[0][0]))]
    n = len(nodes)
    for k, (_p, sg) in enumerate(nodes):
        end = r(nodes[(k + 1) % n][0])
        out.append(("L", end) if sg is None else ("C", r(sg[0]), r(sg[1]), end))
    if out[-1][0] == "L":
        out.pop()                              # the closing line stays implicit
    return out


def _cubic(nodes, k):
    p0, sg = nodes[k]
    p3 = nodes[(k + 1) % len(nodes)][0]
    if sg is None:
        return p0, _lerp(p0, p3, 1 / 3), _lerp(p0, p3, 2 / 3), p3
    return p0, sg[0], sg[1], p3


def _lerp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def _bez(c, t):
    a, b, cc, d = c
    u = 1 - t
    return (u ** 3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * cc[0] + t ** 3 * d[0],
            u ** 3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * cc[1] + t ** 3 * d[1])


STEPS = 24


def _seg_table(nodes, k):
    """cumulative arc length of segment k at STEPS+1 parameters"""
    p0, sg = nodes[k]
    p3 = nodes[(k + 1) % len(nodes)][0]
    if sg is None:
        L = math.dist(p0, p3)
        return [L * i / STEPS for i in range(STEPS + 1)]
    c = _cubic(nodes, k)
    acc, last, out = 0.0, p0, [0.0]
    for i in range(1, STEPS + 1):
        q = _bez(c, i / STEPS)
        acc += math.dist(last, q)
        out.append(acc)
        last = q
    return out


def _t_at(table, s):
    """parameter at arc length s along a segment (linear in the table)"""
    if s <= 0:
        return 0.0
    for i in range(1, len(table)):
        if table[i] >= s:
            span = table[i] - table[i - 1]
            f = 0 if span == 0 else (s - table[i - 1]) / span
            return (i - 1 + f) / STEPS
    return 1.0


def _split(nodes, k, ts):
    """split segment k at the increasing parameters ts (0 < t < 1); returns the new nodes for it"""
    p0, sg = nodes[k]
    p3 = nodes[(k + 1) % len(nodes)][0]
    out = []
    if sg is None:
        out.append([p0, None])
        for t in ts:
            out.append([_lerp(p0, p3, t), None])
        return out
    c = _cubic(nodes, k)
    prev = 0.0
    for t in ts:
        u = (t - prev) / (1 - prev) if prev < 1 else 0
        a, b, cc, d = c
        ab, bc, cd = _lerp(a, b, u), _lerp(b, cc, u), _lerp(cc, d, u)
        abc, bcd = _lerp(ab, bc, u), _lerp(bc, cd, u)
        m = _lerp(abc, bcd, u)
        out.append([a, (ab, abc)])
        c = (m, bcd, cd, d)
        prev = t
    out.append([c[0], (c[1], c[2])])
    return out


def _dir(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def _tangents(nodes, k):
    n = len(nodes)
    p = nodes[k][0]
    prev_sg = nodes[k - 1][1]
    back = prev_sg[1] if prev_sg is not None and prev_sg[1] != p else nodes[k - 1][0]
    sg = nodes[k][1]
    fwd = sg[0] if sg is not None and sg[0] != p else nodes[(k + 1) % n][0]
    return _dir(back, p), _dir(p, fwd)


def _angle(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


def _seg_dist(p, a, b):
    ex, ey = b[0] - a[0], b[1] - a[1]
    L2 = ex * ex + ey * ey
    u = 0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * ex + (p[1] - a[1]) * ey) / L2))
    return round(math.hypot(p[0] - a[0] - u * ex, p[1] - a[1] - u * ey), 6)   # see cost() in _align


# --------------------------------------------------------------------------
# alignment of two contours
# --------------------------------------------------------------------------
def _align(A, B):
    """-> (rotation of A, rotation of B, pairs); pairs: list of (i | None, j | None)
    in contour order for the rotated contours, starting with the matched pair (0, 0).
    The anchor is one of the closest pairs of points, never a point that the other
    contour may lack."""
    n, m = len(A), len(B)
    ta = [_tangents(A, i) for i in range(n)]
    tb = [_tangents(B, j) for j in range(m)]

    # Costs and totals are rounded: the anchors of a symmetric contour reach totals that
    # are equal but for the last bits of atan2/hypot, and those bits differ between
    # platforms (in 1.9.0 Windows and Linux picked different start points for IJ and
    # the italic exclam, so the variable fonts were not reproducible).
    def cost(i, j):
        return round(math.dist(A[i][0], B[j][0]) + TAN * (_angle(ta[i][0], tb[j][0]) + _angle(ta[i][1], tb[j][1])), 6)

    anchors = sorted(((cost(i, j), i, j) for i in range(n) for j in range(m)))[:3]
    best = None
    INF = float("inf")
    for _c, ra, rb in anchors:
        def ia(i):
            return (i + ra) % n

        def jb(j):
            return (j + rb) % m

        D = [[INF] * m for _ in range(n)]
        T = [[None] * m for _ in range(n)]
        D[0][0] = cost(ia(0), jb(0))
        for i in range(n):
            for j in range(m):
                if i == 0 and j == 0:
                    continue
                cands = []
                if i > 0 and j > 0:
                    cands.append((D[i - 1][j - 1] + cost(ia(i), jb(j)), "m"))
                if i > 0:   # A_i unmatched: it lies between B_j and B_j+1
                    cands.append((D[i - 1][j] + GAP + _seg_dist(A[ia(i)][0], B[jb(j)][0], B[jb(j + 1)][0]), "a"))
                if j > 0:   # B_j unmatched
                    cands.append((D[i][j - 1] + GAP + _seg_dist(B[jb(j)][0], A[ia(i)][0], A[ia(i + 1)][0]), "b"))
                D[i][j], T[i][j] = min(cands)
        total = round(D[n - 1][m - 1], 6)       # equal totals: the closer anchor, listed first, wins
        if best is None or total < best[0]:
            pairs, i, j = [], n - 1, m - 1
            while (i, j) != (0, 0):
                op = T[i][j]
                if op == "m":
                    pairs.append((i, j))
                    i, j = i - 1, j - 1
                elif op == "a":
                    pairs.append((i, None))
                    i -= 1
                else:
                    pairs.append((None, j))
                    j -= 1
            pairs.append((0, 0))
            best = (total, ra, rb, pairs[::-1])
    return best[1], best[2], best[3]


def _arc(nodes, a, b):
    """arc length from node a to node b (b may equal len(nodes) for the full loop)"""
    n = len(nodes)
    return sum(_seg_table(nodes, k % n)[-1] for k in range(a, b))


def _rebuild(X, x0, x1, items):
    """New node list for X between its nodes x0 and x1 (x1 > x0, indices taken
    modulo len(X)).  items: the fractions (0..1, increasing) at which X needs a
    node; X's own interior nodes are among them as ('own', k)."""
    n = len(X)
    total = _arc(X, x0, x1) or 1.0
    # fraction of X's own nodes
    own_f, acc = {}, 0.0
    for k in range(x0, x1):
        own_f[k] = acc / total
        acc += _seg_table(X, k % n)[-1]
    # keep the requested order: clamp new fractions between their own neighbours
    fixed, last = [], 0.0
    for idx, it in enumerate(items):
        if it[0] == "own":
            f = own_f[it[1]]
        else:
            nxt = next((own_f[i2[1]] for i2 in items[idx + 1:] if i2[0] == "own"), 1.0)
            f = min(max(it[1], last + 1e-6), nxt - 1e-6)
        fixed.append((it[0], f, it[1] if it[0] == "own" else None))
        last = f
    out = []
    for k in range(x0, x1):
        seg_new = [f for kind, f, _ in fixed if kind == "new" and own_f[k] <= f and
                   (k + 1 == x1 or f < own_f[k + 1])]
        if not seg_new:
            out.append(list(X[k % n]))
            continue
        tab = _seg_table(X, k % n)
        ts = [_t_at(tab, (f - own_f[k]) * total) for f in seg_new]
        ts = [min(max(t, 1e-4), 1 - 1e-4) for t in ts]
        out.extend(_split(X, k % n, ts))
    return out


def _merge(group, rep, B, glyph):
    """Insert into every contour of the group (compatible, aligned like
    group[rep]) and into B what the other lacks.  -> (new group, new B)"""
    ra, rb, pairs = _align(group[rep], B)
    n, m = len(group[rep]), len(B)
    group = [[X[(i + ra) % n] for i in range(n)] for X in group]
    A = group[rep]
    B = [B[(j + rb) % m] for j in range(m)]
    matched = [(i, j) for i, j in pairs if i is not None and j is not None]
    matched.append((n, m))                       # closing pair: back to the start
    new_group = [[] for _ in group]
    new_B = []
    for (i0, j0), (i1, j1) in zip(matched, matched[1:]):
        # unmatched points between the two matched pairs, by fraction of the arc
        la, lb = _arc(A, i0, i1) or 1.0, _arc(B, j0, j1) or 1.0
        items, acc = [], 0.0
        for k in range(i0, i1):
            if k > i0:
                items.append((acc / la, "a", k))
            acc += _seg_table(A, k % n)[-1]
        acc = 0.0
        for k in range(j0, j1):
            if k > j0:
                items.append((acc / lb, "b", k))
            acc += _seg_table(B, k % m)[-1]
        items.sort()
        ia = [("own", k) if src == "a" else ("new", f) for f, src, k in items]
        ib = [("own", k) if src == "b" else ("new", f) for f, src, k in items]
        for gi, X in enumerate(group):
            new_group[gi].extend(_rebuild(X, i0, i1, ia))
        new_B.extend(_rebuild(B, j0, j1, ib))
    if any(len(c) != len(new_B) for c in new_group):
        raise Incompatible("%s: alignment did not converge" % glyph)
    return new_group, new_B


def _area(nodes):
    pts = [nd[0] for nd in nodes]
    return sum(pts[i - 1][0] * p[1] - p[0] * pts[i - 1][1] for i, p in enumerate(pts)) / 2


def _box(nodes):
    xs = [nd[0][0] for nd in nodes]
    ys = [nd[0][1] for nd in nodes]
    return min(xs), min(ys), max(xs), max(ys)


def _pair_contours(As, Bs, glyph):
    """order of Bs that corresponds to As (by bounding box and orientation)"""
    if len(As) != len(Bs):
        raise Incompatible("%s: %d against %d contours" % (glyph, len(As), len(Bs)))
    ba, bb = [_box(c) for c in As], [_box(c) for c in Bs]
    sa, sb = [_area(c) > 0 for c in As], [_area(c) > 0 for c in Bs]

    def cost(i, j):
        return sum(abs(p - q) for p, q in zip(ba[i], bb[j])) + (1e6 if sa[i] != sb[j] else 0)

    n = len(As)
    if n <= 7:
        perm = min(itertools.permutations(range(n)), key=lambda p: sum(cost(i, p[i]) for i in range(n)))
    else:   # ponytail: greedy for glyphs with many contours (shades, braille-like patterns); exact enough for grids
        left, perm = set(range(n)), []
        for i in range(n):
            j = min(left, key=lambda j: cost(i, j))
            left.remove(j)
            perm.append(j)
    if any(cost(i, perm[i]) >= 1e6 for i in range(n)):
        raise Incompatible("%s: contour directions differ" % glyph)
    return [Bs[j] for j in perm]


def make_compatible(drawings, glyph="?"):
    """drawings: one Shape per weight (params.WEIGHTS order) -> Shapes with one
    point structure and the same outlines"""
    masters = [[_nodes(c) for c in d.contours] for d in drawings]
    n_contours = len(masters[REF])
    groups = {REF: masters[REF]}
    for new, nb in CHAIN:
        masters[new] = _pair_contours(masters[nb], masters[new], glyph)
    for new, nb in CHAIN:
        members = sorted(groups)
        merged_new = []
        for ci in range(n_contours):
            grp = [groups[w][ci] for w in members]
            g2, b2 = _merge(grp, members.index(nb), masters[new][ci], glyph)
            for w, c in zip(members, g2):
                groups[w][ci] = c
            merged_new.append(b2)
        groups[new] = merged_new
    # a curve in one weight makes the segment a curve in all
    out = [groups[w] for w in range(len(drawings))]
    for ci in range(n_contours):
        for k in range(len(out[REF][ci])):
            if any(o[ci][k][1] is not None for o in out):
                for o in out:
                    if o[ci][k][1] is None:
                        p0, c1, c2, _ = _cubic(o[ci], k)
                        o[ci][k] = [p0, (c1, c2)]
    return [Shape([_to_contour(c) for c in o]) for o in out]


def compatible_masters(per_weight):
    """per_weight: list (one per weight) of dict name -> Shape | Composite.
    -> the same with compatible outlines, and a dict of glyphs that could not be
    made compatible (name -> reason)"""
    out = [dict(d) for d in per_weight]
    failed = {}
    for name, res in per_weight[REF].items():
        if not isinstance(res, Shape):
            continue
        try:
            shapes = make_compatible([d[name] for d in per_weight], name)
        except Incompatible as exc:
            failed[name] = str(exc)
            continue
        for d, s in zip(out, shapes):
            d[name] = s
    return out, failed


def signature(res):
    """structure of a drawing: what must be equal across masters"""
    if not isinstance(res, Shape):
        return ("composite", tuple(p[0] for p in res.parts))
    return tuple(tuple(seg[0] for seg in contour) for contour in res.contours)
