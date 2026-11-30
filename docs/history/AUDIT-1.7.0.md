# Audit and change report: Varcoda Mono 1.7.0

A glyph-by-glyph review of every character of 1.6.0, what was changed and why, and what was looked at and kept
(29 November 2026). Earlier audits: `AUDIT-1.6.0.md`, `AUDIT-1.5.0.md`, `AUDIT-1.4.0.md`, `AUDIT-1.3.0.md`,
`AUDIT-1.000.md`.

The brief in one line: *inspect every letter, figure, punctuation mark, symbol, ligature and the italic one by one
against a set of technical and monospaced reference typefaces, and improve the details that matter for
recognition at 10–16 px, without redesigning the family or touching the grid.*

## 1. Method

- **State of the tree:** Git at tag `1.6.0`. A fresh build reproduced all 30 committed fonts byte for byte before
  anything was changed.
- **References.** Ten typefaces under the SIL Open Font License, five from the technical display genre and five
  monospaced coding fonts, were rendered next to Varcoda Mono from their `@fontsource` 5.3.0 web subsets: the
  alphabets, figures, programming signs and two code samples, at display size and at 12–14 px. They were looked at
  and measured for construction, proportions and how their signs separate at small sizes. No outline, metric or
  file of theirs is in this repository, and nothing was traced or copied. JetBrains Mono is the numeric yardstick in
  the tables, as in the earlier audits (`docs/COMPARISON.md`).
- **By eye:** every ASCII glyph at 100–300 px in Light, Regular and Bold, upright and italic; the rest of the
  character set on `assets/glyph-overview.png`; code at 10–16 px on a terminal grid (FreeType, hinted greyscale);
  the test bench in headless Chrome on Windows 11 (DirectWrite, the renderer of VS Code).
- **Look-alikes, two measures.**
  - *Hinted*, the measure of `tests/rendering-tests`: two characters rendered at the same place at 12–16 px, the
    absolute difference divided by the ink of the lighter one, minimum over the sizes.
  - *Shape*, new for this audit: the same, unhinted, but each glyph is rendered at eight sub-pixel offsets and may
    shift by up to one pixel; the smallest difference counts. It cannot be raised by moving a glyph in its cell.
  Why the second: an early variant of `g` that only moved the letter 12 units to the left raised the hinted score
  of `g q` from 21 % to 38 % without changing a single curve. Every decision below was taken on the shape measure,
  and every variant was also looked at, large and at 10–14 px.

## 2. Findings: the weakest pairs of 1.6.0

Shape measure, minimum over 12–16 px. Bold in brackets where it is the weaker weight.

