# Audit and change report: Varcoda Mono 1.8.0

A review of 1.7.0 against a brief for a *humanist geometric monospace*: every character evaluated for recognition,
optical balance in its cell and consistency of construction, code read in fourteen languages at 10–20 px, the
italic, the ligatures and the character coverage (1 December 2026). Earlier audits: `AUDIT-1.7.0.md` and before.

The brief asked for an evolutionary refinement, not a redesign, and for every change to have a defensible
typographic reason. Its order of priorities was followed literally: readability, recognition, rhythm, optical
balance, monospaced precision, long-session comfort, personality, decoration. The result is a short list of
changes and a long list of things measured and kept.

## 1. Method

- **State of the tree:** Git at tag `1.7.0`. A fresh build reproduced all 30 committed fonts byte for byte before
  anything was changed.
- **Yardsticks:** JetBrains Mono, Fira Code and Iosevka (their `@fontsource` 5.3.0 web subsets, rendered and
  measured only, as in `docs/COMPARISON.md`). No outline, metric or file of theirs is in this repository.
- **Look-alikes, two measures** (defined in `AUDIT-1.7.0.md` §1). *Shape*: unhinted, eight sub-pixel phases,
  best alignment within one pixel, minimum over 12–16 px; it cannot be raised by moving a glyph in its cell.
  *Hinted*: the measure of `tests/rendering-tests`. Decisions were taken on the shape measure.
- **New for this audit:**
  - *Every pair.* All 4,371 pairs of printable ASCII were screened (unhinted 13 px, four phases), instead of the
    fixed list of the tests, so that a close pair nobody thought of would surface. The closest 45 were then
    measured properly in Varcoda Mono and the yardsticks.
  - *Optical centring.* For every glyph, the white between the cell edge and the glyph's profile on each side,
    with the depth capped at 120 units as spacing tools do, over the glyph's own zone (the x-height band for
    `a c e m n o r s u v w x z`). Half the difference is how far a glyph *looks* off centre. The same was
    measured in JetBrains Mono, so that what every monospaced `L` or `c` does is not mistaken for a fault.
  - *Modular construction.* The edges of the vertical stems of `n h m u b d p q a g r k i l j t` read off the
    outlines at two heights, in Regular and Bold; and the drawings of letters that share a part (`i ı`, `j ȷ`,
    the accented letters built on them) compared point by point.
  - *Code.* PHP/Drupal, TypeScript, Python, Rust, Go, HTML, CSS, SQL, JSON, YAML, Bash, PowerShell, C and C++, a
    Python traceback and a Node stack trace, on a terminal grid (FreeType, hinted), at 10, 11, 12, 13, 14, 16, 18
    and 20 px, dark and light, ligatures off and on; the test bench in headless Chrome on Windows 11.

## 2. The brief's principles, read as rules for this family

The three writing traditions were taken as principles to test the font against, not as shapes to borrow.

| Principle | What it means for a Latin monospace | Where Varcoda Mono already applies it | Where this audit found a gap |
| --- | --- | --- | --- |
| *Kaisho*: deliberate strokes, clear stroke direction | every stroke starts and ends on purpose; terminals are cut, not trailed off | orthogonal terminals throughout (`DESIGN.md` §1, rule 3); the blade cut on extenders; the italic's exit strokes all leave to the right | none |
| *Kaishu*: balanced proportions, controlled counters, optical centring | each glyph sits balanced in its 600-unit cell; counters even across the alphabet | superelliptic bowls with one corner model; `r f j l t` re-centred in 1.6.0 | none that is not shared by the yardstick (§3.2) |
| *Hangul*: modular construction, repeated components, strong alignment | one drawing per shared part; related letters align on the same lines | stems of `n h u` and `b p` / `d q` coincide to the unit (§3.3); bowls, arches and tails are shared functions | `ı` and `ȷ` were drawn separately and did not match `i` and `j`; the foot of `i` matched the foot of `1`, not the head of `i` (§3.4) |

## 3. Findings

### 3.1 Look-alikes against the yardsticks

Shape measure, Regular (Bold in brackets where weaker). The rows are the pairs where Varcoda Mono 1.7.0 was below
the yardsticks, and the pairs the brief named.

