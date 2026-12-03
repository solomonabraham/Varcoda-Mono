**Varcoda Mono 2.0.0** redraws the symbols that code leans on most (`{ } ( ) * - = ~ ^`), adds four ligatures,
lifts the colon onto the operator axis in code, and brings a raised asterisk and rounded Powerline separators.
Letters, figures, spacing and line height are exactly as in 1.9.0.

## Download

| File | For |
| --- | --- |
| **`VarcodaMono-2.0.0.zip`** | **almost everyone:** `ttf/` to install, `otf/` and `variable/` as alternatives, `webfonts/`, the licence and a short install guide |
| `VarcodaMono-2.0.0-web.zip` | websites: ten WOFF2 files with `varcoda-mono.css`, or the two variable WOFF2 files with `varcoda-mono-variable.css` |
| `VarcodaMonoNerdFont-2.0.0.zip` | terminal prompts with icons: "VarcodaMono Nerd Font" and "VarcodaMono Nerd Font Mono", all ten styles |
| `SHA256SUMS` | checksums of the archives |

Install all ten files of the `ttf` folder, so that applications find the real Bold and Italic, then choose the
family `Varcoda Mono`. Every system, editor and terminal:
[docs/INSTALLATION.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/INSTALLATION.md).
Coming from 1.9.0, no setting needs to change. If you had `ss01` switched on (it did nothing since 1.3.0), it now
raises the asterisk.

**Why 2.0.0 and not 1.10.0:** font files store the version as a number. 1.10.0 would be written as 1.1, lower than
1.9, and some systems would keep 1.9.0 when both are installed.

## New

- **Clearer brackets and signs.** `{ }` end in a sharp point, and `( )` are rounder, so `{` and `(` are told apart
  at a glance. The asterisk has longer arms that widen at the tips and stays open at 10–13 px. The hyphen is a
  little shorter than `+` and `=`, the bars of `=` stand further apart (in Bold, `===` shows three bars at
  10–11 px), the tilde is lighter in the middle, and `^` is a `<` turned upright.
- **Four ligatures:** `..` `...` `<>` `=~`, 33 in all. `..=` `..<` `....` and `=~~` stay as they are.
- **The colon in code.** Between figures (`12:30`) and next to `?`, `=` and another colon (`a ?: b`, `::`), the
  colon moves up onto the axis of `+ - = < >`. Colons in prose stay where they were. This comes with the
  ligatures (the `calt` feature).
- **`ss01` Raised asterisk:** `*` centred on the x-height, for `a * b` and pointers. While it is on, `**` `/*`
  `*/` and `*=` are not joined.
- **Powerline:** the rounded separators U+E0B4 and U+E0B6, and the column number U+E0A3, upright in the italics.
  The Nerd Font build keeps these drawings.

## Fixed

- The accent tilde of Medium (`ã ñ õ ĩ ũ`) had a hairline slit and a spur under each hump; it is closed now.
- The variable fonts are built byte for byte the same on Windows and Linux.

## Known limitations

- The variable fonts are not hinted: on Windows at small sizes the static TTF files stay sharper.
- `g` and `q` remain close at small sizes, as in several other coding fonts.
- The two marks of `ǚ ǜ` merge at 12–13 px; `ə` is close to `e` and `a` at 10–12 px, as in every font.
- No combining accents, Greek, Cyrillic or full Vietnamese yet; the plan is in the roadmap.
- The slant of the italic is a shear; italic capitals, figures and signs are the sloped upright forms.
- Automatic hinting only.
- Built and tested on Windows 11 and Ubuntu (CI), rendered in Chrome on Windows; no editor or terminal was driven
  by a test, and macOS was not looked at.

Full list: [CHANGELOG.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/CHANGELOG.md).
Audit: [docs/history/AUDIT-2.0.0.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/history/AUDIT-2.0.0.md).
Evidence: [docs/QUALITY_REPORT.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/QUALITY_REPORT.md).