| Pair | Varcoda Mono 1.6.0 | JetBrains Mono | Finding |
| --- | ---: | ---: | --- |
| `6 8` | 24 % (19 %) | 70 % (57 %) | **the closest pair of figures.** The arm of `6` curls over the top and down the right side to 75 % of the cap height; at small sizes its upper counter closes. Not in any earlier audit |
| `9 8`, `6 9` | 41 %, 35 % (33 %, 29 %) | 90 %, 99 % | the same drawing, turned |
| `{ (` | 39 % (30 %) | 68 % (60 %) | the middle point of the brace was short; at 12–16 px the brace read as a parenthesis with a bump |
| `[ (`, `[ \|` | 52 %, 27 % (38 %, 22 %) | 71 %, 30 % | short bracket arms: in Bold the bracket closes towards `(` and `\|` |
| `` ` ' `` | 63 % (61 %) | 179 % | the steep backtick (44°) covered much of the place of the apostrophe and turned into a vertical smudge at 12–14 px |
| `g q` | 21 % | 33 % | the same bowl, different only below the baseline |
| `O Q` | 18 % (17 %) | 23 % (16 %) | still the closest capital pair after 1.6.0 |
| italic `g y` | 21 % | 18 % | the italic `y` was the hooked form (a `u` with a descending stem), the form the roman rejected as its default for exactly this reason |
| italic `u y` | 35 % | 57 % | same cause |
| `* +` | 56 % (47 %) | 89 % | both centred on the operator axis |
| `: ;` | 42 % | 52 % | |
| `$ S`, `1 I` | 31 %, 27 % | 33 %, 30 % | level with the yardstick: no finding |

Ligatures, by eye at 10–14 px: **`--` closed into one long dash** (the two bars were 45 units apart; `--help`
read as `—help`), and **`++` shared one bar** and read as a ladder rather than as two plus signs.

## 3. Glyph-by-glyph audit

Every character of ASCII, the italic lowercase and the ligatures. *Changed* glyphs are detailed in section 4.
Percentages are the shape measure unless marked *hinted*.

### Capitals

| Glyph | Looked at | Verdict |
| --- | --- | --- |
| `A` | flat apex; the bar is low (0.215 of the cap height), which balances the narrow upper counter of a 600-unit cell. The lower counter stays open in Bold at 12 px | kept |
| `B` | narrower upper bowl, straight stem, square corners; `8 B` 36 % (Bold 32 %), ≥ 31 % hinted in every style | kept |
| `C` `G` | horizontal cuts at 26.5 / 73.5 %; the bar of `G` reaches past the centre; `C G` 31 % (yardstick 22 %) | kept |
| `D` | square left corners, tighter right corners than `O`; `D O` 21 % (yardstick 19 %) | kept |
| `E` `F` `H` `L` `T` | proportions and bar heights consistent with the grid | kept |
| `I` | full slabs; `1 I` 27 % (yardstick 30 %), `l I` 54 % | kept |
| `J` | top bar distinguishes it from `U`-like hooks | kept |
| `K` `X` `Y` | `K X` 68 %, `V Y` 81 % (hinted) | kept |
| `M` `N` `W` | the middle vertex of `M` stops at 0.36 of the cap height; reduced pens keep `M W` open in Bold | kept |
| `O` | superelliptic ring | kept |
| `P` `R` | | kept |
| `Q` | closest capital pair | **changed** |
| `S` `$` | `$ S` 31 % (yardstick 33 %) | kept |
| `U` `V` `Z` | | kept |

### Lowercase

| Glyph | Looked at | Verdict |
| --- | --- | --- |
| `a` | double-storey; `a o` 42 % (hinted) | kept |
| `b` `d` `h` `k` | the blade cut on the ascenders, flat shoulders | kept |
| `c` `e` | open apertures, kept on purpose (`AUDIT-1.6.0.md`, section 4) | kept |
| `f` `t` | crossbars at the x-height, tails into the next cell's white | kept |
| `g` | closest lowercase pair with `q` | **changed** |
| `i` `j` `l` | dot clear of the stem at 11–16 px (tested); `1 l` 60 %, `l I` 54 %; `i l` and `l \|` 77 % (hinted) | kept |
| `m` `n` `u` | the short middle leg of `m` | kept |
| `o` `p` `s` `v` `w` `x` `z` | | kept |
| `q` | the short tail to the right is part of the family's identity; a plain `q` stays `ss06` | kept |
| `r` | sits right of the optical centre (known since 1.6.0); moving it again would undo that release's evening of `rl` `ri` | kept |
| `y` | the diagonal form is the roman default | kept (the italic changed) |

### Figures

| Glyph | Looked at | Verdict |
| --- | --- | --- |
| `0` | dotted; `0 O` 38 % (yardstick 20 %), `0 8` 36 % | kept |
| `1` | flag and foot bar | kept |
| `2` `4` `7` | straight diagonals cut horizontally | kept |
| `3` | `3 8` 46 % (yardstick 67 %); opened in 1.6.0, not reopened | kept |
| `5` | `5 S` 43 %, `5 6` 44 % → 57 % through the new `6` | kept |
| `6` `9` | closest pair of figures | **changed** |
| `8` | waisted; the upper ring is narrower | kept |

### Punctuation and programming signs

| Glyph | Looked at | Verdict |
| --- | --- | --- |
| `( )` | one continuous round curve, centred on the operator axis | kept |
| `[ ]` | arms too short in Bold | **changed** |
| `{ }` | middle point too short | **changed** |
| `< >` | open by 54°, on the operator axis | kept |
| `/ \ \|` | `\|` is taller and descends; `/` and `\|` cannot be confused | kept |
| `! ?` | large dots; the hook of `?` is recognisable at 10 px | kept |
| `@` | squared spiral around a single-storey `a`; `@ a` 175 % (hinted) | kept |
| `#` | upright: sharper at 12–16 px than a slanted one | kept |
| `%` `&` `^` `~` | reduced pens keep the counters open in Bold | kept |
| `*` | six arms, centred on the operator axis | kept (section 5) |
| `+ - = _` | one axis and one width; `__` stays countable | kept |
| `: ; . ,` | large dots and a long tail; `: ;` 42 % | kept |
| `' "` | straight ticks, distinct from `‘ ’ “ ”` | kept |
| `` ` `` | turned into a vertical smudge | **changed** |

### Ligatures

| Ligature | Verdict |
| --- | --- |
| `->` `=>` `<-` `<->` `<=>` | kept: the shaft runs into the original chevron |
| `==` `===` `!=` `!==` | kept: longer runs (`====`) stay plain, so the count of signs stays visible |
| `<=` `>=` | kept: compact, with white space around them (since 1.400) |
| `&&` `\|\|` `??` `::` `//` `/*` `*/` `\|>` `<\|` `:=` `?.` `**` `+=` `-=` `*=` `\|=` | kept: the original signs moved together |
| `++` `--` | **changed** |