| Pair | 1.7.0 | JetBrains Mono | Fira Code | Iosevka | Reading |
| --- | ---: | ---: | ---: | ---: | --- |
| **`i 1`** | **29 % (29 %)** | 37 % | 41 % | 61 % | the weakest pair relative to the yardsticks, and a frequent one: `a[i]` against `a[1]`, `x[i-1]` |
| `{ (` | 44 % (33 %) | 68 % | 77 % | 72 % | known since 1.7.0 (§5) |
| `* +` | 56 % (47 %) | 89 % | 86 % | 193 % | known since 1.7.0 (§5) |
| `g q` | 25 % | 33 % | 70 % | 23 % | known; between the yardsticks |
| `3 J` | 37 % | 61 % | 50 % | 53 % | new; rare in code (no `J` in hex), not acted on |
| `1 I` | 27 % (24 %) | 30 % | 29 % | 62 % | level with two of three |
| `i l` | 59 % (55 %) | 67 % | 57 % | 26 % | sound |
| `0 O` | 38 % | 20 % | 49 % | 16 % | sound (the dotted zero) |
| `G O`, `D O`, `O Q` | 18 %, 21 %, 22 % | 18 %, 19 %, 23 % | 36 %, 31 %, 16 % | 22 %, 19 %, 14 % | level |
| `$ S`, `5 S`, `8 B` | 31 %, 43 %, 36 % | 33 %, 45 %, 33 % | 51 %, 39 %, 28 % | 68 %, 52 %, 37 % | level |
| `r n`, `f t`, `: ;` | 50 %, 45 %, 42 % | 37 %, 70 %, 52 % | 69 %, 63 %, 47 % | 57 %, 59 %, 39 % | level |

The screen of every ASCII pair found no other close pair: the closest 45 are the shared-skeleton pairs every
font has (`h n`, `b h`, `c o`, `b p`, `d q`, `e o`) and the rows above.

Italic, shape measure, against the italics of JetBrains Mono and Iosevka (Fira Code has none): the letter pairs
are level with them, except `a g` (34 % against 37–44 %); the written `i` (exit stroke, no foot) is 64 % from
`1`. The closest italic pair, `a d` (15 %), is as close in JetBrains Mono Italic (13 %): a single-storey `a`
differs from `d` by the ascender only. `{ (` (43 %) and `* +` (56 %) are the sloped upright signs and share the
upright's gap.

### 3.2 Optical centring

Apparent offset from the cell centre, in units (positive: the glyph looks too far left). Listed: every glyph of
Varcoda Mono 1.7.0 with an offset of 15 units or more, and JetBrains Mono's value for the same glyph.

| | `c` | `E` | `F` | `L` | `C` | `k` | `b` `p` | `d` `q` | `J` | `3` | `[` `]` | `{` `}` | `,` `;` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Varcoda 1.7.0 | +31 | +40 | +42 | +43 | +32 | +41 | +21 +20 | −21 −22 | −36 | −29 | ±45 | ±37 | +22 +19 |
| JetBrains Mono | +19 | +32 | +38 | +28 | +23 | +20 | +19 +18 | −19 −20 | < 15 | < 15 | ±23 | < 15 | +42 +24 |

The open letters (`c E F C b d p q`) look off centre in both fonts by similar amounts: an open side carries
less white than its measured area suggests, and pushing such letters further would separate them from their
neighbours in the opposite direction. `k` and `L` stand further left than in the yardstick (+41 and +43 against
+20 and +28); in text at 12–16 px they read evenly next to `h l n` and `E F`, and moving them would take them off
the stem line they share with those letters. `J` and `3` read correctly in context. Brackets and braces stand further
out than in the yardstick, which gives `(x)`, `[x]` and `{x}` the same generous interior; that is a choice
of 1.2.0 (longer arms since 1.7.0) and the parenthesis does the same. **No glyph was moved.**

### 3.3 Modular construction: stems

Edges of the vertical stems at 0.5 and 0.8 of the x-height, Regular: `n h u` 82–172 and 428–518, identical;
`b p` 82–172 and the bowl at 437–527 (round strokes reach 9 units further); `d q` the mirror image (73–163,
428–518); the three stems of `m` centred (57–136, 261–339, 464–543). `g` stands 12 units left of `q`, a 1.7.0
decision that keeps the eared `g` centred. Bold follows the same pattern. Nothing to change.

