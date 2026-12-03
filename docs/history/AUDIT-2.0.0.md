# Audit and change report: Varcoda Mono 2.0.0

The round after 1.9.0 (2 December 2026): the symbols that code leans on most, contextual alternates and stylistic
sets. Earlier audits: `AUDIT-1.9.0.md` and before.

The brief asked for the non-alphanumeric set to be upgraded while letters, figures and the core metrics stayed
untouched, and set hard limits: only the parametric sources in `scripts/fontsrc/` (plus tests and documentation)
change, never the UFO files or `features.fea` by hand; the grid (UPM 1000, advance 600, cap height 720, x-height
540), the operator axis (320 ± 2) and the bracket span (−160 to 800) stay; every glyph keeps one contour structure
across the weights; the fidelity limits between weights hold (mean deviation at most 3.0 units, thickest difference
at most 16); and no test threshold is loosened. All of these held (§6, §8).

## 1. Method

- **State of the tree:** 1.9.0 with the reproducibility fix of PR #5 (`4e5ac35`); its Regular, Bold and Italic are
  byte-identical to the 1.9.0 release. The test bench's baseline moved from `tests/baseline/v1.800/` to `v1.900/`.
- **Look-alikes, three measures:**
  - *Outline*: the suite's unhinted 48 px test.
  - *Hinted*: FreeType at 12–16 px, the suite's `test_lookalikes_stay_distinct_at_small_sizes`.
  - *Shape*: the measure of `AUDIT-1.7.0.md` §1, which cannot be raised by moving a glyph within its cell.

  Decisions were made on *shape*. Moving the stem of `{` raised the hinted `{ (` of Regular from 73 to 90 and 104 %
  while its shape stayed at 40–41 %: the hinted score rewards position, not drawing.
- **Experiments:** each variant was built as TTF only for three styles (about 2.5 s) from parameters of the
  sources, and scored; the chosen ones were then built in full.
- **Small sizes:** hinted text at 10–14 px, enlarged, and the outlines at 600 ppem, read by eye. These judgements
  carry no numbers; they are marked *seen*.
- **Interpolation:** `scripts/check-interpolation.py --fidelity` before and after, on the same tree.
- **Yardsticks:** JetBrains Mono, Fira Code and Iosevka were not measured again; their `{ (` range (68–77 %) is
  quoted from `AUDIT-1.9.0.md`.

## 2. Stage 1 findings (1.9.0)

Shape, per cent of the smaller glyph's ink; upright Light / Regular / Medium / SemiBold / Bold.

| Pair | 1.9.0 | Reading |
| --- | --- | --- |
| `{ (` | 44 / 44 / 40 / 36 / 33 | the weakest pair in code; yardsticks 68–77 % |
| `} )` | 44 / 43 / 40 / 37 / 33 | the same |
| `* +` | 68 / 56 / 54 / 50 / 47 | carried over from 1.7.0 |
| `[ (` | 68 / 59 / 54 / 47 / 42 | |
| `{ [` | 44 / 41 / 40 / 38 / 36 | not to get worse |
| `{ \|` | 59 / 51 / 49 / 45 / 44 | not to get worse |

The italics were within 4 points of the uprights in every pair.

| Glyph (Regular) | 1.9.0 | Finding |
| --- | --- | --- |
| `{` | 66, −160, 447, 800; a level beak cut off 74 units deep | the beak is what keeps `{` apart from `\|`; the round of `(` is what keeps it apart from `{` |
| `(` | 177, −160, 466, 800; 289 units wide | a shallow arc: closer to `{` than the yardsticks' parentheses |
| `*` | 91, 115, 509, 553 | arms of even width; `* +` the second weakest pair |
| `-` | 92..508 | 12 units inside `+` and `=` |
| `=` | 110 units between the bars (Bold 90) | `===` merges into a block at 10–11 px in Bold |
| `~` | 120 units thick through the middle (Bold 161), a bar 76 | heavier than the signs around it |
| `^` | 95, 396, 505, 728; a cut mitre at the top | a different construction from `<` |
| accent tilde | under each hump a slit: Light 40 units, Regular 27, Medium 14, SemiBold a sliver | in Medium the slit is narrower than the pen and leaves a spur |

