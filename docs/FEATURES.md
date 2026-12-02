# OpenType features

What the features of Varcoda Mono do, and why they are the way they are. How to switch them on in an editor or
terminal is in [INSTALLATION.md](INSTALLATION.md#opentype-features-in-your-application).

Everything here is in the compiled fonts and covered by tests (`TESTING.md`). Nothing is on by default
except what the application itself enables (most editors and terminals enable `calt`).

![All 29 ligatures off and on, and the stylistic sets](../assets/ligatures.png)

## Summary

| Feature | What it does | Default |
| --- | --- | --- |
| `calt` | 33 programming ligatures; the colon on the operator axis in code (`12:30`, `a?:b`) | controlled by the application's "ligatures" switch |
| `ss01` | raised asterisk, centred on the x-height | off |
| `zero` | slashed zero (the default zero is dotted) | off |
| `ss02` | single-storey `a` (and `à á â ã ä å ā ă ą`) | off |
| `ss03` | plain zero | off |
| `ss04` | `l` with a flat foot | off |
| `ss05` | squared, hooked `y` (and `ý ÿ ŷ`) | off |
| `ss06` | plain `q`, the mirror image of `p` (the default `q` has a tail) | off |
| `ss07` | `m` with three full legs (the default `m` has a short middle leg) | off |
| `ss08` | with `calt` on: `== === != !==` stay plain characters, every other ligature stays | off |

There is no `liga`, `kern` or `cvNN` feature and no GPOS table. See "What is deliberately missing".

## Ligatures (`calt`)

```
=== !== <=> <-> != == => -> <- <= >= && || ?? ++ -- :: // /* */ |> <| := ** ?. += -= *= |= ... .. <> =~
```

- **The text never changes.** Ligatures are drawn by substituting glyphs; copy, search and the file on disk
  see the original characters.
- **The grid never changes.** A ligature of *n* characters is *n* glyphs of 600 units: the first *n − 1* are
  empty spacers, the last one carries the drawing, which reaches back over the spacers.
- **Recognisable.** They are the original operators moved closer or joined, not new symbols. `!=` is an
  equals sign with a stroke, `=>` an arrow with a double shaft, `:=` lifts the colon to the level of the bars.
- **Not stretched.** `<=` and `>=` are compact signs, 720 units wide in their two cells of 1200, with white
  space on both sides. Stretched over both cells the chevron opened by only 17° and no longer read as `<`;
  now it opens by 33°.
- **Longer runs are left alone:** `====`, `---`, `///`, `....`, `=~~`, `>>=`, `-->`.
- **Shifts stay plain:** `<<` `>>` `<<=` `>>=` have no ligature, and `<=` `>=` never form inside the shifts.
- **Ranges (2.0.0):** `..` and `...` bring their dots to 0.76 of the advance apart instead of a whole cell, on the
  baseline; Rust's `..=` and Swift's `..<` keep plain periods. `<>` brings the chevrons within 46 units of each
  other but keeps both strokes, so it still reads as *not equal* (SQL, Pascal) or an empty type argument (Java,
  C#); `=~` (Perl, Ruby, shell) is `=` and `~` moved together like `+=`.
- **Longer operators keep their first ligature:** `**=` is `**` and a plain `=`, `??=` is `??` and `=`, `||=` is `||` and `=`, and the
  nullsafe `?->` is `?` followed by the arrow.
- **Equality you can count:** `ss08` turns back `== === != !==` (next section).
- **Why `calt` and not `liga`:** `calt` can look at context (needed to leave long runs alone), and it is the
  feature that editor and terminal ligature switches control. With `calt` off the font is complete.

## The colon in code (`calt`, since 2.0.0)

The colon sits on the x-height, as punctuation does in prose. In code it is an operator, and `calt` lifts it
50 units, so that its two dots are centred on the axis of `+ - = < >`:

- between figures: `12:30`, `08:00:00`;
- next to `?`, `=` and another colon: `a ?: b`, `x::y` with the ligature off, `:::`.

The ligatures `::` and `:=` draw their colons at the same height. A colon between letters or before a space
(`key: value`, `a ? b : c`) stays where it is. The lookup comes after the ligatures, keeps every advance and,
being part of `calt`, goes off with the ligatures.

## Plain equality operators (`ss08`, since 1.8.0)

The ligatures of `===` and `!==` stack three bars. From 12 px up they are three clear bars; below, there are not
enough pixel rows (three bars and two gaps need five rows, the sign has four at 11 px) and they merge into one grey
band: `===` is then told from `==` by its length only. Drawing the sign taller would distort it at every size
where it works, so `ss08` lets you keep these four operators exactly as typed while `->`, `=>`, `<=`, `&&` and the
other ligatures stay on.

| Typed | `calt` | `calt` + `ss08` |
| --- | --- | --- |
| `a === b` | three stacked bars | `===` |
| `a != b` | `=` with a stroke | `!=` |
| `x => y` | double-shafted arrow | double-shafted arrow |

How it works: the `ss08` lookup comes after those of `calt` in the font and turns their result back into the
typed glyphs. OpenType shapers apply lookups in that order whatever feature they belong to, so nothing more than
switching `ss08` on is needed. Without `calt`, `ss08` changes nothing. Tested with HarfBuzz
(`test_plain_equality_set`) and seen in Chrome on Windows; how to switch it on in each application:
[INSTALLATION.md](INSTALLATION.md#opentype-features-in-your-application).

## Slashed zero and stylistic sets

| Feature | Plain | With the feature | Use it when |
| --- | --- | --- | --- |
| `zero` | dotted `0` | slashed `0` | you prefer the classic slashed zero and never meet the letter `Ø` |
| `ss01` | `*` on the operator axis | `*` centred on the x-height | footnote marks, or the raised asterisk of older code fonts |
| `ss02` | double-storey `a` | single-storey `a` | you want a more geometric texture (it is always single-storey in the italics) |
| `ss03` | dotted `0` | plain `0` | prose or data where the mark distracts; `0` and `O` then differ only in width |
| `ss04` | `l` with a curved tail | `l` with a flat foot | you prefer a typewriter `l` |
| `ss05` | diagonal `y` | squared, hooked `y` | you want the most Saira-like form (closer to `g` and `u` at 12–14 px) |
| `ss06` | tailed `q` | plain `q` | you prefer the conventional `q` |
| `ss07` | short-leg `m` | full `m` | you prefer the conventional `m` |

`zero` and `ss03` both replace the zero; if both are on, `zero` wins.

`ss01` selected the dotted zero until 1.3.0, when that zero became the default; from 1.3.0 to 1.9.0 the set was
empty. Since 2.0.0 it raises the asterisk. Its lookup comes before those of `calt`, so with `ss01` on `**`,
`/*`, `*/` and `*=` are not joined: their ligatures are drawn with the asterisk on the axis.

## Italics and features

All features work the same in the italic styles. In the italics `a` is already single-storey, so `ss02` changes
nothing there. `ss05` gives the hooked `y` in the italic as in the upright (until 1.6.0 it was the italic's
default, which sat too close to `g`). `ss06` and `ss07` give the plain `q` and the long-leg `m` in their written
forms; `ss04` gives the flat-foot `l`. `ss08` acts on the ligatures, which are the same in both.

The italic lowercase is written rather than slanted (`DESIGN.md` §13). No feature switches it back to a slanted
roman: an application that wants an oblique can slant the upright itself.

## What is deliberately missing

| Not there | Why |
| --- | --- |
| `cvNN` character variants | they would duplicate the alternate sets one-to-one; sets are supported by more applications |
| A double-storey `g` | the single-storey `g` matches the squared bowls; a double-storey `g` needs two counters in a 600-unit cell and closes up in the heavier weights |
| Ligatures for `/=` `%=` `&=` `^=` | measured: the two signs already stand as close as those of `+=` (108–179 units apart, `+=` 162), and the slash, the per cent sign and the ampersand leave no room to move. Only `\|=` was loose (340 units) and got its ligature in 1.5.0 |
| Ligatures for `<<` `>>` | the chevrons are 159 units apart as they are |
| `salt` | it would turn all the alternates on together; the sets select each one |
| `tnum` | every figure already has the one advance, so the feature would be empty |
| `locl` | tried for Romanian (`Ş Ţ` to `Ș Ț`, which are in the font) and removed: `locl` is always on, and nothing in these fonts acts without being asked. Type the comma-below letters directly |
| Kerning (`kern`, GPOS) | a monospaced font must not move glyphs |
| Texture healing | evaluated and declined: `DESIGN.md` §14 |