### 3.4 Parts that should be one drawing and were two

- **`ı` was not `i` without its dot.** Its head serif started at 0.075 of the advance, that of `i` at 0.055, so
  `í ì î ï ĩ ī ĭ į`, all built on `ı`, had a shorter serif than `i`.
- **`ȷ` was not `j` without its dot.** It had its own, narrower drawing (stem 15 units further left, a hook 15
  units shorter, a shorter serif), so `ĵ` was not a `j` with a circumflex; the circumflex sat 45 units left of
  the stem.
- **The feet of `i` and `1` were the same.** `i` stood on a foot from 0.02 to 0.98 of its frame (412 units),
  `1` on one of 410: below the x-height the two letters were the same shape, and the head of `i` (a short serif,
  a dot at the height of the top of `1`) differs from the flag of `1` only by a few pixels at 11–13 px. That is
  where the 29 % of §3.1 comes from. The serif of `i` (147 units) was also longer than the serif of `l` (131).

### 3.5 Ligatures at small sizes

Read by eye at 10–14 px and measured on the outlines:

- **`===` and `!==` cannot be counted below 12 px.** The three bars of the ligature span 360 units in Regular
  (bars and gaps about 72 units each). Three bars and two gaps need five pixel rows: 455 units at 11 px, 500 at
  10 px, taller than four fifths of the x-height and nearly twice the height of `=`. At 11 px the hinter has
  four rows and the bars merge into a grey band; at 10 px into two bars. The length (three cells against two)
  still separates `===` from `==`, but the brief asks for operators that stay recognisable. Drawing the triple
  bar taller would distort the sign at every size where it already works (12 px and up), so the drawing stays
  and a switch was added (§4).
- `->` `=>` `<=` `>=` `<->` `<=>` `&&` `||` `??` `?.` `::` `:=` `//` `/*` `*/` `**` `++` `--` `|>` `<|` and the
  compound assignments stay recognisable at 10 px.
- `...` and `<>` were evaluated as candidate ligatures and declined: three periods on the grid already are an
  ellipsis in monospaced text, and `<>` means *not equal* in SQL, Pascal and BASIC but an empty type argument in
  Java, C# and TypeScript; a joined diamond would hide which one is meant.

## 4. Strategy

| Kind | Change | Reason |
| --- | --- | --- |
| Essential (consistency) | `ı` is `i` without the dot; `ȷ` is `j` without the dot; the accent of `ĵ` stands over the stem | one drawing per part; accented letters must equal their base letter |
| Essential (recognition) | a narrower foot on `i`, starting under the head serif | separates `i` from `1` below the x-height without touching `1`, `l` or `I`, and aligns the serif and the foot on one vertical (§3.4) |
| Feature control | `ss08` *Plain equality*: `== === != !==` stay plain while every other ligature stays on | the count of `===` must be readable at every size for those who need it (§3.5) |
| Optional, not done | moving open letters, brackets or braces in their cells | the measured offsets match the yardstick's or are a deliberate choice (§3.2) |

## 5. Changes: before, after, reason

Shape measure, minimum over 12–16 px; Regular, Bold in brackets; hinted as in the test-suite.

| Glyph | 1.7.0 | 1.8.0 | Effect |
| --- | --- | --- | --- |
| **`i`** (and `ı í ì î ï ĩ ī ĭ į`, and the flat-foot `l.ss04`, "the construction of `i` at ascender height") | head serif from 0.055 of the advance, foot from 0.02 to 0.98 (412 units in Regular) | head serif **and foot both start at 0.09**: foot 328 units, serif 126 (the serif of `l` is 131) | shape: `i 1` 29 → **38 %** (29 → **37 %**), Light 30 → 41 %; `i l` 59 → 57 % (55 → 53 %); `i \|` 72 → 63 %; `i t` 60 → 66 %. Hinted: `i 1` 46 → 54 % (Bold 36 → 43 %), `i l` 77 → 81 %. `i 1` now sits with JetBrains Mono (37 %) |
| **`ȷ`**, **`ĵ`** | a narrower `j` of their own; circumflex 45 units left of the stem | `j` without its dot; the circumflex centred on the stem (moved 60 units right) | `ĵ` is a `j` with an accent |
| **`ss08`** (new) | – | *Plain equality*: with `calt` on, `== === != !==` are the plain characters; arrows, comparisons and all other ligatures stay | the count stays visible at 10–11 px. Without `calt` it changes nothing |