Interpolation as drawn: 577 of 680 upright glyphs and 578 italic ones compatible; after the build's pass all of them.

## 3. Strategy

1. Separate `{` and `(` by changing the parenthesis more than the brace, because every brace-only variant in 1.7.0,
   1.8.0 and this round traded `{ (` for `{ [` or `{ |`.
2. Make `*` more of a star and less of a blot, without shrinking it.
3. Bring `- = ~ ^` into one family with `+ < >`: lengths, gaps, weights and angles.
4. Add only what code uses: four ligatures, a colon that follows the operators, a raised asterisk as an option,
   the rounded Powerline separators.
5. Change nothing among the letters and figures, and check that after every step.

## 4. Changes: before, after, reason

### 4.1 `{ }` and `( )`

Shape `{ (` / `{ [` / `{ |`, Light / Regular / Bold:

| Variant | Construction | `{ (` | `{ [` | `{ \|` | Decision |
| --- | --- | --- | --- | --- | --- |
| 1.9.0 | | 44 / 44 / 33 | 44 / 41 / 36 | 59 / 51 / 44 | |
| a0 | a pointed beak | 41 / 40 / 31 | 37 / 34 / 30 | 42 / 40 / 37 | worse; the sharp tip renders faint at 14 px (seen) |
| b5 | tighter corners and shoulders | 50 / 46 / 36 | 31 / 27 / 24 | | rejected: `{ [` falls |
| b6 | | 56 / 53 / 44 | | | reads as an arrowhead on a bracket (seen) |
| p3 | the plain pointed brace, a rounder `(` | 59 / 52 / 44 | | | the parenthesis carries the gain |
| c5 | a concave beak, round `(` | 68 / 63 / 54 | | 37 / 33 / 29 | rejected: `{` starts to look like `\|` |
| d3 | a full quarter-ellipse `(` | 82 / 69 / 58 | | 43 / 41 / 37 | `{ \|` too low |
| **f4** | the 1.9.0 brace whose level beak tapers over its last 72 units to a 10-unit tip, with d3's `(` | **79 / 68 / 57** | **44 / 41 / 36** | **58 / 50 / 43** | chosen; holds at 13 px in Regular and Bold (seen) |

The beak size alone (e1–e5) left `{ |` at 43–46 % in Regular whatever its length: the long, level beak of 1.9.0 is
what keeps `{` apart from `|`, so it stayed, and only its end became a point.

**After** (all weights): `{` 58, −160, 447, 800, its tip 10 units high at 0.097 of the advance; `}` mirrors it.
`(` is a quarter ellipse from x = 165 whose ends run out level at the bracket height: Regular 165..508 (343 units
wide, 289 before), Light 165..494, Bold 165..525.

### 4.2 `*`

Shape `* +`, Light / Regular / Bold:

| Variant | Arms | `* +` | Decision |
| --- | --- | --- | --- |
| 1.9.0 | even width | 68 / 56 / 47 | |
| h1–h4 | tapered only (hub 0.60–0.80, tips 1.12–1.35 of the width) | 60–71 / 52–58 / 44–49 | barely helps |
| i2 | tapered, upright arm 0.85 long | 68 / 61 / 55 | adopted first; fills in at 10–11 px after the full build (seen) |
| j1 | upright arm 0.78 | 72 / 65 / 58 | clogs into a square in `**` at 12 px (seen) |
| q1–q5 | full arms at the 1.9.0 size | – / 49–56 / 39–47 | at or below 1.9.0 |
| **r1** | full arms 0.385 of the advance long (0.365), hub 0.65, tips 1.3 of the width | **75 / 62 / 52** | chosen; open at 10–13 px (seen) |

Hinted, r1: Regular 83 %, Bold 61 %. `asterisk.raised` (§4.5) uses the same drawing at 0.30 of the advance,
centred on the x-height.

### 4.3 `- = ~ ^`

