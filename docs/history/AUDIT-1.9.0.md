# Audit and change report: Varcoda Mono 1.9.0

The round after 1.8.0 (1 December 2026): the open items of `AUDIT-1.8.0.md`, interpolation compatibility and a
variable font, the first step of the international roadmap (Latin Extended-B for living languages), and the small
sizes of all of it. Earlier audits: `AUDIT-1.8.0.md` and before.

The brief asked for an evolutionary, measurement-driven iteration: nothing that already passed was to be
disturbed. It was not: the 649 glyphs of 1.8.0 are unchanged in every font (§6).

## 1. Method

- **State of the tree:** 1.8.0 as committed (`80540d2`). The test-suite (697 passed, 8 skipped) and
  `scripts/check-interpolation.py` (552 of 649) reproduced the recorded results before anything was changed.
- **Look-alikes:** the two measures of `AUDIT-1.7.0.md` §1. *Outline* (the suite's unhinted 48 px test) and
  *hinted* (FreeType, 12–16 px, the suite's `test_lookalikes_stay_distinct_at_small_sizes`), against JetBrains Mono,
  Fira Code and Iosevka (`@fontsource` 5.3.0 files, their latin, latin-ext and vietnamese subsets; rendered and
  measured only).
- **Interpolation, three measures.** *Structure:* contours, points per contour and segment types equal in all five
  weights (the old `check-interpolation.py`). *fontTools:* `fontTools.varLib.interpolatable`, which also finds
  wrong start points, contour order and kinks. *Fidelity:* halfway between two neighbouring weights, the
  interpolated outline against the program's own drawing at the stem halfway between theirs, rasterised at 2 units
  per pixel: mean deviation (area between the outlines divided by their length) and the thickest single difference.
- **Instances against statics:** each named instance of a variable font rendered on the same raster as the static
  font of that weight, glyph by glyph.
- **Small sizes:** the new letters in text at 10–20 px on a terminal grid (FreeType, hinted), and in headless Chrome
  on Windows 11 (DirectWrite), the variable fonts at weights 300, 350, 550, 650 and 700.

## 2. Stage 1 findings

### 2.1 Open weaknesses carried over

| Item | 1.8.0 | Decision in 1.9.0 |
| --- | --- | --- |
| `{ (` | 44 % (Bold 33 %), yardsticks 68–77 % | not reopened: every variant built in 1.7.0 and 1.8.0 traded it for `{ [` or `{ \|`; no new evidence |
| `* +` | 56 % (Bold 47 %) | the same |
| `g q` | 25 %, yardsticks 23–70 % | the same |
| `3 J` | 37 %, yardsticks 50–61 % | rare in code; not acted on |
| `===` below 12 px | count unreadable with ligatures | `ss08` (1.8.0) |
| Real editors and terminals | not driven | still not driven (§9) |

### 2.2 Why 97 glyphs did not interpolate

None of the 97 changed its number of contours between weights. Every weight is drawn by the same program, but the
outline is resolved by boolean operations, and what they leave at a join depends on the stroke width:

| Root cause | Glyphs | Examples |
| --- | ---: | --- |
| Representation only: another start point, another contour order, a closing line written out in one weight and implied in another. The shapes were already identical | 18 | `b d g p 2 þ đ ĳ % ÷ ∞ ¤ ² ₂ /* */` |
| Inherited from an incompatible part | ~36 | the comma → `; ' ' ‚ " " „`; the ogonek → 9 letters; the cedilla → `ç Ç ş Ş Ţ ţ`; `?` → `¿ ?. ??` |
| A corner point merged in one weight because integer rounding made three points exactly collinear | 16 | `A K y` (SemiBold only), `Æ Q Ł ŧ m`, the ogonek, `¹ ₁`, `=>` |
| Slivers of 3–13 units where two strokes meet at a shallow angle, in some weights only | 24 | the comma, `? & ( ) M Œ ð ł µ ¢ £ ¶ ™ ⇐ ⇒ ⇔` |
| A stroked curve whose structure changes as the pen grows | 3 | the accent tilde (10, 14 and 6 points), the breve, `<=>` |

Two findings beyond the 97:

- **The italic was not checked at all.** `check-interpolation.py` drew the uprights only; the italic masters had 96
  incompatible glyphs.
- **The count of 552 overstated the readiness.** fontTools' check, which looks at start points and contour order,
  reported 189 glyphs in the five static uprights of 1.8.0 (`B C D` among them), not 97.
- Switching off the clean-up in `geom.finalize` (collinear merge, minimum segment) fixed one glyph and broke six:
  the clean-up is not the cause.

### 2.3 The italic's slant

`DESIGN.md` and `ROADMAP.md` said the shear thins and thickens curves by "under 3 % of the stem". Measured across
the stroke at the four diagonal corners of `o` and `O`, in Light, Regular and Bold: each corner is 3.4–4.6 % heavier
or lighter than upright; the contrast between the north-east and north-west corners of `o` is 6–9 % (6 units in
Regular, 0.1 px at 16 px).

## 3. Strategy

| Kind | Change | Measurable target | Result |
| --- | --- | --- | --- |
| Essential | a compatibility pass for the variable-font masters | 649 of 649 compatible, upright and italic; 0 fontTools findings; static outlines unchanged | 680 of 680 (with the new glyphs), 0 findings, 0 outlines changed |
| Essential | `check-interpolation.py` checks the italic and blocks CI | – | done; `--fidelity` added |
| Essential | the italic-shear figure corrected | – | done; the item is closed (§7) |
| New | two variable fonts, weight 300–700 | named instances = statics; halfway instances within 2 units (mean) of the drawing | within 1.1 units of the statics; halfway within 2.8 units, 6 of 4,024 above 2 (§4.3) |
| New | Latin Extended-B for living languages (23 characters) | inside the 980 line box; separated from their look-alikes as well as in the yardsticks | §5 |
| Not done | a redraw of the weak pairs | – | no new evidence |

## 4. Interpolation and the variable fonts

### 4.1 The compatibility pass (`scripts/fontsrc/compat.py`)

The pass gives the five drawings of a glyph one structure and leaves every shape as it is:

1. contours are paired across weights by position and size (concentric contours, as in `¤`, by size);
2. each contour is rotated to one start point;
3. the on-curve points of neighbouring weights are aligned by dynamic programming (cost: distance plus the
   difference of the tangents); the alignment is anchored on the closest pair of points, never on a point that the
   other weight may lack;
4. a point that one weight has and its neighbour lacks is inserted into the neighbour at the same fraction of the
   arc length between the matched points on either side (a line or a curve is split; the outline does not change);
5. where one weight has a curve and another a line, the line becomes a curve with its handles on it.

Weights are aligned in a chain of neighbours (Medium to Regular, SemiBold to Medium, Bold to SemiBold, Light to
Regular), so the points compared are never far apart. The static fonts do not use the pass.

A first version anchored the alignment on Regular's start point; in the italic `Æ` that point was one Medium does
not have (merged into a straight diagonal), and the instance between Regular and Medium had a 28-unit fold. Anchoring
on the closest pair of points removed it.

### 4.2 Results

| Measure | 1.8.0 | 1.9.0 |
| --- | --- | --- |
| Structure, upright | 552 of 649 as drawn | 577 of 680 as drawn, **680 of 680 after the pass** |
| Structure, italic | not checked (553 of 649 as drawn) | 578 of 680 as drawn, **680 of 680 after the pass** |
| fontTools, static fonts as drawn | 189 glyphs reported (upright) | 204 (upright), 210 (italic) |
| fontTools, variable fonts | – | **0** |
| Largest change of a master's shape by the pass | – | 0.4 units mean (the breve, from rounding split curves) |

### 4.3 Fidelity between the weights

Halfway between each pair of neighbouring weights (2,012 instances per slope):

| | Upright | Italic |
| --- | --- | --- |
| Mean deviation above 1 unit | 11 | 7 |
| Mean deviation above 2 units | 3 | 3 |
| Worst mean deviation | 2.78 (`’`, Medium–SemiBold) | 2.74 (the same) |
| Thickest single difference | 16 units (the accent tilde, Medium–SemiBold) | 16 (the same) |

The three above 2 units (`’ ‘ …`) are not interpolation errors: interpolating their raw drawings, which were already
compatible, gives the same deviation. The program itself draws them non-linearly; at the stem halfway between Medium
and SemiBold the tail of `’` ends at 388 units, below both Medium (407) and SemiBold (397). The variable font is the
smoother of the two.

The 16-unit difference of the accent tilde is the same kind: the program's drawing at that stem has a spur on the
inner curve near each end, which the static **Medium** has too (§8). `Ł` between Light and Regular shows the one true
join event that was looked at: in Light the bar meets the stem lower and leaves a notch; the instance shrinks the
notch smoothly instead of dropping it (12 units locally, 0.06 mean).

`check-interpolation.py --fidelity` holds these values (3 units mean, 16 thickest); CI runs it.

### 4.4 The files

| File | Size | Content |
| --- | ---: | --- |
| `fonts/variable/VarcodaMono[wght].ttf` | 146 KB | weight 300–700, default 400; instances Light, Regular, Medium, SemiBold, Bold |
| `fonts/variable/VarcodaMono-Italic[wght].ttf` | 156 KB | the italic, the same axis and instances |
| `fonts/webfonts/VarcodaMono[wght].woff2`, `-Italic[wght].woff2` | 55, 59 KB | for the web (five static upright WOFF2: 147 KB) |
| `fonts/webfonts/varcoda-mono-variable.css` | – | `font-weight: 300 700`, normal and italic |

- Masters: the five static weights, made compatible; each named instance is therefore a master. Measured against the
  static fonts on a 2-unit raster: no difference wider than one raster pixel in any glyph, mean deviation at most
  1.1 units (SemiBold, where gvar's interpolation tolerance of half a unit shows most). Advances are 600 at every
  weight.
- Not hinted: ttfautohint cannot hint variable fonts. The fonts carry the rasteriser's dropout control in `prep`
  (fontbakery's `smart_dropout`, which failed in the first build) and the static fonts' `gasp`.
- Names: family `Varcoda Mono`, name ID 25 `VarcodaMono` / `VarcodaMonoItalic`, unique ID ending in `[wght]`; STAT
  with every named weight and the Roman/Italic slope.
- No `avar`: each named weight is a master at its own value, so the stem progression (60, 90, 101, 112, 124) is in
  the masters (fontbakery's `mandatory_avar_table`, reviewed).
- Built by `build-fonts.py` whenever all five weights of a slope are generated; byte-identical on rebuild (tested);
  in the release archives (`variable/` and `webfonts/`).

## 5. Latin Extended-B for living languages

### 5.1 What was added

| Characters | Language | Construction |
| --- | --- | --- |
| `ə Ə` | Azerbaijani | `ə` is `e` turned (one drawing, tested point for point); `Ə` is `e` drawn on the capital frame (capital pens and side bearings), turned |
| `Ơ ơ Ư ư` | Vietnamese | the letter and a horn, drawn new (§5.2) |
| `ƒ` | the florin, f-number | the italic's descending `f` with the italic slant, in the upright too (§5.3) |
| `Ǎ ǎ Ǐ ǐ Ǒ ǒ Ǔ ǔ` | pinyin | composites from the existing caron; `ǐ` on the dotless `ı`, as `í ì î ï` |
| `Ǖ ǖ Ǘ ǘ Ǚ ǚ Ǜ ǜ` | pinyin | composites of `U u` and eight new stacked marks (dieresis with macron, acute, caron or grave; §5.4) |

23 characters (579 → 602), 31 glyphs (649 → 680). With `Ơ ơ Ư ư` and the stacked marks the two hardest parts of
Vietnamese now exist; Vietnamese itself (Latin Extended Additional, the dot below and the hook above) is not covered
and not claimed.

### 5.2 The horn

| Variant | Result | Decision |
| --- | --- | --- |
| a horn with the stem's weight, rising vertically | `ư` read as a stem running past the x-height, `ơ` as a sigma | rejected |
| the accents' lighter pen, leaning right | read as a horn | kept as the form |
| leaving the top of the bowl horizontally | in Light it did not touch the bowl of `o O` (a third contour; not interpolation-compatible) | rejected |
| growing out of the middle of the bowl's shoulder, first diagonally | joined in every weight, but an S-bend in Light | rejected |
| growing out of the shoulder horizontally, then turning up | joined, one hook | **kept** |

Then measured for ink at 11–16 px (hinted, pixels added to the plain letter): the first kept version gave `ư`
0.8–1.8 px in Regular, about half of JetBrains Mono (1.5–3.2) and Iosevka (1.9–3.7). A heavier pen (0.80 of the
letter's), a higher rise and a longer reach gave:

| Horn ink, px at 11–16 px | `ơ` | `ư` | `Ơ` | `Ư` |
| --- | --- | --- | --- | --- |
| Varcoda Mono 1.9.0 Regular | 2.0–4.0 | 1.3–2.8 | 1.9–4.1 | 1.1–2.5 |
| Varcoda Mono 1.9.0 Bold | 2.6–5.3 | 1.7–3.8 | 2.8–5.6 | 1.4–3.1 |
| JetBrains Mono Regular | 1.6–3.6 | 1.5–3.2 | 1.5–3.1 | 1.8–3.5 |
| Iosevka Regular | 2.1–4.4 | 1.9–3.7 | 1.9–4.6 | 2.0–3.7 |

`ơ` and `Ơ` are at or above the yardsticks; `ư` and above all `Ư` stay lighter, because the horn of `u U` has only
the 70 units between the stem and the cell edge. The weakest case is `Ư` in Light Italic at 11 px (0.73 px);
`test_horn_is_visible_at_small_sizes` holds 0.7 px in every style.

The horn stays inside the cell upright. In the italic the slant carries it out: a capital's horn leans out no further
than the apostrophe caron of `ď ľ ť` (85 units, the existing allowance), a small letter's no further than 55 units,
the general allowance.

### 5.3 The florin

The first `ƒ` was the italic's descending `f`, upright. It differed from `f` only below the baseline: outline
measure 0.26–0.28, hinted 25–27 %, against 43–69 % in the yardsticks, all of which draw the florin slanted. The
italic slant applied to the upright `ƒ` (on a 2 % narrower frame, centred, so that the slant stays in the cell)
gives 0.62 / 63 % in Regular and 0.51 / 53 % in Bold, level with them. In the italic, `ƒ` and `f` are one drawing,
as in text italics.

### 5.4 Stacked accents

A dieresis with a second mark above it over a capital reached about 1,030 units, past the line box (980) and the
Windows clipping line (1,010). Over capitals the dieresis is 18 % smaller and sits closer to the letter, and the
tone mark ends at 970 (`STACK_TOP`); with less height the mark has a lighter pen (0.72) and a narrower, steeper
acute, because a first version turned into a block in Bold. Over small letters the tone mark is the mark of `ú ǔ ù`,
raised over the dieresis. All new glyphs end at 970 or lower in every style (tested).

At 12–13 px the two marks of `ǚ ǜ` merge into one cluster: four pixel rows above the x-height do not hold two
marks. From 14 px they separate. The yardsticks behave the same.

### 5.5 Look-alikes of the new letters

| Pair | Varcoda 1.9.0 Regular / Bold | JetBrains Mono | Iosevka |
| --- | --- | --- | --- |
| `ə e` | 0.22 / 17 %, 0.21 / 21 % | 0.31 / 25 %, 0.23 / 21 % | 0.15 / 15 %, 0.12 / 12 % |
| `ə a` | 0.27 / 21 %, 0.21 / 16 % | 0.30 / 22 %, 0.23 / 20 % | 0.23 / 20 %, 0.17 / 16 % |
| `Ə O` | 0.26 / 25 %, 0.24 / 23 % | 0.22 / 21 %, 0.18 / 17 % | 0.24 / 24 %, 0.21 / 20 % |
| `ƒ f` | 0.62 / 63 %, 0.51 / 53 % | 0.73 / 69 %, 0.62 / 60 % | 0.55 / 60 %, 0.40 / 43 % |

Outline measure / hinted minimum over 12–16 px. `ə e`, `ə a`, `Ə O` and `ƒ f` are in the suite's outline look-alike
test (all five uprights, above its 0.15 bar). They stay below the 30 % bar of the hinted test, as in the yardsticks:
a turned `e` is close to `e` and `a` in every font, and at 10–11 px `ə` reads much like `a`.

## 6. What did not change

Compared with the committed 1.8.0 fonts, in all ten TTFs:

- the outlines of all 649 glyphs of 1.8.0: identical, point for point;
- the hinted bitmaps (FreeType, 11–16 px) of all 579 characters of 1.8.0: identical;
- the metrics (`scripts/compare-fonts.py`: advance, x-height, cap height, ascender, descender, stems, counters,
  rhythm, side bearings): identical;
- the features and the ligatures.

## 7. Evaluated and left alone

| Item | Measurement | Why not |
| --- | --- | --- |
| Optically corrected italic curves (roadmap 1.9.0) | 3.4–4.6 % per corner, 0.1 px at 16 px (§2.3) | invisible at the sizes the family is for; drawing from slanted skeletons would touch every italic glyph. Closed |
| Making the static fonts compatible too | the pass adds points | the statics are hinted and tested as they are; more points would change the hinting for nothing |
| An `avar` table | – | §4.4 |
| Hinting the variable fonts | ttfautohint cannot | the hinted statics stay the recommendation for Windows terminals at 10–14 px |
| Combining marks (U+0300–036F) | – | zero-width marks, GPOS and `ccmp` (`AUDIT-1.8.0.md` §8); 2.0.0 |
| Greek, Cyrillic, Vietnamese | – | design projects of their own (`ROADMAP.md`) |
| Reopening `{ (`, `* +`, `g q`, `3 J` | – | no new evidence (§2.1) |

## 8. Found and not changed

- **The accent tilde in Medium** (`ã ñ õ ĩ ũ` and the spacing `˜`, Medium and Medium Italic): the stroke is almost as
  wide as the curve is tight, so the inner curves fill in from Regular to SemiBold, and Medium is caught halfway with
  a spur of about 10 units near each end of the inner curve. 0.16 px at 16 px; visible only at large sizes. Removing
  it means redrawing the accent in every weight; left for a later round.

## 9. Validation

| Check | Result |
| --- | --- |
| Test-suite | **814 tests: 806 passed**, 0 failed, 8 skipped on Windows 11 (fontconfig, and a Chrome that does not return its page). 109 added: `test_variable.py` (28: axis, instances, STAT, features, every named instance against its static font, advances at four in-between weights, tables and names, fontTools' check, compatibility after the pass, fidelity, OpenType Sanitizer, the web files and stylesheet, a reproducible build), `test_latin_ext_b.py` (51: coverage in all 22 fonts, `ə` = turned `e`, the line box and the cell, the composites, the joined horn), `test_horn_is_visible_at_small_sizes` (10), four new look-alike pairs (20) |
| Interpolation | 680 of 680, upright and italic, after the pass; fidelity as §4.3 |
| fontbakery 1.1.0 | TTF and OTF as in 1.8.0 (no FAIL; the three reviewed warnings; the check that crashes on CFF). Variable fonts: no FAIL; `mandatory_avar_table` (reviewed, §4.4), `alt_caron` and `soft_hyphen` (as for the statics) |
| OpenType Sanitizer | all 24 files: ten TTF, ten OTF, the two variable fonts and their WOFF2 |
| ufolint | 10 of 10 sources |
| Windows font loaders | all 22 files (10 TTF, 10 OTF, 2 variable) load through DirectWrite (WPF `GlyphTypeface`) and GDI+: names, faces, weights and italic flags as intended, 602 characters, one advance of 0.6 em, version 1.9 |
| Chrome on Windows | the test bench in headless Chrome (DirectWrite): 1.8.0, 1.9.0 and the variable font side by side; the variable fonts at 300, 350, 550, 650 and 700, upright and italic |
| Reproducible build | static and variable fonts byte-identical on rebuild (tested) |

Not done: no editor or terminal was driven, the fonts were not installed on the test machine, macOS was not looked
at. Windows Terminal and VS Code were not tried with the variable fonts.

## 10. What is still weak

- The pairs of §2.1: `{ (` and `* +` below the yardsticks, `g q` between them, `3 J`.
- The variable fonts are not hinted; on Windows at 10–14 px the static TTFs are sharper.
- The horn of `ư` and `Ư` is lighter than in the yardsticks (§5.2), and `ǚ ǜ` merge at 12–13 px (§5.4).
- `ə` is close to `e` and `a` at 10–12 px, as a turned `e` is in every font (§5.5).
- The accent tilde in Medium (§8).
- Coverage: Latin plus the living-language part of Latin Extended-B; no combining marks, Greek, Cyrillic or
  Vietnamese.