How `ss08` works: its lookup comes after the 29 ligature lookups of `calt` and turns their result back into the
typed characters (`LIG LIG equal_equal_equal.liga` → `equal equal equal`). OpenType shapers apply lookups in the
order of the font's lookup list, whatever feature they belong to, so it needs no cooperation from the
application beyond switching the feature on. Checked with HarfBuzz (the shaper of VS Code, Chrome, kitty,
WezTerm, Ghostty) and in Chrome on Windows 11; Windows Terminal shapes with DirectWrite, which follows the same
rule but was not driven.

Glyphs whose outlines differ from 1.7.0, compared point by point in all ten TTFs: 13 per upright (`i ı í ì î ï ĩ
ī ĭ į ȷ ĵ l.ss04`) and 3 per italic (`ȷ ĵ l.ss04`; the written italic `i` was not changed). The other 636 glyphs
of every upright and 646 of every italic are identical to 1.7.0.

Not touched: the grid, the advance, the line box, the pens, `1 l I j`, every other glyph, the existing features
and the ligature drawings.

## 6. Glyph-by-glyph evaluation

Every glyph of ASCII, the brief's critical letters and signs first. Percentages are the shape measure, Regular.

### The brief's critical letters

| Glyphs | Looked at | Verdict |
| --- | --- | --- |
| `a g e s` | `a o` 37 %, `a e` 33 %, `c e` 40 % (all level with the yardsticks); the apertures of `e` and `s` stay open in Bold at 10 px; `g` keeps its ear (`g q` 25 %, §7) | kept |
| `i l I 1` | four structures: `i` dot, head serif and foot; `l` head serif and tail; `I` two slabs; `1` flag and foot. `i 1` was the weak pair (§3.4) | **`i` changed**; `l I 1` kept. A footless `1` was built (§7) |
| `0 O o` | dotted zero; `0 O` 38 % (yardsticks 16–49 %), `0 o` sound | kept |
| `m n r t` | the short middle leg of `m`; `r n` 50 %, `r t` 75 %; `r` is the lightest lowercase letter (12.9 % of the cell) by its nature | kept |
| `f j y` | `f t` 45 %; `j` dot clear of the stem at 11–16 px; the diagonal `y` (`y v` 54 %) | kept; `ȷ` made consistent with `j` |
| `b d p q` | mirrored stems to the unit; `b p` 25 %, `d q` 26 % (yardsticks 23–30 %); the tailed `q` | kept |

### Programming punctuation and symbols

