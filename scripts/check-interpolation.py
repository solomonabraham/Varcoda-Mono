#!/usr/bin/env python3
"""Report whether the weights are point-compatible (the precondition for the
variable fonts), for the uprights and the italics.

    python scripts/check-interpolation.py [--list] [--fidelity]

Two numbers per slope: glyphs whose five drawings already share one outline
structure (contours, points per contour, segment types, components), and
glyphs that share one after the compatibility pass of the variable-font
build (``fontsrc/compat.py``), which only adds points and leaves the outlines
as drawn.  Exit status 0 only when every glyph is compatible after the pass.

``--fidelity`` also interpolates halfway between neighbouring weights and
compares the result with the program's own drawing at the stem halfway
between theirs: the mean deviation (area between the two outlines divided by
their length) and the thickest single difference, in font units.  Needs
Pillow and numpy.
"""
import argparse
import collections
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from fontsrc import geom, params  # noqa: E402
from fontsrc.compat import compatible_masters, signature  # noqa: E402
from fontsrc.draw import draw_weights  # noqa: E402
from fontsrc.geom import Shape, flatten  # noqa: E402

# what --fidelity accepts (font units); measured for 1.9.0: 2.8 and 16 (AUDIT-1.9.0.md)
FIDELITY_MEAN, FIDELITY_THICKEST = 3.0, 16.0


def kind_of(sigs):
    if sigs[0][0] == "composite":
        return "components"
    if len({len(s) for s in sigs}) > 1:
        return "contour count"
    if len({tuple(len(c) for c in s) for s in sigs}) > 1:
        return "point count"
    return "segment types"


def check(italic=False, min_segment=None):
    """-> (glyph count, {name: kind} as drawn, {name: reason} after the pass, drawings, compatible drawings)"""
    if min_segment is not None:
        geom.MIN_SEGMENT = min_segment
    drawn = draw_weights(italic)
    as_drawn = collections.OrderedDict()
    for name in drawn[0]:
        sigs = [signature(d[name]) for d in drawn]
        if len(set(sigs)) > 1:
            as_drawn[name] = kind_of(sigs)
    fixed, failed = compatible_masters(drawn)
    for name in fixed[0]:
        if name not in failed and len({signature(f[name]) for f in fixed}) > 1:
            failed[name] = "structures still differ"
    return len(drawn[0]), as_drawn, failed, drawn, fixed


# -- fidelity -----------------------------------------------------------------
UNIT = 2.0          # font units per pixel of the comparison raster


def _raster(shape, box):
    import numpy as np
    from PIL import Image, ImageDraw
    x0, y0, x1, y1 = box
    w, h = int((x1 - x0) / UNIT) + 3, int((y1 - y0) / UNIT) + 3
    acc = np.zeros((h, w), bool)
    for poly in flatten(shape, 16):       # the outlines do not overlap: even-odd filling is exact
        im = Image.new("1", (w, h), 0)
        ImageDraw.Draw(im).polygon([((p[0] - x0) / UNIT + 1, (y1 - p[1]) / UNIT + 1) for p in poly], fill=1)
        acc ^= np.array(im, bool)
    return acc


def deviation(a: Shape, b: Shape):
    """(mean deviation, thickest difference) between two outlines, font units"""
    if not a.contours and not b.contours:
        return 0.0, 0.0
    pts = list(a.points()) + list(b.points())
    box = (min(p[0] for p in pts) - 4, min(p[1] for p in pts) - 4, max(p[0] for p in pts) + 4, max(p[1] for p in pts) + 4)
    x = _raster(a, box) ^ _raster(b, box)
    length = sum(sum(math.dist(poly[i - 1], p) for i, p in enumerate(poly)) for poly in flatten(b, 16))
    mean = x.sum() * UNIT * UNIT / max(length, 1.0)
    steps = 0
    while x.any():                        # erode until nothing is left: half the thickness
        x = x[1:-1, 1:-1] & x[:-2, 1:-1] & x[2:, 1:-1] & x[1:-1, :-2] & x[1:-1, 2:]
        steps += 1
    return mean, 2 * steps * UNIT


def halfway(a: Shape, b: Shape) -> Shape:
    return Shape([[(sa[0],) + tuple(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(sa[1:], sb[1:]))
                   for sa, sb in zip(ca, cb)] for ca, cb in zip(a.contours, b.contours)])


def fidelity(fixed, italic=False):
    """-> list of (mean, thickest, glyph, 'Light-Regular' ...) for every outline glyph"""
    from fontsrc.draw import draw_master
    from fontsrc.italic import italicize
    out = []
    W = params.WEIGHTS
    for i in range(len(W) - 1):
        m = params.Master("Halfway", 400, (W[i][2] + W[i + 1][2]) / 2, italic)
        direct = draw_master(m)
        direct = italicize(m, direct) if italic else direct
        for name, res in fixed[i].items():
            if isinstance(res, Shape) and signature(res) == signature(fixed[i + 1][name]):
                mean, thick = deviation(halfway(res, fixed[i + 1][name]), direct[name])
                out.append((mean, thick, name, "%s-%s" % (W[i][0], W[i + 1][0])))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="print every glyph that is not compatible as drawn")
    ap.add_argument("--fidelity", action="store_true", help="compare halfway instances with the drawing at that stem")
    ap.add_argument("--min-segment", type=float, default=None, help="experiment: override geom.MIN_SEGMENT")
    args = ap.parse_args()
    ok = True
    for italic in (False, True):
        total, as_drawn, failed, _drawn, fixed = check(italic, args.min_segment)
        kinds = collections.Counter(as_drawn.values())
        print("%-8s %d glyphs, %d weights: %d compatible as drawn (%s); %d after the compatibility pass" % (
            "italic:" if italic else "upright:", total, len(params.WEIGHTS), total - len(as_drawn),
            ", ".join("%s: %d" % kv for kv in sorted(kinds.items())) or "all", total - len(failed)))
        if args.list:
            for name, kind in as_drawn.items():
                print("  %-32s %s" % (name, kind))
        for name, reason in failed.items():
            print("  NOT COMPATIBLE %-24s %s" % (name, reason))
        ok = ok and not failed
        if args.fidelity:
            res = fidelity(fixed, italic)
            worst_mean, worst_thick = max(res), max(res, key=lambda r: r[1])
            print("         halfway instances: %d; mean deviation > 1 unit: %d, > 2: %d; worst %.2f (%s %s); "
                  "thickest difference %.0f (%s %s)" % (
                      len(res), sum(r[0] > 1 for r in res), sum(r[0] > 2 for r in res),
                      worst_mean[0], worst_mean[2], worst_mean[3], worst_thick[1], worst_thick[2], worst_thick[3]))
            ok = ok and worst_mean[0] <= FIDELITY_MEAN and worst_thick[1] <= FIDELITY_THICKEST
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
