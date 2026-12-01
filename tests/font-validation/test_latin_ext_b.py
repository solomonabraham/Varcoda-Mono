"""Latin Extended-B for living languages (since 1.9.0): the Azerbaijani schwa,
the horn letters of Vietnamese, the florin and the pinyin vowels.

    python3 -m pytest tests/font-validation/test_latin_ext_b.py -q
"""
from __future__ import annotations

import os
import sys

import pytest
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from fontsrc import build as build_mod, params  # noqa: E402
from fontsrc.glyphs_marks import STACK_TOP  # noqa: E402

NEW = "ƏəƒƠơƯưǍǎǏǐǑǒǓǔǕǖǗǘǙǚǛǜ"
UPRIGHT = [w[0] for w in params.WEIGHTS]
STYLES = UPRIGHT + [params.italic_style(w) for w in UPRIGHT]


def ttf(style):
    return os.path.join(ROOT, "fonts", "ttf", "VarcodaMono-%s.ttf" % style)


FILES = ([ttf(s) for s in STYLES] + [os.path.join(ROOT, "fonts", "otf", "VarcodaMono-%s.otf" % s) for s in STYLES]
         + [build_mod.variable_path(ROOT, it) for it in (False, True)])


@pytest.mark.parametrize("path", FILES, ids=[os.path.basename(p) for p in FILES])
def test_latin_extended_b_for_living_languages(path):
    cmap = TTFont(path).getBestCmap()
    assert len(NEW) == 23
    missing = [ch for ch in NEW if ord(ch) not in cmap]
    assert not missing, missing


@pytest.mark.parametrize("style", UPRIGHT)
def test_schwa_is_e_turned(style):
    """ə is e turned about the middle of its cell, point for point (one drawing for
    both; coordinates are rounded to whole units after turning, hence 1 unit)"""
    glyf = TTFont(ttf(style))["glyf"]
    e, schwa = glyf["e"], glyf["uni0259"]
    turned = [(params.WIDTH - x, params.XH - y) for x, y in e.coordinates]
    pts = [tuple(p) for p in schwa.coordinates]
    assert len(turned) == len(pts)
    for x, y in turned:
        assert any(abs(x - u) <= 1 and abs(y - v) <= 1 for u, v in pts), (x, y)


@pytest.mark.parametrize("style", STYLES)
def test_new_letters_stay_in_the_line_box(style):
    """Stacked capital accents end at STACK_TOP, below the line box (980) and the Windows
    clipping line (1,010); upright letters stay inside their cell (the italic's lean is
    held by test_italics.py)."""
    f = TTFont(ttf(style))
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    for ch in NEW:
        pen = BoundsPen(gs)
        gs[cmap[ord(ch)]].draw(pen)
        x0, y0, x1, y1 = pen.bounds
        assert y1 <= STACK_TOP <= f["hhea"].ascent, (ch, y1)
        assert y0 >= f["hhea"].descent, (ch, y0)
        if "Italic" not in style:
            assert 0 <= x0 and x1 <= params.WIDTH, (ch, x0, x1)


@pytest.mark.parametrize("style", ["Regular", "Bold", "Italic", "BoldItalic"])
def test_pinyin_vowels_are_built_from_their_parts(style):
    glyf = TTFont(ttf(style))["glyf"]

    def parts(name):
        g = glyf[name]
        assert g.isComposite(), name
        return [c.glyphName for c in g.components]

    assert parts("uni01CE") == ["a", "caroncomb"]                # ǎ
    assert parts("uni01D0") == ["dotlessi", "caroncomb"]         # ǐ: the dotless i, as í ì î ï
    assert parts("uni01CF") == ["I", "caroncomb.case"]           # Ǐ
    for cp, up in zip(range(0x1D5, 0x1DD, 2), ("macron", "acute", "caron", "grave")):
        assert parts("uni%04X" % cp) == ["U", "dieresis%scomb.case" % up]
        assert parts("uni%04X" % (cp + 1)) == ["u", "dieresis%scomb" % up]


@pytest.mark.parametrize("style", STYLES)
def test_horn_is_joined_to_its_letter(style):
    """the horn grows out of the letter in every weight: no extra contour"""
    glyf = TTFont(ttf(style))["glyf"]
    for horn, base in (("Ohorn", "O"), ("ohorn", "o"), ("Uhorn", "U"), ("uhorn", "u")):
        assert glyf[horn].numberOfContours == glyf[base].numberOfContours, (horn, style)
