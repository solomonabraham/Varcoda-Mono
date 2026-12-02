# Roadmap

**1.9.0** is the version in the repository; it is not tagged yet, and the last tag is 1.7.0. Everything below it is a plan, not a promise, and none of it is available in the
current fonts. Version numbers may shift; the order reflects dependencies and expected value.

| Version | Status | Scope |
| --- | --- | --- |
| 1.0.0 | never published (as Vector Mono) | four weights, Latin Extended-A, box drawing, 22 ligatures |
| 1.2.0 | released 26 November 2026 | rename, squared Saira-inspired geometry and blade-cut extenders, measured legibility refinements, SemiBold, 5 ligatures, 2 stylistic sets, Powerline, WOFF2, repository scaffolding. Covers what was originally sketched as 1.1 (legibility) and 1.2 (ligatures and features) |
| 1.3.0 | released 26 November 2026 | italics for all five weights (own `a`, `f`, `y`), STAT table, typography test sheet, feature / build / testing documentation |
| 1.4.0 | released 27 November 2026 | a written italic lowercase in all five weights, the `*=` ligature, a specimen with comments and keywords in the italic, build and tests on Windows 11 |
| 1.5.0 | tagged 27 November 2026 | `$`, `G` and `2` redrawn after measurement, the `\|=` ligature, a comparison sheet against the previous release, Nerd Font builds as a separate download; release archives with an install guide, the installation guide, a reorganised repository |
| 1.6.0 | tagged 27 November 2026 | a Regular 7 % heavier for dark themes, with Medium and SemiBold re-spaced; larger punctuation dots and comma tails; `Q` and `3` redrawn; `r f j l t` re-centred; the dot of `i j` clear of its stem at 11–16 px; a test bench against the previous release (`docs/history/AUDIT-1.6.0.md`) |
| 1.7.0 | tagged 29 November 2026 | a glyph-by-glyph review: `6` and `9` with an open diagonal, `g` with an ear, longer brace points and bracket arms, a shallower backtick, a longer tail on `Q`, the diagonal `y` in the italic, `++` and `--` as two signs; the look-alike tests extended to the italics (`docs/history/AUDIT-1.7.0.md`) |
| 1.8.0 | committed, not tagged | a review for optical balance and modular construction: `i` on a narrower foot that starts under its serif (`a[i]` against `a[1]`), `ı ȷ` drawn as `i j` without the dot, `ss08` for countable equality operators; a plan for international coverage (`docs/history/AUDIT-1.8.0.md`) |
| 1.8.x | planned | fixes from real-machine testing: VS Code, Cursor, Windows Terminal, PowerShell and JetBrains IDEs on Windows, macOS, HiDPI |
| 1.9.0 | tagged 1 December 2026 | variable fonts with a weight axis (300–700), upright and italic, from masters made compatible by a pass that keeps every outline; Latin Extended-B for living languages (`Ə ə Ơ ơ Ư ư ƒ`, pinyin); the italic's curves measured and the correction closed (`docs/history/AUDIT-1.9.0.md`) |
| **2.0.0** | **in the repository, not tagged** | symbols, contextual alternates and stylistic sets: `{ } ( ) * - = ~ ^` redrawn after measurement, the ligatures `.. ... <> =~`, the colon on the operator axis in code, `ss01` raised asterisk, Powerline U+E0A3, E0B4, E0B6, the spur in the Medium accent tilde removed. Numbered 2.0.0 because the fonts carry the version as a number, and 1.10.0 would read as 1.1 |
| 2.1.0 | planned | the Nerd Font build in CI, more arrows and math operators, Vietnamese (the horn and stacked accents exist since 1.9.0), Greek; narrow drawings of `m w M W @` as the first step towards a SemiCondensed width (`docs/history/AUDIT-1.5.0.md` §6) and towards Cyrillic |
| 3.0.0 | planned | hand-checked hinting at 11–14 px, combining marks, wider Latin; a stable glyph-name and feature contract |

## Why the open items are open

**Variable font: hinting.** Since 1.9.0 the family ships as two variable fonts. The weights are still drawn
with a different number of points at some joins (`python scripts/check-interpolation.py --list` names them), so the
build makes the masters compatible by adding points without changing any outline (`scripts/fontsrc/compat.py`).
What stays open is hinting: ttfautohint cannot hint variable fonts, so on Windows at 10–14 px the hinted static TTF
files remain the sharper choice.

**A weight between Regular and Medium for dark themes.** Light text on a dark background usually looks
thinner than the reverse. 1.2.0 answers this in two ways: Regular itself moved from a 78- to an 84-unit
stem (about 433 on the old 400–500 scale), and Medium (500) and SemiBold (600) are there to choose from.
1.6.0 moved the Regular again, to a 90-unit stem.
Since 1.9.0 the variable fonts give a continuous choice (for example 450); `tests/visual-regression/density.md`
has the measured ink density per size of the static weights.