| Glyphs | Looked at | Verdict |
| --- | --- | --- |
| `{ } [ ] ( )` | one span and axis; `[ (` 59 %, `{ (` 44 % (§7) | kept |
| `< > / \ \|` | `<` and `>` open by 54°; `\|` taller and descending | kept |
| `! ?` | large dots; the hook of `?` recognisable at 10 px | kept |
| `@ # $ % &` | reduced pens keep their counters open in Bold; `$ S` 31 % | kept |
| `*` | heavier than the other operators (14.6 % of the cell against 10.8 % for `+`) | kept (§7) |
| `+ - = _ ~ ^` | one axis, one bar width; `- ~` distinct at 10 px | kept |
| `: ; , .` | large dots, long tails; `: ;` 42 % | kept |
| `' " `` ` `` | straight ticks; the backtick of 1.7.0 (`` ` ' `` 95 %) | kept |

### Capitals and figures

No finding beyond the yardsticks' own pairs (`G O` 18 %, `D O` 21 %, `O Q` 22 %, all level) and `3 J` (§3.1).
The figures `6 9` of 1.7.0 hold (`6 8` 46 %).

### Italic

The written lowercase of 1.4.0 with the diagonal `y` of 1.7.0. The italic letter pairs are level with the
yardsticks' italics except `a g`, a consequence of the single-storey `a` (§3.1). The capitals, figures and signs are the sloped upright forms; that is the
convention of text italics too, and a written capital would gain nothing in code. Only `ȷ ĵ l.ss04` changed.

### Ligatures

| Ligatures | Verdict |
| --- | --- |
| `== === != !==` | kept, and switchable on their own with `ss08` (§3.5) |
| `-> => <- <-> <=> <= >= && \|\| ?? ++ -- :: // /* */ \|> <\| := ** ?. += -= *= \|=` | kept |
| `...` `<>` | not added (§3.5) |

Cursor positions, column counts and advances do not change with any ligature or with `ss08` (400 random operator
strings per font in the test-suite, plus the new `test_plain_equality_set`).

## 7. Evaluated and left alone

| Variant | Result (shape, Regular / Bold) | Why not |
| --- | --- | --- |
| `i` built like `l` (head serif, round tail to the right) | `i 1` 64 / 60 %, but `i l` 30 / 26 % | trades one look-alike for a worse one |
| `i` with a straight half-foot to the right (as the italic's exit stroke) | `i 1` 52 / 48 %, `i l` 43 / 37 % | at 11–13 px `i` started to read as a short `l` (`ill`, `limit`) |
| `i` with a short round exit | `i 1` 57 / 54 %, `i l` 41 / 35 % | as above |
| `i` with an asymmetric slab | `i 1` 35 %, `i l` 55 % | too small a gain for an odd silhouette |
| `1` without a foot | `i 1` 62 %, `1 I` 60 %, but `1 \|` 75 → 46 % | `101` and `11` became thin and uneven in a fixed cell, and the foot is part of the family's `1`; the narrower foot on `i` was chosen instead |
| `1` with a longer flag, or a shorter foot | `i 1` 30–34 %, `1 I` 30–34 % | too small a gain |
| Narrower braces (arms to 0.60–0.66 of the advance) | `{ (` 44 → 50 % (33 → 45 %), but `{ \|` 51 → 34–40 % (44 → 27–33 %) | trades `{ (` for `{ \|` |
| Braces with tighter corners | `{ (` 50 %, but `{ [` 41 → 33 % | the trade 1.7.0 already found |
| The best balanced brace (arms 0.66, point 0.08) | weakest of `{ ( [ \|` 41 → 44 % (33 → 36 %) | three points do not justify redrawing a glyph changed in 1.7.0 |
| A lighter asterisk (arms 0.86–0.80 of the bar in Bold) | weight level with `+`, but `* +` 56 → 48–52 % (47 → 39–43 %) | the extra weight is part of what tells `*` from `+`; at 13 px the difference in weight was barely visible |
| A taller triple bar for `===` | – | five pixel rows at 11 px means a sign nearly as tall as the x-height at every size (§3.5); `ss08` instead |
| Ligatures for `...` and `<>` | – | §3.5 |
| Moving open letters, brackets or braces | – | §3.2 |

## 8. International character support

### What the fonts cover

| Block | Coverage |
| --- | --- |
| Basic Latin, Latin-1 Supplement, Latin Extended-A | complete (95 + 96 + 128) |
| Latin Extended-B | `Ș ș Ț ț ȷ` only |
| Combining Diacritical Marks | none encoded; the 14 accents exist as components of the precomposed letters |
| Greek | `Δ Λ Π λ π` as symbols |
| Cyrillic, Vietnamese, complex scripts | none |

Nothing was added in 1.8.0. The brief warns against incomplete coverage that only claims support, and each of
the next steps is a design project of its own, larger than this refinement. The plan, in the brief's order, with
what each step needs:

1. **Latin Extended-B for living languages:** `Ə ə` (Azerbaijani), `Ơ ơ Ư ư` (needed by Vietnamese), `ƒ`, the
   pinyin vowels with caron `Ǎ ǎ Ǐ ǐ Ǒ ǒ Ǔ ǔ Ǖ–ǜ`. About ten new drawings; the rest are composites.
2. **Combining diacritical marks.** Decomposed text is common: macOS writes file names decomposed, so `ls` in a
   terminal shows `e` followed by U+0301. Today the mark falls back to another font. Encoding the 14 existing
   accents is easy; placing them is not: marks need zero advance width (the "every glyph is 600 units" contract
   gets its first exception), a GPOS `mark`/`mkmk` feature with anchors on every base letter (the font has no
   GPOS table at all), and `ccmp` to swap `i j` for `ı ȷ` before a mark above. Terminals that draw cell by cell
   ignore GPOS, so the marks must also sit correctly when simply drawn at their base. Planned for 2.0.0, where
   the roadmap already has it.
3. **Greek** (monotonic, about 74 characters): about 30 new drawings (`Γ Θ Ξ Σ Φ Ψ Ω` and nearly all of the
   lowercase); `Α Β Ε Ζ Η Ι Κ Μ Ν Ο Ρ Τ Υ Χ ο` share the Latin forms, as Unicode intends. Design questions
   specific to code: `ν` against `v`, `ρ` against `p`, `ι` against `i`, `κ` against `k`, `υ` against `u`.
4. **Cyrillic** (U+0400–045F, 96 characters for Russian, Ukrainian, Belarusian, Bulgarian, Serbian and
   Macedonian): about 60 new drawings. The hard ones in a 600-unit cell are `Ж Ш Щ Ы Ю Љ Њ ж ш щ ы ю љ њ`, which
   need the narrow-`m` work the roadmap already plans. Bulgarian and Serbian forms need `locl`, which the font
   avoids because it is always on; they would have to be stylistic sets.
5. **Vietnamese:** the 90 letters of Latin Extended Additional, as composites, plus `Ơ ơ Ư ư`, the hook above,
   the dot below and the stacked accents (circumflex or breve with acute, grave, hook or tilde). A capital with a
   stacked accent reaches past 1,000 units, above the line box (980) and at the Windows clipping line (1,010):
   capitals need flatter stacked accents, drawn for the purpose.
6. **Complex scripts.** Arabic (joining forms), Devanagari and Malayalam (conjuncts and reordered vowel signs) and
   Chinese, Japanese and Korean (full-width cells, thousands of glyphs) need their own shaping and, for CJK, cells
   of double width. They belong to companion typefaces designed for them, not to a Latin monospace. Editors and
   terminals already fall back to installed fonts for them; the documentation should say which pair well.

## 9. Validation

| Check | Result |
| --- | --- |
| Test-suite | 705 tests: **697 passed**, 0 failed, 8 skipped on Windows 11 (fontconfig, and a Chrome that does not return its page). 30 tests were added: `i 1` and `i l` in the outline look-alike test (five upright TTFs) and in the hinted one (12–16 px, all ten styles), `test_plain_equality_set` and `test_dotless_letters_are_their_letters_without_the_dot` (upright TTF and OTF) |
| fontbakery 1.1.0 | the same result as 1.7.0: no FAIL; the three reviewed warnings (TTF) and the check that crashes inside fontbakery on CFF fonts (OTF) |
| ufolint | 10 of 10 sources |
| Interpolation | 552 of 649 glyphs compatible across the five weights, the same list as 1.7.0 |
| Windows font loaders | all 20 files load through GDI, GDI+ and DirectWrite (WPF `GlyphTypeface`): names, faces, weights and italic flags as intended, 579 characters, one advance of 0.6 em, version 1.8 |
| Chrome on Windows | the test bench in headless Chrome (DirectWrite): 1.7.0 and 1.8.0 side by side, ligatures on, then ligatures and `ss08` on: `== === != !==` plain, the other ligatures joined |
| Reproducible build | a second build is byte-identical (tested) |

Not done: the fonts were not installed over the 1.7.0 copy on the test machine, and no editor or terminal was
driven; Windows Terminal, which shapes with DirectWrite rather than HarfBuzz, was not tried with `ss08`.

## 10. What is still weak

- **`{ (`** 44 % (33 % in Bold) and **`* +`** 56 % (47 %) remain below the yardsticks; every variant built for
  this audit traded them for another pair (§7).
- **`g q`** 25 %, between the yardsticks (23–70 %).
- **`3 J`** 37 % against 50–61 %; low risk in code, not acted on.
- **`===` and `!==` below 12 px** with ligatures on: readable by length, not by count, unless `ss08` is on.
- Coverage is Latin only (§8).
