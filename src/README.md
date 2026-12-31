# Build sources

These are the working files used to build the site and the booklets. The scripts use absolute paths under `/home/claude/`, so restore them there first:

```bash
cp -r src/jaap    /home/claude/jaap
cp -r src/chalisa /home/claude/chalisa
cp -r src/books   /home/claude/books
cd /home/claude/jaap/build && npm install escape-string-regexp   # only dependency
```

## Jaap Sahib (`jaap/`)

- `src.json`: Gurmukhi lines from the Shabad OS database. `build/parse.js` → `build/stanzas.json` (199 stanzas, words as `[gurmukhi, roman]`; merges *sunit* (141) and *sarabdā* (60, 73, 199)).
- English glosses and translations: `build/g1.txt`, `g2.txt`, `g3.txt` (`#n` = stanza, gloss lines `a / b / c`, `= translation`). Check alignment with `node build/check.js`.
- Russian: `build/ru_gloss.tsv` (English gloss → Russian gloss), `build/ru_tr.txt` (`n<TAB>translation`).
- Per-word overrides: the `OV` map in `build/build.js`. Keys are `stanza.line.word:gurmukhi`, `stanza.line:gurmukhi` or `stanza:gurmukhi`; values are `[english or null, russian]`.
- Russian Cyrillic: taken from gobindsadan-rus.org (`build/gs_ru.txt`). `build/gs_align.js` aligns it to our words and writes `build/gs_map.json`; underlined letters are stored as `⟨x⟩`.
- Latin transliteration: taken from the user's Word document. `build/docx/extract.py` and `build/docx/align.py` produce `build/docx/rom_final.json` (switch: `ROMDOC`, on by default).
- Build: `cd /home/claude/jaap/build && node build.js` → `/home/claude/jaap/data.json`.
- Page: `jaap/index.html` (the copy in the repo root `jaap-sahib/index.html` has absolute links and favicons; keep both in step).

## Hanuman Chalisa (`chalisa/`)

`data.json` is the source and is edited directly. Each word is `[latin, english gloss, cyrillic, russian gloss]`, with an optional fifth item `"|"` for the pause inside a doha line; `t` and `tr` are the English and Russian renderings; `n` is empty for the dohas. The old generator (`src.txt`, `build.js`) is in `archive/hanuman-chalisa-old-build/` and no longer matches the text.

Page: `chalisa/index.html` (the copy in `hanuman-chalisa/index.html` has favicons; keep both in step).

## Booklets (`books/`)

`python3 build_all.py jaap:ru jaap:en chalisa:ru chalisa:en` renders the A5 pages and the A4 booklets (Playwright + pypdf). Fonts: Lora, Bitter, Fira Sans, FreeSerif.

## Publishing

Copy each `data.json` into `jaap-sahib/` or `hanuman-chalisa/` and the PDFs into `pdf/`, then commit and push. GitHub Pages serves the site.