**Italic curves (closed in 1.9.0).** The slant is applied as a shear, which makes the diagonal corners of a bowl
3.4–4.6 % heavier or lighter than upright: about 6 units in Regular, 0.1 px at 16 px. Drawing from slanted
skeletons would remove that at the cost of touching every italic glyph; at the sizes the family is for the
difference cannot be seen (`docs/history/AUDIT-1.9.0.md` §2.3).

**Nerd Font.** Since 1.5.0 `scripts/make-nerd-fonts.py` builds the patched files with the official patcher in
Docker and checks each one. They are a separate download, not part of the repository. Open: running that
build in CI and trying the files in real terminals. `docs/NERD-FONTS.md`.

## International coverage

Evaluated for 1.8.0 (`docs/history/AUDIT-1.8.0.md` §8). The fonts cover Basic Latin, Latin-1 and Latin
Extended-A completely; nothing is added until a script can be covered completely and to the same standard. In
this order:

| Step | Scope | What it needs |
| --- | --- | --- |
| Latin Extended-B | `Ə ə Ơ ơ Ư ư ƒ`, pinyin vowels with caron and with dieresis and tone | **done in 1.9.0** (`docs/history/AUDIT-1.9.0.md` §5) |
| Combining marks | U+0300–036F, starting with the 14 accents the font already draws | zero-width marks, a GPOS `mark`/`mkmk` feature and `ccmp` (the font has neither GPOS nor always-on features today); marks that also sit right in terminals that ignore GPOS. Decomposed text such as macOS file names needs it. Planned for 3.0.0 |
| Greek | monotonic Greek, about 74 characters | about 30 drawings; separating `ν ρ ι κ υ` from `v p i k u` |
| Cyrillic | U+0400–045F, 96 characters | about 60 drawings; `Ж Ш Щ Ы Ю ж ш щ ы ю` need the narrow drawings planned for 2.1.0; Bulgarian and Serbian forms as stylistic sets, not `locl` |
| Vietnamese | Latin Extended Additional (90 letters); `Ơ ơ Ư ư` exist since 1.9.0 | the hook above, the dot below, the circumflex and breve stacks; the flattened capital stacks of the pinyin vowels (1.9.0) are the model |
| Arabic, Indic scripts, CJK | – | not planned: they need shaping and, for CJK, double-width cells; they belong to typefaces made for them, used as fallback fonts |

## Ideas evaluated for 1.2.0

| Idea | Problem it solves | Benefit | Cost | Downside | Decision |
| --- | --- | --- | --- | --- | --- |
| Larger punctuation, brackets, asterisk | marks vanish at 12–13 px | high | low | none measured | **done** |
| Heavier Regular, SemiBold | thin text, gap in the scale | high | low | text looks slightly darker than 1.000 | **done** |
| `:= ** ?. += -=` ligatures | requested operators | medium | low | none (optional, tested) | **done** |
| Plain zero, flat-foot l | personal preference | low–medium | low | plain zero is closer to `O` | **done**, opt-in |
| Squarer bowls, square dots, taller ascenders | more character, in the direction of Saira | medium | low | `D`/`O` get closer (fixed with a squarer `D`) | **done** |
| Blade-cut extenders | a detail of its own | medium | low | invisible below about 16 px | **done** |
| Squared (u-form) y as default | matches the squared bowls | medium | low | too close to `g` and `u` at 12–14 px | opt-in (`ss05`) only |
| Powerline glyphs | prompts without a patched font | medium | low | uses private-use code points, as every terminal font does | **done** |
| Superscript/subscript figures | units, footnotes, chemistry | low–medium | low | none | **done** |
| WOFF2 | web use, documentation sites | medium | low | one more dependency (brotli) | **done** |
| Narrower capitals | more even capital rhythm | low | low | `8`/`B`, `0`/`O` get closer | rejected |
| Narrower cell / taller line | density, air | unclear | high | changes the design | rejected |
| Variable font | one file, any weight | high | high | needs restructured outlines | later (1.9) |
| Italic | emphasis, comments | high | medium (derived) | curves not optically corrected | **done** in 1.3.0; written lowercase in 1.4.0 |
| Texture healing | evens out m/w against i/l | unclear here: rhythm already measures level with the references | very high | glyphs must reach into neighbouring cells | not planned (see `DESIGN.md`) |
| Nerd Font build | icons in prompts | medium | medium | large files, third-party glyphs | **done** in 1.5.0, as a separate download |
| Manual hinting | crisper 11–13 px on Windows | unknown until tested on Windows | very high | maintenance | later (2.0), after evidence |
| Texture healing, width variants, more stylistic sets | - | low | high | complexity | not planned |
