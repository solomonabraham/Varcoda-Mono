# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Release tags are the bare semantic version
(`1.2.0`); the version inside the font files is the OpenType form of the same number (`1.200`).

## [2.0.0] - 2026-12-02

Symbols, contextual alternates and stylistic sets. Letters, figures and metrics are unchanged; 689 glyphs (nine
new), every one interpolation-compatible across the five weights, upright and italic. Numbered 2.0.0 rather than
1.10.0 because the font files carry the version as a number (`Version 2.000`, `head.fontRevision`): 1.10.0 would
read as 1.1, lower than 1.9, and fontconfig and macOS Font Book would keep 1.9.0 where both are installed.

### Added

- **Ligatures `..` `...` `<>` `=~`** (33 in all). The dots of `..` and `...` stand 0.76 of the advance apart;
  `..=` and `..<` stay plain, as do `....` and `=~~`. `<>` keeps both chevrons, 46 units apart.
- **The colon on the operator axis in code (`calt`):** `colon.math` replaces `:` between figures (`12:30`) and next
  to `?`, `=` and another colon, 50 units higher, centred on the axis of `+ - = < >`. The `::` ligature draws its
  colons there too. Prose colons stay where they were.
- **`ss01` Raised asterisk:** `*` centred on the x-height. Its lookup comes before `calt`, so `**` `/*` `*/` `*=`
  are not joined while it is on. (`ss01` was the dotted zero until 1.3.0 and empty since.)
- **Powerline:** U+E0A3 (column number, C over N, drawn like the line number U+E0A1), U+E0B4 and U+E0B6 (rounded
  separators, filling the cell like U+E0B0 and U+E0B2). They stay upright in the italics.
- Tests: `test_raised_asterisk_set`, `test_colon_on_the_axis_in_code`, the four ligatures in the shaping tests,
  and `* +` in both look-alike tests: 839 tests in total.

### Changed

- **`{ }`** end their middle point in a 10-unit tip at 58 / 542 units (a 74-unit cut at 66 / 534 before): the
  level beak tapers over its last 72 units, and the turn from the stem into it is fuller. **`( )`** are a full
  quarter ellipse whose ends run out level at the bracket height, from x = 165 (177) in every weight. `{ (` now
  differ by 59–72 % of their ink in the sub-pixel-invariant shape measure, Bold to Light (33–44 % before);
  `{ [` and `{ |` stay within a point of 1.9.0, `[ (` rose from 42–68 % to 68–79 %.
- **`*`** arms narrow to 0.65 of their width at the hub and widen to 1.3 at the tips, and are 0.385 of the advance
  long (0.365). The centre stays open at 10–13 px, and `* +` differ by 52–75 % in the shape measure, Bold to Light
  (47–68 %).
- **`-`** spans 84–516 in Regular (92–508), 4 units inside `+` and `=`; the bars of `->` `<-` `--` and the soft
  hyphen follow.
- **`=`** has 124 units between its bars in Regular (110), 104 in Bold (90); `== === != !== => <=> ≠ ≡` follow.
  In Bold `===` now shows three bars at 10–11 px.
- **`~`** falls less steeply through its middle: 98 units thick measured vertically in Regular (120).
- **`^`** is the `<` turned upright: the same half-angle (26–28°) and a sharp tip at 728 instead of a cut mitre.
- The test bench compares against 1.9.0 (`tests/baseline/v1.900/`, which replaces `v1.800/`); the README images,
  specimens and test pages show 2.0.0, and `assets/ligatures.png` the `ss01` set.
- `make-nerd-fonts.py` checks Powerline Extra at U+E0C0: U+E0B4 is now Varcoda Mono's own and is kept.
- `site/index.html`: a "New in 2.0.0" section with a switch between 1.9.0 and 2.0.0; the download button names
  the release it links to; a light and dark theme, a sticky navigation and a document head with a preview image.

### Fixed

