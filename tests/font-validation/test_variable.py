"""The variable fonts (since 1.9.0): fonts/variable/VarcodaMono[wght].ttf and
VarcodaMono-Italic[wght].ttf, a weight axis from 300 to 700 with the five
static weights as named instances.

    python3 -m pytest tests/font-validation/test_variable.py -q
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

import pytest
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from fontsrc import build as build_mod, params  # noqa: E402
from fontsrc.geom import Shape  # noqa: E402

SLOPES, SLOPE_IDS = [False, True], ["upright", "italic"]
STYLES = [(w[0], w[1], False) for w in params.WEIGHTS] + [(params.italic_style(w[0]), w[1], True) for w in params.WEIGHTS]


def vf_path(italic):
    return build_mod.variable_path(ROOT, italic)


def static_path(style):
    return os.path.join(ROOT, "fonts", "ttf", "VarcodaMono-%s.ttf" % style)


def check_interpolation():
    spec = importlib.util.spec_from_file_location("check_interpolation", os.path.join(ROOT, "scripts", "check-interpolation.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _FlatPen(BasePen):
    """outline -> polygon contours (for the raster comparison)"""

    def __init__(self, glyphset):
        super().__init__(glyphset)
        self.contours = []

    def _moveTo(self, p):
        self.contours.append([("M", p)])

    def _lineTo(self, p):
        self.contours[-1].append(("L", p))

    def _curveToOne(self, a, b, c):
        p0 = self._getCurrentPoint()
        for i in range(1, 17):
            t, u = i / 16, 1 - i / 16
            self.contours[-1].append(("L", tuple(u ** 3 * p0[k] + 3 * u * u * t * a[k] + 3 * u * t * t * b[k] + t ** 3 * c[k]
                                                 for k in (0, 1))))

    def _qCurveToOne(self, a, b):
        p0 = self._getCurrentPoint()
        for i in range(1, 17):
            t, u = i / 16, 1 - i / 16
            self.contours[-1].append(("L", tuple(u * u * p0[k] + 2 * u * t * a[k] + t * t * b[k] for k in (0, 1))))


def _shape(glyphset, name):
    pen = _FlatPen(glyphset)
    glyphset[name].draw(pen)
    return Shape(pen.contours)


@pytest.mark.parametrize("italic", SLOPES, ids=SLOPE_IDS)
def test_weight_axis_named_instances_and_stat(italic):
    f = TTFont(vf_path(italic))
    assert [(a.axisTag, a.minValue, a.defaultValue, a.maxValue) for a in f["fvar"].axes] == [("wght", 300, 400, 700)]
    name = f["name"]
    got = [(name.getDebugName(i.subfamilyNameID), name.getDebugName(i.postscriptNameID), i.coordinates["wght"])
           for i in f["fvar"].instances]
    want = []
    for style, wclass, it in STYLES:
        if it == italic:
            sub = style if not italic else ("Italic" if style == "Italic" else style.replace("Italic", " Italic"))
            want.append((sub, "VarcodaMono-%s" % style, wclass))
    assert got == want
    stat = f["STAT"].table
    assert [a.AxisTag for a in stat.DesignAxisRecord.Axis] == ["wght", "ital"]
    weights = sorted(v.Value for v in stat.AxisValueArray.AxisValue if v.AxisIndex == 0)
    assert weights == [w[1] for w in params.WEIGHTS]


@pytest.mark.parametrize("italic", SLOPES, ids=SLOPE_IDS)
def test_same_characters_glyphs_and_features_as_the_static_fonts(italic):
    vf, st = TTFont(vf_path(italic)), TTFont(static_path("Italic" if italic else "Regular"))
    assert vf.getBestCmap() == st.getBestCmap()
    assert vf.getGlyphOrder() == st.getGlyphOrder()

    def features(f):
        return sorted({r.FeatureTag for r in f["GSUB"].table.FeatureList.FeatureRecord})

    assert features(vf) == features(st)
    assert len(vf["GSUB"].table.LookupList.Lookup) == len(st["GSUB"].table.LookupList.Lookup)


@pytest.mark.parametrize("style,wclass,italic", STYLES, ids=[s[0] for s in STYLES])
def test_named_instance_is_the_static_font(style, wclass, italic):
    """At each named weight the variable font draws the static font: within half a
    unit per point (gvar's interpolation tolerance) and the TrueType curve conversion.
    Measured on a 2-unit raster: no difference wider than one raster pixel, mean
    deviation at most 1.5 units (1.9.0: 1.1, at SemiBold)."""
    from fontTools.varLib import instancer
    ci = check_interpolation()
    inst = instancer.instantiateVariableFont(TTFont(vf_path(italic)), {"wght": wclass})
    st = TTFont(static_path(style))
    gi, gs = inst.getGlyphSet(), st.getGlyphSet()
    assert set(gi.keys()) == set(gs.keys())
    for name in gs.keys():
        assert inst["hmtx"][name][0] == st["hmtx"][name][0] == params.WIDTH
        mean, thick = ci.deviation(_shape(gi, name), _shape(gs, name))
        assert mean <= 1.5 and thick <= 2 * ci.UNIT, "%s at %d: mean %.2f, thickest %.0f units" % (name, wclass, mean, thick)


@pytest.mark.parametrize("italic", SLOPES, ids=SLOPE_IDS)
def test_one_advance_at_every_weight(italic):
    from fontTools.varLib import instancer
    for wght in (350, 450, 550, 650):
        inst = instancer.instantiateVariableFont(TTFont(vf_path(italic)), {"wght": wght})
        assert {adv for adv, _lsb in inst["hmtx"].metrics.values()} == {params.WIDTH}, wght


@pytest.mark.parametrize("italic", SLOPES, ids=SLOPE_IDS)
def test_tables_and_names(italic):
    f = TTFont(vf_path(italic))
    st = TTFont(static_path("Italic" if italic else "Regular"))
    for tag in ("fpgm", "cvt "):
        assert tag not in f, "variable fonts are not hinted"
    # only the dropout control of unhinted fonts: SCANCTRL 511, SCANTYPE 4
    asm = [line.split("\t")[0].replace(" ", "") for line in f["prep"].program.getAssembly()]
    assert asm == ["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"]
    assert not f["head"].flags & (1 << 3)
    assert "gvar" in f and "HVAR" in f and "STAT" in f
    assert f["name"].getDebugName(25) == "VarcodaMono" + ("Italic" if italic else "")
    assert f["name"].getDebugName(3).endswith("[wght]")
    assert f["name"].getDebugName(1) == "Varcoda Mono"
    assert f["post"].isFixedPitch == 1 and f["OS/2"].usWeightClass == 400
    assert bool(f["OS/2"].fsSelection & 1) == italic and f["OS/2"].fsSelection & (1 << 7)
    assert f["post"].italicAngle == st["post"].italicAngle
    for attr in ("ascent", "descent", "lineGap"):
        assert getattr(f["hhea"], attr) == getattr(st["hhea"], attr)
    assert (f["OS/2"].usWinAscent, f["OS/2"].usWinDescent) == (st["OS/2"].usWinAscent, st["OS/2"].usWinDescent)


@pytest.mark.parametrize("italic", SLOPES, ids=SLOPE_IDS)
def test_fonttools_finds_no_interpolation_problems(italic):
    """fontTools' own check (start points, contour order, kinks, wrong contour
    matches) on the masters inside the variable font; on the five static fonts as
    drawn it reports 189 glyphs"""
    out = subprocess.run([sys.executable, "-m", "fontTools.varLib.interpolatable", "--json", vf_path(italic)],
                         capture_output=True, text=True, check=True).stdout
    assert json.loads(out or "{}") == {}


@pytest.mark.parametrize("italic", SLOPES, ids=SLOPE_IDS)
def test_every_glyph_is_compatible_after_the_pass(italic):
    _total, _as_drawn, failed, _drawn, _fixed = check_interpolation().check(italic)
    assert not failed


@pytest.mark.parametrize("italic", SLOPES, ids=SLOPE_IDS)
def test_halfway_instances_follow_the_drawing(italic):
    """Halfway between two weights the variable font is within FIDELITY_MEAN (mean) and
    FIDELITY_THICKEST (thickest single difference) of what the program draws at that
    stem.  The largest values come from the drawing itself, not the interpolation:
    the quotes change their tails between Medium and SemiBold, and the small tilde
    fills in (docs/history/AUDIT-1.9.0.md)."""
    ci = check_interpolation()
    _total, _as_drawn, _failed, _drawn, fixed = ci.check(italic)
    res = ci.fidelity(fixed, italic)
    worst_mean = max(res)
    worst_thick = max(res, key=lambda r: r[1])
    assert worst_mean[0] <= ci.FIDELITY_MEAN, worst_mean
    assert worst_thick[1] <= ci.FIDELITY_THICKEST, worst_thick


@pytest.mark.parametrize("italic", SLOPES, ids=SLOPE_IDS)
def test_opentype_sanitizer(italic):
    """the browsers' font checker accepts the variable TTF and its WOFF2"""
    ots = pytest.importorskip("ots")
    for path in (vf_path(italic), build_mod.variable_path(ROOT, italic, "woff2")):
        res = ots.sanitize(path, capture_output=True)
        assert res.returncode == 0, res.stdout + res.stderr


