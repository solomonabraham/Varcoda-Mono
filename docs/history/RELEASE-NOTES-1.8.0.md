**Varcoda Mono 1.8.0** is a refinement for optical balance and consistent construction. Every character was
measured again, in code at 10–20 px and against other coding fonts; three things changed, everything else was
kept on purpose.

## Download

| File | For |
| --- | --- |
| **`VarcodaMono-1.8.0.zip`** | **almost everyone:** `ttf/` to install, `otf/` as an alternative, `webfonts/`, the licence and a short install guide |
| `VarcodaMono-1.8.0-web.zip` | websites: ten WOFF2 files and `varcoda-mono.css` |
| `VarcodaMonoNerdFont-1.8.0.zip` | terminal prompts with icons: "VarcodaMono Nerd Font" and "VarcodaMono Nerd Font Mono", all ten styles |
| `SHA256SUMS` | checksums of the archives |

Install all ten files of the `ttf` folder, so that applications find the real Bold and Italic, then choose the
family `Varcoda Mono`. Every system, editor and terminal:
[docs/INSTALLATION.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/INSTALLATION.md).
Coming from 1.7.0, no setting needs to change.

## Changed

- **`a[i]` and `a[1]` are easier to tell apart.** `i` now stands on a narrower foot that starts right under its
  serif. Until now `i` and `1` had the same foot, so the two only differed at the top. `1`, `l` and `I` are
  unchanged, and `i` stays as far from `l` as before.
- **Accented `i` and `j` match their letters.** `í ì î ï ĩ ī ĭ į` and `ĵ` were built on dotless forms that had
  been drawn separately and differed slightly; the dotless `ı` and `ȷ` are now `i` and `j` without the dot, and
  the circumflex of `ĵ` sits over the stem.

## New

- **`ss08`, Plain equality.** With ligatures on, `== === != !==` stay exactly as typed while arrows, `<=`, `&&`
  and the other ligatures stay joined. At 10 and 11 px the three bars of the `===` ligature run together; with
  `ss08` you can always count them. In VS Code: `"editor.fontLigatures": "'calt', 'ss08'"`; in Windows Terminal:
  `"features": { "calt": 1, "ss08": 1 }`.

## Looked at and kept

- `1` with its foot: a footless `1` separated it better from `i` and `I`, but made `101` and `11` thin and uneven.
- The braces, the asterisk, the open letters and the brackets in their cells: every variant traded one improvement
  for a new weakness.
- No ligatures for `...` and `<>`: an ellipsis is three periods in monospaced text, and `<>` means *not equal*
  in SQL but an empty type argument in TypeScript.

## Known limitations

- `{` and `(`, and `*` and `+`, are still closer than in some other coding fonts.
- Latin only; the plan for Greek, Cyrillic, Vietnamese and combining marks is in the roadmap.
- No variable font, no condensed widths
- The slant of the italic is a shear; italic capitals, figures and signs are the sloped upright forms
- Automatic hinting only
- Built and tested on Windows 11 and rendered in Chrome there; no editor or terminal was driven by a test, macOS
  was not looked at

Full list: [CHANGELOG.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/CHANGELOG.md).
Audit: [docs/history/AUDIT-1.8.0.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/history/AUDIT-1.8.0.md).
Evidence: [docs/QUALITY_REPORT.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/QUALITY_REPORT.md).