- **The accent tilde in Medium** (`ã ñ õ ĩ ũ ˜`) had a 14-unit slit with a spur beside it under each hump: in that
  weight the counter is narrower than the pen can draw. Slits narrower than 20 units are now filled, so Medium is
  closed like SemiBold and Bold; Light and Regular keep their open counters.

- **The variable fonts are reproducible on every platform.** `fontsrc/compat.py` chose a contour's start point
  among anchors whose alignment costs are equal but for the last bits of `atan2`, and those bits differ between
  Windows and Linux: the committed 1.9.0 variable fonts (built on Windows) did not match the CI build, so *Build*
  and *Validate* failed on `main`. Costs are now rounded and equal costs go to the closest anchor; Windows and
  Linux build the same bytes. 274 glyphs of the two variable fonts start their contours at another point, with the
  same outlines at every weight; in the spacing `cedilla` one inserted point sits elsewhere on its curve (area
  within 0.1 %). The static fonts are unchanged.

## [1.9.0] - 2026-12-01

Variable fonts, and the first step of international coverage. Nothing of 1.8.0 changed: the outlines of its 649
glyphs and their hinted bitmaps at 11–16 px are identical in every font. `docs/history/AUDIT-1.9.0.md` has why 97
glyphs did not interpolate, how they were made to, the new letters with the variants that were rejected, and what
is still weak.

### Added

- **Variable fonts:** `fonts/variable/VarcodaMono[wght].ttf` and `VarcodaMono-Italic[wght].ttf`, any weight from
  300 to 700, the five weights as named instances, STAT; WOFF2 and `varcoda-mono-variable.css` in
  `fonts/webfonts/`; both in the release archives. Not hinted (ttfautohint cannot hint variable fonts): on Windows
  at 10–14 px the static TTF files remain the sharper choice. Each named instance draws its static font to within
  about a unit; halfway between two weights the outlines stay within 2.8 units (mean) of what the program draws
  at that stem.
- `scripts/fontsrc/compat.py`: gives the five drawings of a glyph one point structure (pairs contours, rotates
  start points, inserts the points one weight lacks by splitting a line or curve) without changing any outline.
  All 680 glyphs, upright and italic; fontTools' interpolation check finds nothing in the variable fonts.
