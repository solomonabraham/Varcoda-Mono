**Varcoda Mono 1.9.0** adds variable fonts and the letters of Azerbaijani, the Vietnamese horn letters, the florin
and the pinyin vowels. Everything that was there in 1.8.0 looks exactly as before.

## Download

| File | For |
| --- | --- |
| **`VarcodaMono-1.9.0.zip`** | **almost everyone:** `ttf/` to install, `otf/` and `variable/` as alternatives, `webfonts/`, the licence and a short install guide |
| `VarcodaMono-1.9.0-web.zip` | websites: ten WOFF2 files with `varcoda-mono.css`, or the two variable WOFF2 files with `varcoda-mono-variable.css` |
| `VarcodaMonoNerdFont-1.9.0.zip` | terminal prompts with icons: "VarcodaMono Nerd Font" and "VarcodaMono Nerd Font Mono", all ten styles |
| `SHA256SUMS` | checksums of the archives |

Install all ten files of the `ttf` folder, so that applications find the real Bold and Italic, then choose the
family `Varcoda Mono`. Every system, editor and terminal:
[docs/INSTALLATION.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/INSTALLATION.md).
Coming from 1.8.0, no setting needs to change.

## New

- **Variable fonts.** `variable/VarcodaMono[wght].ttf` and `VarcodaMono-Italic[wght].ttf` hold every weight from
  300 to 700, for example 450 between Regular and Medium. The five named weights look exactly like the static fonts.
  They are not hinted: on Windows at small sizes the static TTF files stay sharper, so install one set or the
  other, not both. For websites: `varcoda-mono-variable.css`, two files of 55 and 59 kB.
- **More languages.** `Ə ə` for Azerbaijani, `Ơ ơ Ư ư` for Vietnamese, `ƒ`, and the pinyin vowels with caron and
  with dieresis and tone mark (`ǎ ǐ ǒ ǔ ǖ ǘ ǚ ǜ` and their capitals). 602 characters in all. The rest of
  Vietnamese (the tone marks over every vowel) is not covered yet.

## Looked at and kept

- Every glyph of 1.8.0: outlines and small-size rendering are unchanged.
- The italic's curves: the slant changes their weight by about 4 % at the corners of a bowl, a tenth of a pixel at
  16 px; not worth redrawing every italic letter.

## Known limitations

- The variable fonts are not hinted.
- `{` and `(`, and `*` and `+`, are still closer than in some other coding fonts.
- The two marks of `ǚ ǜ` merge at 12–13 px; `ə` is close to `e` and `a` at 10–12 px, as in every font.
- No combining accents, Greek, Cyrillic or full Vietnamese yet; the plan is in the roadmap.
- The slant of the italic is a shear; italic capitals, figures and signs are the sloped upright forms
- Automatic hinting only
- Built and tested on Windows 11 and rendered in Chrome there; no editor or terminal was driven by a test, macOS
  was not looked at

Full list: [CHANGELOG.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/CHANGELOG.md).
Audit: [docs/history/AUDIT-1.9.0.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/history/AUDIT-1.9.0.md).
Evidence: [docs/QUALITY_REPORT.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/QUALITY_REPORT.md).
