**Varcoda Mono 1.7.0** is a glyph-by-glyph refinement: every character was looked at, at display size and at
10–16 px, and the signs that came too close to a neighbour were redrawn. The grid, the weights, the features and
the rest of the alphabet are unchanged.

## Download

| File | For |
| --- | --- |
| **`VarcodaMono-1.7.0.zip`** | **almost everyone:** `ttf/` to install, `otf/` as an alternative, `webfonts/`, the licence and a short install guide |
| `VarcodaMono-1.7.0-web.zip` | websites: ten WOFF2 files and `varcoda-mono.css` |
| `VarcodaMonoNerdFont-1.7.0.zip` | terminal prompts with icons: "VarcodaMono Nerd Font" and "VarcodaMono Nerd Font Mono", all ten styles |
| `SHA256SUMS` | checksums of the archives |

Install all ten files of the `ttf` folder, so that applications find the real Bold and Italic, then choose the
family `Varcoda Mono`. Every system, editor and terminal:
[docs/INSTALLATION.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/INSTALLATION.md).
Coming from 1.6.0, no setting needs to change.

## Changed

- **`6` and `9` no longer look like `8`.** Their side now bends into a straight diagonal, the way the side of `2`
  does, instead of curling over the top. The curled `6` closed up at small sizes: in timestamps, hex and IDs it
  was the easiest figure to misread. `6` and `8` are now twice as far apart.
- **Braces and brackets keep their shape in Bold.** The middle point of `{ }` reaches further out, and `[ ]` have
  longer arms, so that neither reads as a parenthesis at 12 px.
- **The backtick is unmistakable.** It is shallower, so that it no longer turns into a smudge next to `'` in
  template strings, SQL identifiers and shell substitutions. It stays a diagonal down to 10 px.
- **`g` has a flat ear** at the top right, which tells it from `q` at the x-height.
- **`Q`** has a longer tail that starts higher inside the counter.
- **Italic `y`** takes the diagonal form of the upright, as `v w x` do. The hooked form sat almost on top of the
  italic `g` at small sizes; it is still available with `ss05`.
- **`++` and `--`** stay two signs when ligatures are on. `--` used to close into one long dash, so that `--help`
  read as `—help`.

Nothing else moved: only `6 9 g Q { } [ ]`, the backtick, what is built from them, the two ligatures and the italic
`y` differ from 1.6.0.

## Looked at and kept

- The asterisk: a five-armed star was built and did not stand further from `+`. The asterisk stays centred on the
  operator axis, where `*=` and `/* */` need it.
- The tailed `q`, the round parentheses, `$`, `1`, `A`, the open `c` and `e`, the colon and semicolon.

## Known limitations

- `g` and `q`, and `O` and `Q`, are still the closest pairs of their kind, though further apart than before.
- No variable font, no condensed widths, Latin only
- The slant of the italic is a shear; italic capitals, figures and signs are the sloped upright forms
- Automatic hinting only
- Built and tested on Windows 11 and rendered in Chrome there; no editor or terminal was driven by a test, macOS
  was not looked at

Full list: [CHANGELOG.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/CHANGELOG.md).
Audit of every character: [docs/history/AUDIT-1.7.0.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/history/AUDIT-1.7.0.md).
Evidence: [docs/QUALITY_REPORT.md](https://github.com/solomonabraham/Varcoda-Mono/blob/main/docs/QUALITY_REPORT.md).