| Glyph | 1.9.0 | 2.0.0 | Notes |
| --- | --- | --- | --- |
| `-` | Regular 92..508, Bold 84..516 | 84..516, 76..524 | 4 units inside `+` and `=` in every weight; `-> <- --` and the soft hyphen follow |
| `=` | gap 110, Bold 90 | 124, Bold 104, Light 142 | `== === != !== => <=> ≠ ≡` follow; Bold `===` shows three bars at 10–11 px (seen) |
| `~` | 120 units thick through the middle, Bold 161 | 98, Bold 135 | slope through the middle 1.0 of the amplitude (1.9). Tried: 1.2 (105 / 143), 1.4 (109 / 149). Bounds unchanged; `- ~` 73 → 71 % (Bold 58 → 56) |
| `^` | 95, 396, 505, 728, cut mitre | 131, 396, 469, 728, sharp tip | the `<` turned upright. Arms ending at 410 (as briefed) made it 324 units narrow, a solid arrowhead in Bold (seen); they end at 396 |

### 4.4 The colon on the operator axis

`colon.math` is the colon raised by 50 units, centred on the operator axis (Regular 217, 50, 383, 590). A `calt`
lookup after the ligatures substitutes it between figures (`12:30`), before `:` or `=`, and after `?` or a raised
colon (`a ?: b`, `:::`). The `::` ligature draws its colons there too. Not raised, by design: prose (`a: b`), the
colon of `a ? b : c` and of `key: value`, and everything with `calt` off.

### 4.5 Ligatures and `ss01`

- `..` and `...`: dots 0.76 of the advance apart (Regular `..` −311..311, `...` −839..239). `<>`: both chevrons
  whole, 46 units apart. `=~`: `=` and `~` closed up (−481..491). Guards keep `..=` `..<` `....` `=~~` `<<>` `<>>`
  plain; `==~` shapes as the `==` ligature and `~`.
- `ss01` Raised asterisk replaces every `*` with `asterisk.raised`. Its lookup comes before `calt`, so `** /* */ *=`
  are not joined while it is on. It was the dotted zero until 1.3.0 and empty since; anyone who left it on gets the
  raised asterisk.

### 4.6 Powerline

U+E0B4 and U+E0B6 are half a superellipse of the family's squareness, base on the cell's overshoot like U+E0B0
and U+E0B2 (E0B4 −20, −280, 600, 1010; E0B6 its mirror image). U+E0A3 (column number) is C over N, drawn like the
line number U+E0A1. All three stay upright in the italics. The Nerd Font patcher keeps them (`--careful`), so its
completeness check moved from U+E0B4 to U+E0C0.

### 4.7 The accent tilde of Medium

The spur was not a handle problem: in Medium the counter under each hump narrows to 14 units (capitals 11), less
than the pen can draw. Rejected: stamping the pen along the hooks (the slit stayed; Light gained a second contour)
and a flatter middle (point counts differed between weights, and the outline showed kinks at 600 ppem). Done:
slits narrower than 20 units are filled. Medium and the sliver of SemiBold close; Light (40) and Regular (27) keep
their open counters.

### 4.8 Reproducible variable fonts (PR #5)

After 1.9.0 the variable fonts built on Windows did not match the Linux CI build. `fontsrc/compat.py` chose a
contour's start point among anchors whose costs differed only in the last bits of `atan2`, which differ between
platforms. Costs are now rounded and equal costs go to the closest anchor. 274 glyphs of the variable fonts start
their contours elsewhere, with the same outlines; the static fonts did not change.

### 4.9 The version number

ufo2ft stores the minor version as a fraction: 1.10.0 becomes fontRevision 1.1, below 1.9, and fontconfig and Font
Book prefer the higher number when both are installed. With `ss01` changing its meaning as well, the release is
2.0.0 ("Version 2.000"). The roadmap moved its 1.10.0 plans to 2.1.0 and its 2.0.0 plans to 3.0.0.

## 5. Results

Shape, 1.9.0 → 2.0.0, Light / Regular / Medium / SemiBold / Bold:

| Pair | Upright 1.9.0 | Upright 2.0.0 | Italic 2.0.0 |
| --- | --- | --- | --- |
| `{ (` | 44 / 44 / 40 / 36 / 33 | **72 / 66 / 63 / 60 / 59** | 77 / 72 / 67 / 63 / 60 |
| `} )` | 44 / 43 / 40 / 37 / 33 | **72 / 66 / 63 / 61 / 59** | 78 / 74 / 69 / 66 / 62 |
| `* +` | 68 / 56 / 54 / 50 / 47 | **75 / 62 / 59 / 55 / 52** | 76 / 62 / 59 / 55 / 52 |
| `[ (` | 68 / 59 / 54 / 47 / 42 | **79 / 74 / 72 / 69 / 68** | 79 / 78 / 75 / 72 / 69 |
| `{ [` | 44 / 41 / 40 / 38 / 36 | 44 / 41 / 40 / 39 / 36 | 45 / 41 / 41 / 38 / 36 |
| `{ \|` | 59 / 51 / 49 / 45 / 44 | 58 / 50 / 48 / 44 / 43 | 58 / 51 / 48 / 45 / 43 |

Hinted, upright after: `{ (` 95 / 80 / 73 / 69 / 65, `* +` 97 / 83 / 72 / 68 / 61, all above the test's 30 %. An
independent run of the shape tool on Regular gave `{ (` 44 → 66, `[ (` 59 → 74, `* +` 56 → 62, and the other pairs
of the list unchanged.

## 6. What did not change

Outlines of Regular, Bold and Italic against 1.9.0: 33 glyphs differ, all of them `( ) { } * - = ~ ^`, the soft
hyphen, `⇐ ⇒ ⇔ ≠ ≡` and the 18 ligatures built from them. No letter and no figure; in Medium the tilde accents of
`ã ñ õ ĩ ũ` (§4.7). The grid, the line box, the pens, the axis and every metric are those of 1.9.0. Nine glyphs are
new (689 in all, 605 characters).

## 7. Evaluated and left alone

- **`< >`:** their arms already match the `-` bar (75 against 76 units in Regular, 101 against 102 in Bold).
- **A split dollar sign (`ss09`):** the default `$` already has its bar only above and below the S.
- **The comma and semicolon:** scores unchanged; not redrawn.
- **`^` at 410:** see §4.3.

## 8. Validation

- `python -m pytest tests`: 831 passed, 8 skipped (fontconfig, Chrome) on Windows 11; 839 of 839 in CI on Ubuntu.
- fontbakery 1.1.0, no FAIL: TTF 30 WARN / 715 PASS, OTF 10 ERROR (fontbakery crashing on CFF) / 10 WARN / 635
  PASS, variable 6 WARN / 183 PASS, the same as 1.9.0. ufolint: 10 of 10.
- Interpolation: 689 of 689 compatible after the pass, upright and italic (as drawn 592 and 593). Halfway between
  neighbouring weights: worst mean deviation 2.78 units (upright) and 2.74 (italic); thickest difference 16 units
  upright (the accent tilde between open Regular and closed Medium) and 12 italic.
- Windows 11 and a Linux container build the same bytes for all 36 font files and every UFO file.
- Nerd Fonts 3.5.1: 20 of 20 files pass the build's own check; 10,870 code points added to each.

## 9. What is still weak

- **`{ [` and `{ |`** stay at 36–45 % and 43–58 %, and Bold `{ (` (59 %) and `* +` (52 %) are the lowest of the new
  values; the yardsticks were not measured again.
- **Hinted Light:** `{ (` fell from 102 to 95 % (Light Italic 104 to 93) while its shape rose; still far above 30 %.
- **`===` in Regular** still merges at 10–11 px; `ss08` remains the remedy.
- **Fidelity margin:** the thickest difference between weights is 16 units, exactly the limit.
- **Seen, not measured:** the asterisk's open hub at 10–13 px. The half-angle of the new `^` follows from the `<`
  construction and was not measured again, nor was the compactness of `<=` and `>=`.
- **Carried over:** `g q` 25 %, `3 J` 37 %, unhinted variable fonts, no editor or terminal driven; the rounded
  separators have not been seen in a real prompt.
