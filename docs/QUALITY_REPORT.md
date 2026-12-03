# Quality report: Varcoda Mono 2.0.0

What was checked, how, and with what result. Every feature the README claims has a row here. The checks for
2.0.0 ran on Windows 11 (Python 3.13, FreeType, HarfBuzz, Chrome; no fontconfig) on 2 December 2026.
The tests that need fontconfig or a Chromium that returns its page are skipped there. They run in CI on Ubuntu,
where the whole suite passed for 2.0.0 with nothing skipped (839 of 839, `main` at `c218f25`); rows marked *CI*
rest on that run.
`tests/font-validation/REPORT.md` is the machine-generated companion with tool versions.

## Summary

| Area | Result |
| --- | --- |
| Project test-suite | 839 tests (`python -m pytest tests`). On Windows 11: **831 passed**, 0 failed, 8 skipped (they need fontconfig, or a Chrome that returns the page to the console). *CI:* 839 of 839 passed on Ubuntu, none skipped |
| fontbakery universal, 10 TTF (upright and italic) | 0 FAIL · 30 WARN (3 checks, all reviewed) · 715 PASS |
| fontbakery universal, 10 OTF | 0 FAIL · 10 WARN · 10 ERROR (one check that crashes inside fontbakery on CFF fonts) · 635 PASS |
| fontbakery universal, 2 variable fonts | 0 FAIL · 6 WARN (3 checks, all reviewed) · 183 PASS |
| OpenType Sanitizer | all 24 pass (TTF and OTF of ten styles, the two variable fonts and their WOFF2) |
| ufolint | 10 of 10 UFO sources pass |
| Reproducible build | **on one machine:** a second build of Regular, Bold, Italic and Bold Italic is byte-identical (TTF, OTF, WOFF2; a test), and a fresh build of 1.5.0 reproduced all 30 committed fonts, every UFO file and the stylesheet. **Across machines:** 1.4.0 built on Windows 11 equals the Ubuntu CI build in all 30 files when both have the same packages. The committed fonts of 1.2.0 to 1.4.0 did not: they were built with `uharfbuzz` installed and CI built without it, which packs the GSUB table differently (same content, different bytes; outlines and hinting identical). Since 1.5.0 `uharfbuzz` is a pinned build dependency and the *Build* workflow fails on any difference. **2.0.0:** the variable fonts too are the same on Windows and Linux (1.9.0's were not: the start point of some contours depended on the last bits of `atan2`) |
| Names and metadata | read back from all 30 files: one family with correct style linking (Regular, Italic, Bold, Bold Italic linked; Light, Medium, SemiBold with typographic family names), weight classes 300 to 700, PostScript names, version 2.000, embedding allowed, licence and licence address. New in 1.5.0: the project address (name IDs 11 and 12, and in the copyright line). Adding it changed `name` and `head` (in the OTFs also the copyright string inside `CFF`) and **no outline**: compared glyph by glyph in all 30 files |
| Installed on Windows 11 | the ten TTFs, for one user. DirectWrite lists one family, `Varcoda Mono`, with ten faces (five weights, upright and italic); the older GDI interface lists `Varcoda Mono` and, separately, Light, Medium and SemiBold, as the name table intends |
| Web fonts | the web archive, unpacked and served as it ships, in Chrome 157 on Windows 11: all ten faces load through `varcoda-mono.css`; text with and without ligatures is equally wide (264 px); 20 × `i` and 20 × `M` are both 240 px at 20 px; `zero` switches the zero without changing its width |
| Release archives | `VarcodaMono-2.0.0.zip` (38 files) and `VarcodaMono-2.0.0-web.zip` (15 files): contents, stylesheet references and determinism are tested (`tests/test_project.py`) |
| Documentation | every link, heading anchor and file name resolves; every JSON, JSONC and TOML example parses and spells the family name correctly (`tests/test_project.py`). The VS Code setting names were looked up in VS Code 1.147 |
| Italics | **shipped** for five weights, lowercase written since 1.4.0; 66 dedicated tests pass |
| Outlines | 689 glyphs. 2.0.0 redrew `( ) { } * - = ~ ^` and what is built from them (33 glyphs) and added nine; letters and figures are those of 1.9.0, except the accent tilde of Medium |
| Nerd Font builds | **built, as a separate download**, with the official patcher (Nerd Fonts 3.5.1) in Docker: 20 of 20 files pass the checks below, for 1.5.0, 1.6.0, 1.7.0, 1.9.0 and 2.0.0 (none was built for 1.8.0). Not tried in a terminal |
| Variable fonts | **shipped**, not hinted: upright and italic, weight 300–700; 689 of 689 glyphs compatible after the build's pass; each named instance within 1.1 units (mean) of its static font |
| Windows rendering | Chrome 157 on Windows 11 (below). **No editor or terminal was driven** |
| macOS rendering | **not tested** |

## Measured for 2.0.0

`docs/history/AUDIT-2.0.0.md` has the measurements, the variants that were built and rejected, and what is still
weak. *Shape* is the look-alike measure that cannot be raised by moving a glyph (`AUDIT-1.7.0.md` §1); ranges run
from Bold to Light, 1.9.0 in brackets.

| Claim | Measured | Result |
| --- | --- | --- |
| `{` and `(` are further apart | shape: `{ (` 59–72 % (33–44 %), `} )` the same; `[ (` 68–79 % (42–68 %); `{ [` and `{ \|` within a point of 1.9.0 | pass (`test_lookalikes_differ`, `test_lookalikes_stay_distinct_at_small_sizes`) |
| `*` and `+` are further apart | shape: 52–75 % (47–68 %); the hub of `*` stays open at 10–13 px (seen) | pass: `* +` is in both look-alike tests since 2.0.0 |
| The signs keep one axis | `( ) { } - = ~` centred on the operator axis within 2 units, `*` within 20 | pass (`test_operators_and_brackets_are_centred_on_the_axis`) |
| Only the symbols changed | outlines of Regular, Bold and Italic against 1.9.0: 33 glyphs differ (`( ) { } * - = ~ ^`, the soft hyphen, `⇐ ⇒ ⇔ ≠ ≡` and 18 ligatures built from them); no letter or figure. In Medium the accent tilde too | measured |
| Nine glyphs added, 689 in all | `..` `...` `<>` `=~`, `colon.math`, `asterisk.raised`, U+E0A3, U+E0B4, U+E0B6, in all 22 fonts | pass |
| 33 ligatures | shaping with `calt` on and off, TTF and OTF; `..=` `..<` `....` `=~~` stay plain | pass (`test_ligatures_substitute_and_keep_the_grid`, `test_everyday_operators_have_their_ligature`) |
| The colon moves only in code | `12:30`, `a?:b` and `::` take `colon.math`; `a:b c: d` and text with `calt` off keep `:` | pass (`test_colon_on_the_axis_in_code`) |
| `ss01` raises the asterisk | every `*`, centred on the x-height (± 2 units); `** /* */` stay apart while it is on | pass (`test_raised_asterisk_set`) |
| The rounded separators join | U+E0B4 and U+E0B6 span the line box and overlap the cell they point away from, like U+E0B0 and U+E0B2; U+E0A3 stays inside its cell; all three upright in the italics | pass (`test_powerline_separators_fill_the_cell`, `test_letters_are_slanted_and_joining_glyphs_are_not`) |
| Every glyph interpolates | structure: 689 of 689 after the pass, upright and italic (as drawn: 592 and 593); fidelity over 4,096 halfway instances: mean deviation at most 2.78 units, 6 above 2; thickest difference 16 units, the accent tilde between Regular (open) and Medium (closed since 2.0.0) | pass (`check-interpolation.py --fidelity`, in CI) |
| The build is the same on every platform | Windows 11 and a Linux container build the same bytes for every font and every UFO file, the variable fonts included; *Build* on Ubuntu reproduces the committed fonts | pass |
| In a browser on Windows | the project page with the 2.0.0 web fonts in Chromium, light and dark, at 1400 and 390 px | seen |

**Repeated for 2.0.0:** the whole suite in CI on Ubuntu, with the fontconfig and installed-font Chromium tests (839
of 839); the Nerd Font build (20 of 20 files pass the checks below; 10,870 code points added to each, three fewer
than before because Varcoda Mono now draws U+E0A3, U+E0B4 and U+E0B6 itself and `--careful` keeps them).
**Not repeated:** the installed family listing and the load test through DirectWrite and GDI. No editor or
terminal was driven.

## Measured for 1.9.0

`docs/history/AUDIT-1.9.0.md` has the analysis of the 97 incompatible glyphs, the compatibility pass, the variable
fonts, the Latin Extended-B letters with the variants that were built and rejected, and what is still weak.

| Claim | Measured | Result |
| --- | --- | --- |
| Every glyph interpolates | structure: 680 of 680 after the pass, upright and italic (as drawn: 577 and 578); fontTools' `interpolatable` on the variable fonts: 0 findings (204 and 210 glyphs on the static fonts as drawn) | pass (`test_every_glyph_is_compatible_after_the_pass`, `test_fonttools_finds_no_interpolation_problems`; CI runs `check-interpolation.py --fidelity`) |
| The named instances are the static fonts | every glyph of the ten instances against its static font on a 2-unit raster: no difference wider than one raster pixel, mean at most 1.1 units; advances 600 | pass (`test_named_instance_is_the_static_font`) |
| Weights in between follow the design | halfway between neighbouring weights against the program's own drawing at that stem, 4,024 instances: mean deviation at most 2.78 units, 6 above 2; thickest difference 16 units (the accent tilde, whose Medium has a spur of its own) | pass (`test_halfway_instances_follow_the_drawing`) |
| One advance at every weight | 600 at weights 350, 450, 550, 650 | pass (`test_one_advance_at_every_weight`) |
| Nothing of 1.8.0 changed | outlines of all 649 glyphs and hinted bitmaps (11–16 px) of all 579 characters, ten TTFs; metrics (`compare-fonts.py`) | identical |
| The new letters are in every file and in the line box | 23 characters in all 22 fonts; tops at most 970 units; uprights inside the cell | pass (`test_latin_ext_b.py`) |
| `ə`, `Ə` and `ƒ` keep apart from their look-alikes | outline / hinted, Regular: `ə e` 0.22 / 17 %, `ə a` 0.27 / 21 %, `Ə O` 0.26 / 25 %, `ƒ f` 0.62 / 63 %; level with JetBrains Mono and Iosevka | pass (`test_lookalikes_differ`); below the hinted test's 30 %, as in the yardsticks |
| The horn is visible at small sizes | ink added to the plain letter at 11–16 px: at least 0.73 px (`Ư`, Light Italic, 11 px); Regular `ơ` 2.0–4.0, `ư` 1.3–2.8 | pass (`test_horn_is_visible_at_small_sizes`) |
| The files load on Windows | all 22 (TTF, OTF and the variable fonts) through DirectWrite (WPF) and GDI+: names, faces, weights, italic flags, 602 characters, one advance of 0.6 em, version 1.9 | pass |
| In a browser on Windows | headless Chrome (DirectWrite): the test bench with 1.8.0, 1.9.0 and the variable font; the variable fonts at 300, 350, 550, 650 and 700, upright and italic | seen |

**Repeated for 1.9.0:** the Nerd Font build (20 of 20 files pass the checks below, 10,873 code points added to
each, patcher 3.5.1). **Not repeated:** the installed family listing. No editor or terminal was driven,
and the variable fonts were not installed.

## Measured for 1.8.0

`docs/history/AUDIT-1.8.0.md` has the review (look-alikes against the yardsticks and over every ASCII pair, optical
centring, modular construction, code in fourteen languages at 10–20 px), the variants that were built and
rejected, the plan for international coverage and what is still weak. Shape measure unless marked; Regular, Bold
in brackets.

| Claim | Measured | Result |
| --- | --- | --- |
| `i` and `1` are further apart | shape: `i 1` 29 → 38 % (29 → 37 %), Light 30 → 41 %; hinted 46 → 54 % (36 → 43 %); `i l` 59 → 57 % (55 → 53 %), hinted 77 → 81 % | pass (`test_lookalikes_differ` and `test_lookalikes_stay_distinct_at_small_sizes` now check `i 1` and `i l`, the latter in all ten styles) |
| `ı` and `ȷ` are `i` and `j` without the dot | the same outline plus one contour, TTF and OTF | pass (`test_dotless_letters_are_their_letters_without_the_dot`) |
| `ss08` keeps the equality operators plain and nothing else | HarfBuzz: `== === != !==` plain, `=> -> <=` joined, nothing without `calt`; in Chrome on Windows 11 (test bench, both switches on), seen | pass (`test_plain_equality_set`) |
| Interpolation is not worse | 552 of 649 glyphs compatible across the weights, the same list as 1.7.0 | measured |
| The files load on Windows | all 20 (TTF and OTF) through GDI, GDI+ and DirectWrite: names, faces, weights, italic flags, 579 characters, one advance of 0.6 em, version 1.8 | pass |
| In a browser on Windows | `tests/visual-regression/testbench.html` in headless Chrome: 1.7.0 and 1.8.0 side by side, ligatures on, and ligatures with `ss08` | seen |

**Not repeated for 1.8.0:** the Nerd Font build, the web archive in Chrome and the installed family listing; the
rows about them describe earlier versions. The fonts installed on the test machine were left as they were.
Windows Terminal, which shapes with DirectWrite instead of HarfBuzz, was not tried with `ss08`.

## Measured for 1.7.0

`docs/history/AUDIT-1.7.0.md` has the audit of every character, both look-alike measures, the variants that were
built and rejected, and the weaknesses that remain. *Shape* is the look-alike measure that cannot be raised by
moving a glyph (unhinted, best alignment within a pixel); *hinted* is that of the test-suite. Regular, Bold in
brackets.

| Claim | Measured | Result |
| --- | --- | --- |
| `6` and `9` cannot be taken for `8` | shape: `6 8` 24 → 46 % (19 → 36 %), `9 8` 41 → 79 % (33 → 62 %); hinted ≥ 31 % in all ten styles | pass (`test_lookalikes_differ`, `test_lookalikes_stay_distinct_at_small_sizes`) |
| Braces and brackets differ from parentheses | shape: `{ (` 39 → 44 % (30 → 33 %), `[ (` 52 → 59 % (38 → 42 %), `[ \|` 27 → 35 % (22 → 28 %); hinted `[ (` ≥ 61 % | pass (both look-alike tests) |
| The backtick differs from `'` | shape: 63 → 95 % (61 → 99 %); a diagonal at 10 and 11 px, seen | pass (both look-alike tests) |
| `g` and `q`, `O` and `Q` are further apart | shape: `g q` 21 → 25 %, `O Q` 18 → 22 % (17 → 21 %) | measured; below the hinted test's 30 %, so not a test |
| The italics meet the look-alike bar of the uprights | hinted, 12–16 px: every pair of the test list ≥ 30 % in all five italics; italic `g y` 21 → 137 % (shape) | pass (`test_lookalikes_stay_distinct_at_small_sizes`, now run on the italics) |
| `++` and `--` stay two signs | 93 units between the signs (45 for `--` before); two signs at 10–14 px, seen | seen |
| The files load on Windows | all 20 (TTF and OTF) through GDI, GDI+ and DirectWrite: family and face names, weights, italic flags as intended, 579 characters, one advance of 0.6 em | pass |
| In a browser on Windows | `tests/visual-regression/testbench.html` in headless Chrome (DirectWrite): 1.6.0 and 1.7.0 side by side at 12 and 14 px | seen |

**Not repeated for 1.7.0:** the web archive in Chrome and the installed family listing; the rows about them
describe 1.6.0 or 1.5.0. The fonts installed on the test machine were left at 1.6.0. The Nerd Font build was made
after the release, on 1 December 2026: 20 of 20 files pass the checks below.

## Measured for 1.6.0

`docs/history/AUDIT-1.6.0.md` has the full tables, the variants that were built and rejected, and the weaknesses
that remain. Regular unless a weight is named.

| Claim | Measured | Result |
| --- | --- | --- |
| Regular is heavier | stem 84 → 90 units; ink of hinted text at 12–16 px +6.6 to +8.1 %, unhinted +6.3 to +7.4 % | measured |
| The weights are still stepped | ink at 12–16 px relative to Regular: Light 0.69–0.73, Medium 1.11–1.13, SemiBold 1.21–1.23, Bold 1.32–1.33 | pass (`test_weights_are_ordered`) |
| Punctuation is larger | period 150 → 166 units, comma 189 × 319 → 234 × 355; `. ,` and `: ;` differ by 2.8 px of ink at their worst size (2.4) | pass (`test_punctuation_is_not_undersized`, look-alike tests) |
| `Q` cannot be taken for `O` | outline difference 15–17 % across the weights (1.5.0: 10 %), hinted 17–19 % | measured; the pair is not in the test |
| `3` stands further from `8` | 39 % as outlines, 45 % hinted (35 and 38 %) | measured |
| The dot of `i j ! : ;` never touches its stem | an empty row at 11–16 px in all five weights | pass (`test_dots_stay_clear_of_their_stems`) |
| Narrow letters sit more evenly | variation of the pair gaps 31.9 → 31.3 % (JetBrains Mono 27.8 %); `rl` 555 → 526 units | measured |
| Nothing left its cell, no debris | the existing tests | pass |
| In a browser on Windows | `tests/visual-regression/testbench.html` in headless Chrome 157 (DirectWrite, greyscale): 1.5.0 and 1.6.0 side by side, read by eye at 12 and 14 px, dark and light | seen |

**Repeated for 1.6.0:** the Nerd Font build (20 of 20 files pass the checks below, 10,873 code points added to
each, patcher 3.5.1) and the release archives. **Not repeated:** the web archive in Chrome and the listing of the
installed family. The rows about them below describe 1.5.0, and the fonts installed on the test machine are
still 1.5.0.

## Measured for 1.5.0

`docs/history/AUDIT-1.5.0.md` has the full tables and the variants that were drawn and rejected.

| Claim | Measured | Result |
| --- | --- | --- |
| `$` cannot be taken for `S` | outline difference 30–44 % across the weights, upright and italic (1.4.0: 14–16 %; the test requires 15 %). Hinted at 12–16 px the minimum rose from 14–19 % to 19–45 %; that figure jumps with the hinter and is not a test | pass (`test_lookalikes_differ`) |
| `G` cannot be taken for `C` | outline 27–28 % (1.4.0: 21–22 %), hinted 29–30 % (23–25 %). `G` `6`: 32–49 % | pass (`test_lookalikes_differ`) |
| The new `2` stays apart from `Z` and `7` | outline 58–97 % and 69–111 % | pass |
| `\|=` has its ligature; `\|\|=` keeps `\|\|` and a plain `=` | HarfBuzz, five weights | pass (`test_everyday_operators_have_their_ligature`) |
| `<<` `>>` `<<=` `>>=` `>>>` `..` `...` `..=` `%=` `&=` `^=` `/=` are never changed | HarfBuzz, five weights | pass (same test) |
| Weights are evenly stepped | ink at 12–16 px relative to Regular: Light 0.74–0.77, Medium 1.13–1.14, SemiBold 1.28–1.29, Bold 1.41–1.42 (JetBrains Mono Bold 1.33, Fira Code Bold 1.72) | measured, unchanged |
| Nothing else moved | all look-alike scores of the unchanged pairs are equal to 1.4.0 to the last digit printed | pass |

### Nerd Font files

`scripts/make-nerd-fonts.py` checks each of the 20 files against the font it was made from and refuses to package a file that fails.

| Check | Result |
| --- | --- |
| Every character of the original is still there, with the same bounding box (± 1 unit) and an advance of 600 | 20 of 20 |
| Icons added, one code point checked per set (Powerline Extra, Seti-UI, Devicons, Font Awesome, Octicons, Font Logos, Weather, Codicons, Material Design) | 10,873 code points in every file |
| Varcoda Mono's own Powerline symbols, box drawing and arrows were kept (`--careful`) | identical outlines |
| Every advance is 600 and `post.isFixedPitch` is set | both variants |
| hhea and typo line box 980 / −250 / 0, `USE_TYPO_METRICS`, weight class | unchanged |
| `!=` still shapes to its ligature on the grid | 20 of 20 |
| TrueType hinting kept; OpenType Sanitizer (three files) | yes; pass |
| **Different from the original** | `usWinAscent` / `usWinDescent` are 980 / 250 instead of 1010 / 280, so the overshoot of box drawing lies outside the Windows clipping box; the STAT table is gone; the family is called "VarcodaMono Nerd Font" |

One prompt line with Powerline separators and icons was rendered with FreeType at 14 and 28 px and read by eye. No terminal and no prompt theme was run.

## Italics (since 1.3.0; the lowercase is written since 1.4.0)

| Claim | Validated by (`test_italics.py`) | Result |
| --- | --- | --- |
| Five italic styles exist as TTF, OTF, WOFF2 and stay monospaced | `test_files_exist_and_stay_monospaced` | pass |
| Italic angle −9.5°, caret slope, ITALIC/BOLD bits, style linking, STAT axes | `test_italic_metadata` | pass |
| Same line box, x-height, character set and features as the upright | `test_italic_metadata`, `test_same_characters_and_features_as_the_upright` | pass |
| Letters are slanted; box drawing, blocks, arrows, shapes, Powerline are identical to the upright | `test_letters_are_slanted_and_joining_glyphs_are_not` | pass |
| The lowercase is written: exit strokes of `a d h i m n u` reach at least 35 units beyond their stem at the baseline, `f` reaches the descender line, `ss02` and `ss05` equal the defaults, `ą` follows `a` | `test_italic_letterforms` | pass |
| Italic outlines are clean: the same number of contours in all five weights, no slivers, no micro-segments, integer coordinates | `test_italic_outlines_are_clean_and_consistent` | pass |
| Ligatures and stylistic sets shape exactly as in the upright, all advances 600 | `test_ligatures_and_sets_shape_like_the_upright` (TTF, OTF) | pass |
| One advance at 10–24 px hinted; fontconfig reports slant 100, spacing 100 | `test_hinted_advances_and_fontconfig` | pass |
| OpenType Sanitizer | `test_opentype_sanitizer` | pass |
| Ink stays close to the cell | `test_ink_stays_close_to_the_cell`: at most 52 units over the right edge (V, W in Bold Italic); ď ľ ť up to 79; of the written lowercase, the top of `f` leans furthest: 24 units in Bold Italic | pass, with that stated tolerance |

Viewed by eye in `specimens/specimen.png` (with the italic of 1.3.0 next to it), `specimens/code-samples.png`,
`assets/weights.png`, the test sheets at 10–18 px, in all five weights at display size, and in Chrome on
Windows 11 at 12–20 px. 84 glyphs of each italic differ from 1.3.0: the fifteen redrawn letters and what is
built from them. **Not done for the italics:** the small-size look-alike bitmap tests of the upright were
not repeated, and no italic was looked at on macOS.

Known weakness: the slant is a shear, so the weight of curves varies by up to about 3 % of the stem around a
bowl.

## Chrome on Windows 11 (since 1.4.0, repeated for 1.5.0)

`tests/rendering-tests/index.html`, with the ten TTFs embedded, was opened in headless Chrome 157 on Windows 11.
Chrome rasterises with DirectWrite and shapes with HarfBuzz there, as VS Code and Cursor do. Read from the
page's own report:

| Measurement | Expected | Result |
| --- | --- | --- |
| The ten faces | loaded | all ten loaded |
| 20 × `i`, 20 × `M`, 20 × Bold `M`, 10 × italic `fa`, at 16 px | 192 px | 192 px each |
| Operators with and without ligatures | equal widths | 220.8125 px both |
| Line height at 20 px | 24.6 px | 25 px |

The screenshot was read by eye at 11–24 px (upright) and 12–20 px (italic, all five weights at 20 px). This is
evidence for the browser text stack on one machine. It is not evidence for an installed font, for font menus or
for an editor's own settings.

## Claimed features and their validation

| Claim | Validated by | Result |
| --- | --- | --- |
| Every glyph is 600 units wide | `test_every_advance_width_is_one_cell`, hinted advances 8–32 ppem, fontconfig `spacing=100` | pass |
| Nothing moves glyphs off the grid | no GPOS/kern table (`test_no_kerning_or_positioning…`) | pass |
| Same line height on all platforms | hhea = typo = 980/−250/0, `USE_TYPO_METRICS`, win 1010/280 (`test_vertical_metrics`) | pass |
| No clipping | all glyphs inside the line box; tallest the stacked capitals `Ǖ Ǘ Ǚ Ǜ` 970 < 980 (since 1.9.0; before, ĥ 936), lowest cedilla −196 > −250 (`test_glyphs_stay_inside_their_cells`, `test_new_letters_stay_in_the_line_box`) | pass |
| Basic Latin, Latin-1, Latin Extended-A, box drawing, blocks complete; Latin Extended-B for living languages | `test_unicode_coverage`, `test_latin_extended_b_for_living_languages` (all 22 fonts) | pass |
| Variable fonts with a weight axis, the five weights as named instances | `test_variable.py` (28 tests): axis, instances and STAT, features, each instance against its static font, advances at in-between weights, fontTools' interpolation check, fidelity between weights, OpenType Sanitizer, web files, reproducible build | pass |
| Five weights, correct style linking | `test_names_and_style_linking`, `test_weights_are_ordered`, fontconfig weights 50/80/100/180/200 | pass |
| Look-alikes stay distinct | outline test (46 pairs, among them `0 Ø`, `D O`, `y g`, `y v`, `b h`, `$ S`, `G C`, `6 8`, `O Q`, `i 1`, `i l`, `ə e`, `ə a`, `Ə O`, `ƒ f`, `* +`) and hinted bitmaps at 12–16 px, all ten styles (26 pairs: `0O 1l 1I lI l| 5S 8B ., :; `' 2Z {( }) 1| I| '" yv yg qp 68 98 [( ]) i1 il *+`) | pass |
| `rn` / `cl` do not fuse | `test_adjacent_letters_do_not_fuse` at 12, 13, 14 px, all weights | pass |
| Operators and brackets share one axis | `test_operators_and_brackets_are_centred_on_the_axis` (± 2 units; asterisk ± 20) | pass |
| Punctuation is no longer undersized | `test_punctuation_is_not_undersized`, measurements below | pass |
| 33 ligatures substitute, keep the grid, and are optional | HarfBuzz shaping with `calt` on and off for every ligature, TTF and OTF; long runs; 400 random operator strings per font; ink stays inside the cells at 14/16/20 px | pass |
| The operators named in the 1.4.0 brief | `test_everyday_operators_have_their_ligature`: all twenty have their ligature, and since 1.5.0 `\|=`; the nullsafe `?->` is `?` and the arrow; `**=`, `??=`, `\|\|=` and `/*=*/` keep the longer ligature and a plain `=` | pass |
| Ligatures work in a browser | width of ligated text = width of plain text: read from the test page and from the web archive in Chrome on Windows 11; headless Chromium test (*CI*) | pass |
| `<=` and `>=` are compact | `test_comparison_ligatures_are_not_stretched`: ink within ±0.62 of the advance, height more than 0.6 of the width, mirror images, centred on the operator axis | pass |
| `zero`, `ss02`–`ss08` | HarfBuzz shaping, outline checks that the default `q` and `m` differ from `q.ss06` and `m.ss07` and that the dotted, slashed and plain zero share one ring, feature names in the name table; nothing is on by default; `ss01` raises the asterisk (since 2.0.0; it changed nothing from 1.3.0 to 1.9.0); `ss08` turns back exactly the four equality ligatures | pass |
| Box drawing and Powerline separators join | overshoot test on outlines, seam test on hinted bitmaps (box drawing) | pass |
| WOFF2 equals the TTF | `test_webfont_matches_the_ttf` | pass |
| Fonts install and resolve by family name | Linux: fontconfig scan and Chromium using the installed family (*CI*). Windows 11: DirectWrite and GDI list the installed 1.5.0 files as described above | pass |
| Sources match binaries, no outline debris | `test_ufo_sources_match_fonts`, `test_sources_have_no_outline_debris` | pass |
| `rename-family.py` works | a copy renamed to "Vector Mono", rebuilt, all tests passed | pass (manual run) |

## Measured before and after (Regular, thousandths of the em)

`python scripts/compare-fonts.py <fonts…>` prints the full table.

| | 1.000 | **1.2.0** | JetBrains Mono | Fira Code | Iosevka |
| --- | ---: | ---: | ---: | ---: | ---: |
| Advance | 600 | 600 | 600 | 600 | 500 |
| x-height | 540 | 540 | 550 | 526 | 520 |
| Line height | 1230 | 1230 | 1320 | 1312 | 1250 |
| Stem of n | 78 | **84** | 90 | 85 | 78 |
| Counter of n | 280 | 264 | 238 | 231 | 216 |
| Lowercase rhythm, CV of stem gaps | 35 % | 35 % | 37 % | 36 % | 39 % |
| Capital rhythm, CV | 33 % | 33 % | 30 % | 28 % | 30 % |
| Period | 124×125 | **150×150** | 166×166 | 176×176 | 156×156 |
| Comma | 156×294 | **189×319** | 210×311 | 176×344 | 172×363 |
| Single quote | 80×241 | **94×270** | 97×300 | 105×260 | 86×330 |
| Asterisk | 344×360 | **404×426** | 530×516 | 503×480 | 424×400 |
| Plus | 410×410 | **438×438** | 470×470 | 469×468 | 372×386 |
| Parenthesis width | 180 | **286** | 300 | 302 | 295 |
| Bracket width | 213 | **240** | 245 | 250 | 276 |
| Brace width | 285 | **336** | 430 | 334 | 316 |
| j side bearings | 112 / 201 | **99 / 174** | 85 / 144 | 96 / 155 | 20 / 137 |
| r side bearings | 135 / 81 | **121 / 77** | 111 / 66 | 106 / 70 | 124 / 49 |

Rhythm is the coefficient of variation of the white gaps between stems in `nihmulnhimun` and
`HIUHLHIHUH`; lower is more even.

## Shape character: the Saira direction

Saira (Regular, from `@fontsource/saira` 5.3.0) was measured, not copied. "Squareness" is the area inside the
outer contour divided by its bounding box: 1.0 for a rectangle, 0.785 for an ellipse.

| | 1.000 | **1.2.0** | Saira | JetBrains Mono |
| --- | ---: | ---: | ---: | ---: |
| Squareness of `o` | 0.867 | **0.893** | 0.910 | 0.862 |
| Squareness of `O` | 0.869 | **0.895** | 0.917 | 0.897 |
| Squareness of `0` | 0.879 | **0.897** | 0.919 | 0.892 |
| Squareness of the period | 0.898 | **0.979** | 1.000 | 0.812 |
| Ascender / cap height | 1.050 | **1.072** | 1.080 | 1.000 |

**The squared `y` was tested and not made the default.** Saira's `y` is a `u` with a hooked descender.
Built that way, hinted bitmaps of `y` and `g` differed by only 20–28 % of their ink at 12–16 px (the
project's threshold for look-alikes is 30 %); with a shorter hook, `y` and `u` differed by 19–26 %. The
diagonal `y` stays the default and the squared form is `ss05`.

**Side effect found and fixed:** with a squarer `O`, the outline difference between `D` and `O` fell to
14 % in one weight (threshold 15 %). `D` now has tighter corners; all weights pass.

**`p` and `q`.** The default `q` now has a tail; `p`/`q` is part of the hinted look-alike test and passes
at 12–16 px in all weights. One pair is knowingly below the project's 30 % bar and is not in the test:
`q` and `g` differ by 21–24 % of their ink at 12–16 px (they share the bowl and differ only in the
descender). This is not new: with the old mirror-image `q` it was 19–23 %.

**Blade cut:** the angled ends of `b d h k t p` (and of `q.ss06`) rise 32 % of the stem width (27 units in Regular, about a
third of a pixel at 14 px). The baseline, x-height and cap-height consistency tests at 12–16 px still pass;
the cut is a display-size detail and is not visible in small text.

## Ink density (per cent of the text area, hinted greyscale)

From `tests/visual-regression/density.md`.

| | 10 px | 11 px | 12 px | 13 px | 14 px | 16 px | 18 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.000 Regular | 12.3 | 10.5 | 12.1 | 10.8 | 12.4 | 11.1 | 11.1 |
| 1.5.0 Regular | 13.4 | 11.5 | 13.1 | 11.6 | 13.5 | 12.0 | 12.1 |
| **1.6.0 Regular** | 14.3 | 12.3 | 14.2 | 12.5 | 14.4 | 13.0 | 13.0 |
| 1.6.0 Medium | 16.0 | 13.8 | 16.0 | 14.0 | 16.3 | 14.5 | 14.4 |
| 1.5.0 Medium | 15.1 | 13.0 | 14.9 | 13.1 | 15.3 | 13.7 | 13.7 |
| JetBrains Mono | 13.2 | 12.4 | 13.6 | 12.9 | 13.9 | 12.7 | 13.0 |
| Fira Code | 12.0 | 11.3 | 12.4 | 11.7 | 12.6 | 11.5 | 11.8 |
| Iosevka | 15.2 | 12.7 | 15.1 | 15.2 | 14.7 | 14.8 | 14.4 |

Caveat: the reference files are the web subsets from `@fontsource`, which may carry different hinting from
the desktop releases of those fonts. The numbers show order of magnitude, not a ranking.

## Visual regression

`tests/visual-regression/before-after-dark.png` and `before-after-light.png` set the same two lines in the
1.000 Regular and the current Regular at 10, 11, 12, 13, 14, 16 and 18 px, pixel for pixel and enlarged
3×. Reviewed by eye: squarer bowls, square and larger dots, larger quotes and asterisk, deeper
parentheses, wider braces, slightly darker text; no glyph became less distinct. Regenerate with `python scripts/make-regression.py`.

## fontbakery findings

| Result | Check | Assessment |
| --- | --- | --- |
| WARN | `soft_hyphen` | U+00AD belongs to Latin-1, which is covered completely |
| WARN | `contour_count` (uni00AD only) | the soft hyphen is drawn visibly on purpose, so it shows up in source code |
| WARN | `alt_caron` | ď is an outline, not a composite, so fontbakery cannot inspect it; ď ľ ť Ľ use the apostrophe-shaped caron |
| ERROR (OTF) | `opentype/monospace` | the check reads the `glyf` table and crashes on CFF fonts; the same properties are covered by the test-suite |
| WARN (variable) | `mandatory_avar_table` | each named weight is a master at its own value, so the stem progression is in the masters; an `avar` would only bend the axis between them |

## Not validated

- **Windows:** GDI ClearType rendering, VS Code, Cursor, Windows Terminal, the PowerShell console, JetBrains IDEs.
  The fonts are installed and listed correctly; their DirectWrite rendering was seen only through Chrome.
- **macOS:** installation, Core Text rendering.
- **Editors:** no editor was run. Chrome on Windows shares its text stack with VS Code and Cursor; that is
  evidence for the rendering, not for an editor.
- **Powerline separators at small sizes:** outline overlap is tested; hinted seams were only tested for
  box drawing.
- **Nerd Font files in use:** built and measured, one prompt line rendered; no terminal and no Oh My Posh theme was
  run, so the rounded separators of 2.0.0 have not been seen in a prompt.
- **VS Code, Cursor, Windows Terminal, PowerShell:** not run. Real applications remain the largest gap.
- **The variable fonts in applications:** seen in Chrome on Windows only; not installed, not tried in an editor,
  a terminal or on macOS. They are not hinted, so Windows GDI and small sizes will look softer than the static
  TTF files.
- **Trademark and repository-name clearance:** see `docs/BRANDING.md`.