### Italic

The written lowercase of 1.4.0 (exit strokes on `a d h i k m n u`, branching arches, bowls that return into their
stem, the descending `f`) was kept. The italic look-alikes had never been measured. Measured now, all pairs of the
roman test list pass the roman's threshold in all five italic weights, except `y g`, which scored 21 % because of
the hooked `y`. **`y` changed** (section 4); the italic `g` takes the ear of the roman `g`.

### The rest of the character set

Accented letters are composites and follow their base letters (`ĝ ğ ġ ģ`, `ý ÿ ŷ`); superiors and inferiors are
scaled from the figures (`⁶ ⁹ ₆ ₉`). Box drawing, block elements, arrows, geometric shapes and Powerline were
looked at on the overview and are covered by the seam and cell tests; nothing to change.

## 4. Changes: before, after, reason

Shape measure, minimum over 12–16 px; Regular, Bold in brackets.

| Glyph | 1.6.0 | 1.7.0 | Effect |
| --- | --- | --- | --- |
| **`6` `9`** | the arm curls over the top and down to 0.755 of the cap height | the left side rises and **bends into a straight diagonal**, cut horizontally at the cap height, as the side of `2` bends into its diagonal; bowl 0.60 of the cap height, its top running flat into the arm (the family's flat shoulder) | `6 8` 24 → **46 %** (19 → 36 %); `9 8` 41 → **79 %** (33 → 62 %); `6 9` 35 → **94 %**; `5 6` 44 → 57 %; `6 G` 32 → 63 % |
| **`{` `}`** | middle point reaches to 0.185 of the advance | to **0.11** | `{ (` 39 → 44 % (30 → 33 %); `{ [` 32 → 41 % |
| **`[` `]`** | arms 0.40 of the advance | **0.47** | `[ (` 52 → 59 % (38 → 42 %); `[ \|` 27 → 35 % (22 → 28 %) |
| **`` ` ``** | falls 0.295 of the cap height over 0.365 of the advance (44°) | **0.22 over 0.41 (33°)** | `` ` ' `` 63 → **95 %** (61 → 99 %). A flatter 0.18 scored 115 % but hinted into a single row at 10–11 px and read as a macron |
| **`g`** | the bowl's top ends at the stem | a **flat ear** runs 0.07 of the advance past the stem; the letter moves 12 units left to stay centred | `g q` 21 → 25 % (shape), 21 → 39 % (hinted, partly from the move). A second difference at the x-height, where the eye reads |
| **`Q`** | tail from 0.27 of the cap height to −0.215 | from **0.32** to **−0.255**, starting a little left of the centre | `O Q` 18 → 22 % (17 → 21 %) |
| **italic `y`** | the hooked form (u with a descending stem) | **the diagonal form of the roman**, slanted, as `v w x` already are | `g y` 21 → **137 %**; `u y` 35 → 113 %; `y v` 54 % (the roman's value). The hooked form is still `ss05` |
| **italic `g`** | | takes the ear | `g q` 19 → 21 % |
| **`++`** | one long bar crossed by two stems | **two whole plus signs** moved together, 93 units apart | counts as two signs at 10–14 px |
| **`--`** | two bars 45 units apart | **93 units** apart | `--help` no longer reads as `—help` at 10–14 px |

Glyphs whose outlines differ from 1.6.0, compared point by point in all ten TTFs:

- upright (19 per style): `6 9 g Q { } [ ]` `` ` `` and what is built from them, `ĝ ğ ġ ģ ⁶ ⁹ ₆ ₉`, and the
  ligatures `++` `--`;
- italic (23 per style): the same, and `y ý ŷ ÿ`.

The other 630 glyphs of every upright and 626 of every italic are identical to 1.6.0. Not touched: the grid, the
advance, the line box, the pens, every other bowl, the dotted zero, the feature code and the ligature logic.

## 5. Evaluated and left alone

| Variant | Result | Why not |
| --- | --- | --- |
| `6` with a pointed diagonal straight out of the bowl's corner | `6 8` 53 % | at display size it looked like an `o` with a slash; the bent join reads as one stroke and still doubles the separation |
| `6` with only a higher terminal (0.87 of the cap height) | `6 8` 29 % | the silhouette stays that of `8` |
| Squarer brace corners | `{ (` up to 48 %, but `{ [` down from 32 % to 21 % | trades one look-alike for another |
| Lighter brace pen in Bold (0.84) | `{ [` +10 points, `{ (` +1 | Bold braces would be visibly lighter than Bold parentheses |
| A five-armed asterisk | `* +` 56 → 56–58 % | the gap to the references comes from the shared operator axis, which keeps `*=` and `/* */` level; not worth changing the sign |
| Plain `q` (the `ss06` form) as the default to separate it from `g` | | the tailed `q` is part of the identity; the ear on `g` was chosen instead |
| A longer ear on the italic `g` (0.10) | +1 point | not visible enough to justify the reach towards the next cell |
| `$` with a smaller `S`, a longer flag on `1` | not built | `$ S` and `1 I` are level with the yardstick on the shape measure |

## 6. Validation

| Check | Result |
| --- | --- |
| Test-suite | 675 tests: **667 passed**, 0 failed, 8 skipped on Windows 11 (fontconfig, and a Chrome that does not return its page). 40 tests were added: the small-size look-alike test now runs on the five italics too and checks `6 8`, `9 8`, `[ (`, `] )`; the outline test checks `6 8`, `9 8`, `O Q`. `test_italic_letterforms` states the new italic `y` |
| fontbakery 1.1.0 | no FAIL; the three reviewed warnings of 1.6.0 (TTF) and the check that crashes inside fontbakery on CFF fonts (OTF) |
| ufolint | 10 of 10 sources |
| Monospacing | every advance 600 units, every glyph in every file; read back through DirectWrite (WPF `GlyphTypeface`): one advance, 0.6 em, in all 20 files |
| Windows font loaders | all 20 files (10 TTF, 10 OTF) load through GDI (`AddFontResourceEx`, private), GDI+ (`PrivateFontCollection`) and DirectWrite; family names `Varcoda Mono` / `Varcoda Mono Light` / `Medium` / `SemiBold`, faces, weights and italic flags as intended, 579 characters each |
| Chrome on Windows | `tests/visual-regression/testbench.html` in headless Chrome (DirectWrite): 1.6.0 and 1.7.0 side by side at 12 and 14 px, read by eye |
| Reproducible build | a second build is byte-identical (tested) |
| Interpolation | 552 of 649 glyphs compatible across the five weights, the same list as 1.6.0 (`scripts/check-interpolation.py`). A first drawing of the new `6` cost three small figures (`⁶ ⁹ ₆`) their compatibility in Bold; the flat shoulder restored it |

Not done: the fonts were not installed over the 1.6.0 copy on the test machine, and no editor or terminal was
driven. VS Code renders with the same Chromium and DirectWrite stack as the Chrome check.

## 7. What is still weak

- **`g q`:** 25 % in the shape measure (yardstick 33 %), 21 % in the italic. The ear adds a difference at the
  x-height but the two letters still share their bowl.
- **`O Q`:** 22 % (21 % in Bold), level with the yardstick but still the closest capital pair.
- **`{ (`:** 44 % (33 % in Bold) against 68 % (60 %): better, not equal. The rest of the gap is the round curl at
  the ends of the brace, which keeps it apart from `[`.
- **`* +`** (56 %) and **`: ;`** (42 %) were measured and kept (section 5).
- **`3 8`:** 46 % against 67 %.
- The change to `6` and `9` is the most visible of this release. Users who preferred the curled form have no
  feature to bring it back.