def test_variable_web_fonts_and_css():
    css = open(os.path.join(ROOT, "fonts", "webfonts", "varcoda-mono-variable.css"), encoding="utf-8").read()
    rules = re.findall(r"@font-face \{(.*?)\}", css, re.S)
    assert len(rules) == 2
    for italic, rule in zip(SLOPES, rules):
        assert "font-weight: 300 700;" in rule and ("font-style: italic;" in rule) == italic
        woff2 = build_mod.variable_path(ROOT, italic, "woff2")
        assert 'url("%s")' % os.path.basename(woff2) in rule
        w, t = TTFont(woff2), TTFont(vf_path(italic))
        assert w.flavor == "woff2" and w.getGlyphOrder() == t.getGlyphOrder() and "fvar" in w


def test_variable_build_is_reproducible(tmp_path):
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build-fonts.py"), "--root", str(tmp_path),
                    "--no-otf", "-w"] + [w[0] for w in params.WEIGHTS], check=True, capture_output=True)
    for rel in (os.path.relpath(vf_path(False), ROOT), os.path.relpath(build_mod.variable_path(ROOT, False, "woff2"), ROOT)):
        a = hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()
        b = hashlib.sha256(open(os.path.join(str(tmp_path), rel), "rb").read()).hexdigest()
        assert a == b, "%s is not reproducible" % rel