- **Latin Extended-B for living languages** (23 characters, 579 → 602): `Ə ə` (Azerbaijani; `ə` is `e` turned),
  `Ơ ơ Ư ư` (Vietnamese; a horn grown from the letter), `ƒ` (the italic's descending `f`, slanted, also upright),
  the pinyin vowels `Ǎ ǎ Ǐ ǐ Ǒ ǒ Ǔ ǔ` and `Ǖ ǖ Ǘ ǘ Ǚ ǚ Ǜ ǜ` (over capitals the dieresis and tone mark are smaller
  and flatter, so that they end at 970, inside the line box). 31 glyphs (649 → 680).
- Tests: `test_variable.py` (28), `test_latin_ext_b.py` (51), `test_horn_is_visible_at_small_sizes` (10), the
  look-alike pairs `ə e`, `ə a`, `Ə O`, `ƒ f` (20): 814 tests in total.
- `site/index.html`: the project page, a single file with the variable fonts embedded: the outlines of the five
  weight masters in the header, an editable code playground, the ligatures on their cells, the measured look-alike
  pairs and the install steps. The *Pages* workflow publishes it to GitHub Pages when it changes on `main`.
- `tests/baseline/v1.800/`: the 1.8.0 Regular, Bold and Italic; the test bench compares against 1.8.0, shows the
  new characters and the variable fonts from weight 300 to 700, and has a weight slider in `testbench.html`.

### Changed

- `scripts/check-interpolation.py` checks the italics too (it checked the uprights only), reports the result after
  the compatibility pass, and with `--fidelity` compares in-between weights with the drawing. CI fails on it instead
  of only printing it.
- `validate.py` runs fontbakery on the variable fonts too.
- The italic's slant thins and thickens the diagonal corners of bowls by 3.4–4.6 %, not "under 3 %" as the
  documentation said; 0.1 px at 16 px. The planned optical correction is closed (`AUDIT-1.9.0.md` §2.3).
- Repository hygiene: `.gitignore` covers editor folders and tool scratch output; `testbench.html` is marked as
  generated; the quality report's CI and Nerd Font rows are current; `RELEASING.md` says how to rotate the
  comparison baseline and how to append the Nerd Font checksum.
- The *Release* workflow attaches its archives to a release that already exists for the tag, instead of putting
  them into a second draft (which left 1.5.0 and 1.7.0 published without files).

### Removed

- The baseline fonts nothing reads any more: `tests/baseline/v1.400/` to `v1.700/` and the Light, Medium and Bold
  of `v1.000/` (15 files, 1.2 MB). They remain in the release tags.

### Not changed

- The grid, the advance, the line box, the pens, the 649 glyphs of 1.8.0, the features and the ligatures.

## [1.8.0] - 2026-12-01

A review for optical balance and modular construction: every character measured for recognition against
JetBrains Mono, Fira Code and Iosevka, for its centring in the cell and for whether letters that share a part
share one drawing; code read in fourteen languages at 10–20 px. Three changes came out of it; everything else was
measured and kept. `docs/history/AUDIT-1.8.0.md` has the audit, the variants that were rejected and the plan for
international coverage.

### Changed

- **`i`** stands on a narrower foot that starts where its head serif starts (328 units in Regular instead of 412).
  The feet of `i` and `1` were the same, so below the x-height the two were one shape: `a[i]` and `a[1]` were the
  closest pair relative to other coding fonts, 29 % of their ink apart. Now 38 % (37 % in Bold), as in
  JetBrains Mono; `i` and `l` stay where they were (57 %). `1`, `l` and `I` are unchanged.
- **`ı`** is now `i` without its dot, so `í ì î ï ĩ ī ĭ į` have the same serif as `i`; the flat-foot `l` of `ss04`
  follows the new `i`.
- **`ȷ`** is now `j` without its dot (it was a narrower `j` of its own), and the circumflex of **`ĵ`** is centred
  on the stem instead of 45 units to its left.
- Only these glyphs differ from 1.7.0: 13 per upright (`i ı í ì î ï ĩ ī ĭ į ȷ ĵ l.ss04`), 3 per italic
  (`ȷ ĵ l.ss04`).

### Added

- **`ss08`, Plain equality:** with ligatures on, `== === != !==` stay the typed characters while every other
  ligature stays joined. Below 12 px the three bars of the `===` ligature merge (three bars and two gaps need
  five pixel rows, the sign has four at 11 px), so `===` could only be told from `==` by its length.
- Tests: `i 1` and `i l` in both look-alike tests, `test_plain_equality_set`,
  `test_dotless_letters_are_their_letters_without_the_dot` (705 tests in total).
- `tests/baseline/v1.700/`: the 1.7.0 Regular, Bold and Italic; the test bench compares against 1.7.0 and shows
  the operators with `ss08`.
- `docs/ROADMAP.md`: a plan for international coverage (Latin Extended-B, combining marks, Greek, Cyrillic,
  Vietnamese), with what each step needs.

### Not changed

- The grid, the advance, the line box, the pens, every other glyph, the existing features and the ligature
  drawings. Interpolation compatibility is unchanged (552 of 649 glyphs).

## [1.7.0] - 2026-11-29

A glyph-by-glyph review of the whole character set at 10–16 px. Nine signs that were too close to a neighbour
were redrawn; everything else was looked at and kept. `docs/history/AUDIT-1.7.0.md` has the audit of every
character, the measurements, the variants that were rejected and what is still weak.

### Changed

- **`6` and `9`:** the left side now bends into a straight diagonal, as the side of `2` does, instead of curling
  over the top. The curled `6` closed up at small sizes and was the closest pair of figures: `6` and `8` 24 % of
  their ink apart (19 % in Bold), now 46 % (36 %); `9` and `8` 41 % → 79 %; `6` and `9` 35 % → 94 %.
- **`{ }`:** the middle point reaches further out, so that a brace no longer reads as a parenthesis with a bump
  (`{ (` 39 % → 44 %).
- **`[ ]`:** longer arms, so that brackets keep their corners in Bold (`[ (` 38 % → 42 % and `[ |` 22 % → 28 %
  in Bold).
- **Backtick:** shallower (33° instead of 44°). The steep stroke turned into a vertical smudge next to `'` at
  12–14 px: 63 % → 95 % apart. It stays a diagonal at 10 px.
- **`g`:** a flat ear at the top right gives it a second difference from `q`, at the x-height.
- **`Q`:** the tail starts higher in the counter and reaches deeper (`O Q` 18 % → 22 %).
- **Italic `y`:** the diagonal form of the roman, as `v w x` are, instead of the hooked form, which sat as close
  to the italic `g` (21 %) as `y.ss05` sits to `g` in the roman. Now 137 %. `ss05` still gives the hooked form.
- **Ligatures `++` and `--`:** two whole signs, 93 units apart. `--` closed into one long dash at 10–14 px
  (`--help` read as `—help`), and `++` shared one bar.
- Only these glyphs and what is built from them differ from 1.6.0: `6 9 g Q { } [ ]` and the backtick, `ĝ ğ ġ ģ
  ⁶ ⁹ ₆ ₉`, the two ligatures, and in the italics `y ý ŷ ÿ`.

### Added

- Tests: the small-size look-alike test now covers the five italics and checks `6 8`, `9 8`, `[ (` and `] )`; the
  outline test checks `6 8`, `9 8` and `O Q` (675 tests in total).
- `tests/baseline/v1.600/`: the 1.6.0 Regular, Bold and Italic, for the comparison with the previous release.

### Not changed

- The grid, the advance, the line box, the pens, every other glyph, the dotted zero, the features and the
  ligature logic.

## [1.6.0] - 2026-11-27

A weight and legibility refinement for long sessions at 12–16 px, on dark and light themes. Every point of the
brief was measured first; `docs/history/AUDIT-1.6.0.md` has the numbers, the variants that were built and
rejected (a taller x-height among them), and what is still weak.

### Changed

- **Regular is 7 % heavier:** stem 84 → 90 units, horizontal strokes 70 → 75. It rendered thin on dark themes at
  13–15 px; hinted text at 12–16 px carries 6.6–8.1 % more ink. The counter of `n` loses 3 %.
- **Medium and SemiBold** moved with it (stems 97 → 101 and 110 → 112) so that the steps up to the Bold stay even.
  Light and Bold keep their pens. Bold is now 1.32 times as dark as Regular (1.42 before).
- **Punctuation dots** of `. : ; ! ?` are 11 % larger (150 → 166 units in Regular), and the tails of `,` and `;`
  are deeper, thicker and reach further left. Straight quotes are 7 % taller.
- **`Q`**: the tail starts inside the counter and crosses the ring. `O` and `Q` were the closest pair in the font,
  10 % of their ink apart; now 17–19 %.
- **`3`** is more open on the left (shorter arms and middle bar): `3` and `8` 38 % → 45 % apart at 12–16 px.
- **`r`** stands 13 units further right and its arm ends lower: the white on its right falls from 310 to 282 units
  (`rl` 555 → 526). `f` and `j` moved towards the middle of their white; the tails of `l` and `t` are larger.
- **The dot of `i` and `j`** is 5 % larger and sits 16 units higher, so that a row stays empty between dot and
  stem at 11–16 px in every style. In 1.5.0 Bold lost that row at 11 px.
- `*` is larger and heavier, `%` slightly heavier.
- In Light and Bold only these eighteen glyphs and what is built from them differ from 1.5.0:
  `! " % ' * , . 3 : ; ? Q f i j l r t`.

### Added

- **A test bench against the previous release**, written by `scripts/make-regression.py`:
  `tests/visual-regression/compare-previous-dark.png` and `-light.png` now show the confusable matrix, PHP/Drupal,
  TypeScript, Python and regular expressions at 12, 14 and 16 px, and `testbench.html` shows the same with both
  versions embedded, for a real browser. The 1.5.0 fonts it needs are in `tests/baseline/v1.500/`.
- Test: the dots of `i j ! : ;` stay clear of their stems at 11–16 px in all weights (635 tests in total).

### Not changed

- The grid: x-height 540, cap height 720, the advance, the operator axis, the line box. All bowls, the dotted zero,
  brackets, ligatures and features.

## [1.5.0] - 2026-11-27

A refinement after developer feedback. Every point of the brief was measured first;
`docs/history/AUDIT-1.5.0.md` has the numbers, including those for what was left alone.

### Changed

- **`$`**: the S is drawn at 94 % of the cap height and the strokes reach 0.15 cap heights beyond it (−108 to
  828 units; before −83 to 803 around a full-size S). `$` and `S` were the closest pair in the font: 14–16 % of
  their ink apart, now 30–44 %.
- **`G`**: the bar sits at 0.51 of the cap height (0.47) and starts left of the centre, and the upper arm is
  shorter than that of `C`. `G` and `C`: 21–22 % apart before, 27–28 % now.
- **`2`**: the side meets the diagonal at the waist of `3` and `8` (0.545 of the cap height, before 0.49). The
  head is as tall as their upper bowls and the diagonal runs at 44° instead of 40°.
- `Ĝ Ğ Ġ Ģ ² ₂ ½` follow. All other outlines are identical to 1.4.0 in all ten styles.

### Added

- Ligature **`|=`** (29 in total). Only the bar moves, as the colon does in `:=`: plain, the two signs stood 340
  units apart, twice as far as in any other compound assignment. `||=` keeps `||` and a plain `=`.
- **Nerd Font builds** as a separate download: `scripts/make-nerd-fonts.py` runs the official patcher
  (Nerd Fonts 3.5.1) in Docker for all ten styles in two variants, checks every file against its source and
  writes `releases/VarcodaMonoNerdFont-1.5.0.zip`. The fonts in `fonts/` are not touched. `docs/NERD-FONTS.md`
- **Release archives people can use.** `VarcodaMono-1.5.0.zip` now holds `ttf/`, `otf/`, `webfonts/`, the licence and
  a short `INSTALL.txt`, and nothing else; `VarcodaMono-1.5.0-web.zip` holds only the web fonts; `SHA256SUMS` lists
  their checksums. The earlier releases on GitHub had no files attached.
- `docs/INSTALLATION.md`: every system, eleven editors and terminals, OpenType features per application,
  troubleshooting, and a table of what was verified on which machine.
- `assets/code.png` and `assets/lookalikes.png` for the README.
- The project address in the fonts: name IDs 11 and 12, and the copyright line.
- `tests/test_project.py`: links and file names in the documentation resolve, its JSON and TOML examples parse and
  spell the family name correctly, and the release archives hold what the README promises (605 tests in total).
- `tests/visual-regression/compare-previous-dark.png` and `-light.png`: 1.4.0 against 1.5.0. Look-alikes and
  operators at 10, 11, 12, 13, 14, 16, 18 and 20 px, PHP, JavaScript and Python at 12, 14 and 16 px, one line in
  all ten styles. Written by `scripts/make-regression.py`; the 1.4.0 fonts it needs are in `tests/baseline/v1.400/`.
- Tests: `$` `S`, `G` `C` and `G` `6` joined the look-alike pairs; `|=` and `||=`; the shifts, ranges and compound
  assignments that must stay exactly as typed.
- The audit of this release, `docs/history/AUDIT-1.5.0.md`.

### Changed in the repository

- **Layout.** The TrueType fonts moved from `fonts/` to `fonts/ttf/`, next to `fonts/otf/` and `fonts/webfonts/`.
  The reference documents moved from the top level to `docs/` (`FEATURES`, `DESIGN`, `SPECIMEN`, `TESTING`,
  `QUALITY_REPORT`, `ROADMAP`; `BUILD.md` is now `docs/BUILDING.md`, `docs/PUBLISHING.md` is `docs/RELEASING.md`).
  The audits and release notes of all versions are in `docs/history/`.
- The README is a landing page: download, install, features with pictures, specifications, questions.
- The release workflow starts on the tags this project actually uses (`1.5.0`, not `v1.5.0`) and attaches both
  archives and the checksums to a draft release.
- The build workflow fails, instead of warning, when a committed font is not what the sources build.

### Fixed

- **Builds are byte-identical across machines again.** fontTools packs the GSUB table with HarfBuzz when
  `uharfbuzz` happens to be installed, and that package was listed only for the tests. A build without it produced
  the same fonts in a different byte layout, so every CI build since 1.2.0 warned that all committed fonts differed.
  `uharfbuzz` is now a pinned build dependency. Verified: 1.4.0 built on Windows 11 without it equals the Ubuntu CI
  artifact in all 30 files.
- The banner: the family name and the last line ran to the right edge of the picture.
- Documentation that still said the project was unpublished and its workflows had never run.
- A JSON example for VS Code that was not valid as written.
- `tests/font-validation/REPORT.md` no longer contains the path of the machine it was generated on.

### Evaluated, not changed

- **Weights.** Ink relative to Regular at 12–16 px: Light 0.74–0.77, Medium 1.13, SemiBold 1.28, Bold 1.42
  (JetBrains Mono Bold 1.33, Fira Code Bold 1.72). The steps are even and Light is clearly apart.
- **`a`** with a longer upper left: closer to `e` and `o` in every weight, under the limit of the tests in Light.
- `B 8`, `0 O`, `l I 1`, `p q`, `m`, quotes, backtick, brackets, braces, the question mark, `@`, `<=`: measured
  again, unchanged.
- Ligatures for `%=` `&=` `^=` `/=` `<<` `>>` `<<=` `>>=` `..` `...`; the features `salt`, `tnum` and `locl`:
  `docs/FEATURES.md`.
- Condensed widths (the program can redraw every glyph on a narrower cell, but `m w M W @` close up), Cyrillic,
  a variable font (552 of 649 glyphs are interpolation-compatible): not shipped.

## [1.4.0] - 2026-11-27

### Added

- **A written italic.** The italic lowercase is drawn instead of slanted: stems that reach the baseline leave it
  to the right (`a d h i k m n u`), arches branch out of their stem and thin there (`h m n r`, the bowls of
  `b p`), bowls run back up into their stem (`a d g q u y`), stems that start at the x-height begin with the
  blade cut, and `f` descends to the descender line and ends in a hook. Fifteen letters are redrawn in all five
  weights; `ı ŋ þ`, the accented letters and the alternates follow them (84 glyphs per italic differ from
  1.3.0). `c e j l o s t v w x z`, the capitals, figures and signs keep their construction and are sloped by
  9.5° as before. The drawings are in `scripts/fontsrc/glyphs_italic.py`; the reasons in `DESIGN.md` §13.
- Ligature **`*=`**, drawn like `+=` and `-=` (28 in total). `**=`, `/*=` and `??=` keep their longer ligature
  and a plain `=`.
- Specimen: comments and keywords of the twelve code samples are set in the italic; new sections "Regular and
  Italic" and "Before and after"; every ligature is listed. The Drupal sample covers namespaces, attributes,
  constructor promotion and the nullsafe operator.
- The browser test page embeds all ten styles and measures the italic.
- `tests/baseline/v1.300/VarcodaMono-Italic.ttf`: the previous italic, for the before/after panel.
- Tests for the italic letterforms, for clean and consistent italic outlines in all five weights, and for the
  operators of the brief (586 in total).
- `AUDIT.md` for this release (the previous one is now `docs/AUDIT-1.3.0.md`).

### Changed

- `scripts/fontsrc`: a glyph function chooses its italic form itself (`kit.ital`, `Master.italic`) instead of
  being swapped afterwards, so letters that are built from other letters follow them.

### Fixed

- In the italic, `ą` and `ª` were two-storey while `a` was single-storey.
- On Windows the headless Chrome test and the logo rasteriser built invalid `file://` URLs, and four scripts
  wrote CRLF line endings. The Chrome page test is now skipped on Windows, where `chrome.exe` returns no DOM.

### Unchanged

- **The five upright styles.** Every outline is identical to 1.3.0; only the version, the new ligature glyph and
  its lookup differ.

### Evaluated, not added

- A looped `k`, a script `s` and round `v` `w` in the italic; redrawn italic punctuation: see `AUDIT.md`.
- Variable font (551 of 648 glyphs are interpolation-compatible), Nerd Font builds, more arrows and
  mathematical operators: unchanged.

## [1.3.0] - 2026-11-26

### Added

- **Italics for all five weights** (Light Italic, Italic, Medium Italic, SemiBold Italic, Bold Italic), as TTF,
  OTF and WOFF2. Slant 9.5°. `a` is single-storey, `y` is the hooked squared form, `f` descends below the
  baseline; box drawing, block elements, arrows, geometric shapes, the radical and the Powerline symbols
  stay upright. Regular / Italic / Bold / Bold Italic are style-linked.
- A **STAT table** in every font (weight and italic axes), so applications group the ten styles correctly.
- Five more languages in the code specimen: TypeScript, Drupal PHP, YAML, Bash, PowerShell.
- `assets/test-sheet-dark.png` and `-light.png`: a fixed typography test at 10–18 px.
- `FEATURES.md`, `BUILD.md`, `TESTING.md`; `DESIGN.md` moved to the top level; a new `AUDIT.md` for this
  release (the 1.000 audit is now `docs/AUDIT-1.000.md`).
- 65 tests for the italics (580 in total).

### Changed

After feedback from readers:

- **The default zero is dotted.** The slashed zero was too close to the Danish and Norwegian letter `Ø`. It is
  still in the fonts as the registered `zero` feature (CSS `font-variant-numeric: slashed-zero`). `ss01`, which
  used to select the dotted zero, is retired: a setting that turns it on is ignored and shows the same zero
  as before. The number is not reused; `ss02`–`ss07` are unchanged.
- **`<=` and `>=` are no longer stretched** over both cells. The ligatures are 720 units wide instead of
  980 and centred on the border between the two cells, with white space on both sides; the chevron opens
  by 33° instead of 17° and reads as `<` again. Both signs now sit exactly on the operator axis.

### Evaluated, not added

- **Texture healing:** see `DESIGN.md`. Not implemented; the reasons are measurable and listed there.
- Ligatures for `*=`, `/=`, `%=`; `cvNN` features; a double-storey `g`: see `FEATURES.md`.
- Variable font (550 of 647 glyphs are interpolation-compatible) and Nerd Font builds: unchanged.

## [1.2.0] - 2026-11-26

First release under the name **Varcoda Mono**.
(An interim local build was called "Kerf Mono"; it was never published.)

### Changed

- **Renamed** from Vector Mono to Varcoda Mono (family name, file names, PostScript names). Vector Mono 1.000
  and Varcoda Mono can be installed side by side. Reasons: `docs/BRANDING.md`.
- **Squarer bowls,** in the direction of Saira: curve tension 0.62 → 0.67 and smaller corner radii; the
  squareness of `o` goes from 0.867 to 0.893 (Saira: 0.910).
- **Square dots** with a small radius on `i j . : ; ! ?` and the dieresis (were squircles).
- **Taller ascenders:** 756 → 772 units.
- **Blade cut:** the tops of `b d h k t` and the foot of `p` are sliced at an angle.
- `D` has tighter corners so it stays apart from the squarer `O`.
- After first public feedback: rounder parentheses, a heavier backtick in the lighter weights, and a question
  mark whose hook flows into the stem in one S-bend instead of meeting it at a right angle.
- After feedback on the first public post, two new defaults: **`q` has a short tail** turning right at the foot,
  so `p` and `q` are no longer mirror images, and **`m` has a short middle leg**. The previous shapes are
  `ss06` and `ss07`.
- **Weight scale.** Regular stem 78 → 84 units, Light 54 → 60, Medium 96 → 97; Bold unchanged at 124.
  Regular was the lightest of the fonts it was measured against.
- **Punctuation enlarged** after measurement: `. : ; ! ?` dots 124 → 150 units (Regular), comma 156×294 →
  189×319, quotes 80×241 → 94×270.
- Asterisk 344×360 → 404×426. Plus and equals 410 → 438 wide.
- Parentheses 180 → 286 wide, drawn as one continuous round curve. Brackets 213 → 240. Braces 285 → 336 with a sharper beak.
- `j` moved right and widened (side bearings 112/201 → 99/174); `r` moved left (135/81 → 121/77).
- Documentation restructured for a repository; the specification moved to `DESIGN.md`.

### Added

- **SemiBold** (600).
- Ligatures `:=` `**` `?.` `+=` `-=` (27 in total).
- Stylistic sets `ss03` (plain zero), `ss04` (flat-foot l), `ss05` (squared y), `ss06` (plain q) and `ss07` (long-leg m). `ss01` and `ss02` are unchanged.
- Powerline symbols U+E0A0–E0A2 and separators U+E0B0–E0B3.
- Superscript and subscript figures ⁰ ⁴–⁹ ₀–₉.
- WOFF2 web fonts and `varcoda-mono.css`.
- Tests for operator alignment, punctuation size, letter pairs that must not fuse (`rn`, `cl`), more
  look-alike pairs, the web fonts; 505 tests in total (350 before).
- Tools: `compare-fonts.py`, `check-interpolation.py`, `make-regression.py`, `make-assets.py`,
  `rename-family.py`.
- Repository files: audit, quality report, roadmap, contribution guide, issue and pull-request templates,
  CI workflows.

### Not included (investigated)

- Variable font: 97 of 647 glyphs are not interpolation-compatible yet.
- A squared (u-form) `y` as the default: at 12–14 px it measured too close to `g` and `u`, so it is `ss05`.
- Italics and a Nerd Font build: not started / not buildable in the release environment.

## [1.0.0] - 2026-11-25

Initial version, as "Vector Mono" (never published). Four weights (Light, Regular, Medium, Bold), 610
glyphs, Basic Latin, Latin-1, Latin Extended-A, box drawing and block elements, 22 ligatures, `ss01`,
`ss02`, TTF and OTF. The fonts are archived in `tests/baseline/v1.000/`.

[2.0.0]: https://github.com/solomonabraham/Varcoda-Mono/compare/1.9.0...HEAD
[1.9.0]: https://github.com/solomonabraham/Varcoda-Mono/releases/tag/1.9.0
[1.8.0]: https://github.com/solomonabraham/Varcoda-Mono/compare/1.7.0...1.8.0
[1.7.0]: https://github.com/solomonabraham/Varcoda-Mono/releases/tag/1.7.0
[1.6.0]: https://github.com/solomonabraham/Varcoda-Mono/releases/tag/1.6.0
[1.5.0]: https://github.com/solomonabraham/Varcoda-Mono/releases/tag/1.5.0
[1.4.0]: https://github.com/solomonabraham/Varcoda-Mono/releases/tag/1.4.0
[1.3.0]: https://github.com/solomonabraham/Varcoda-Mono/releases/tag/1.3.0
[1.2.0]: https://github.com/solomonabraham/Varcoda-Mono/releases/tag/1.2.0
