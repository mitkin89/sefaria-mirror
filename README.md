# Sefaria mirror

*Deutsch weiter unten.*

A complete copy of the public **[Sefaria-Export](https://github.com/Sefaria/Sefaria-Export)** (the bulk export of the
[Sefaria](https://www.sefaria.org) library) as of **30 November 2026** (`last_export.txt`), kept so that the
[Safran](https://github.com/mitkin89/Safran) library – and anyone else – can keep working if the export or the API changes.

Nothing was altered: every file is byte-identical to Sefaria's (MD5 as published by the bucket, in `catalog.tsv`).

## Contents

The files are attached to the GitHub **release** (too large for the repository itself), as ZIP archives that keep
Sefaria's paths:

| Asset | Content |
|---|---|
| `json-<Category>.zip` (14 archives: Tanakh, Mishnah, Talmud, Tosefta, Midrash, Halakhah, Responsa, Kabbalah, Chasidut, Jewish Thought, Musar, Liturgy, Reference, Second Temple) | all 19,875 text versions as JSON (`json/<categories>/<title>/<language>/<version>.json`, incl. the `merged.json` files) |
| `links.zip` | all intertextual links (`links/links0.csv` …) |
| `schemas.zip` | structure of every book (6,607 `schemas/<title>.json`) |
| `misc.zip`, `table_of_contents.json`, `books.json` | table of contents and the catalog of the export |

In the repository: `catalog.tsv` (every text file with title, language, version, **license**, source, size, MD5 and the
archive that contains it), `SHA256SUMS` for the release assets, and `scripts/` to download a fresh copy and pack it.

ZIP archives allow reading single files: a program can fetch only the archive's directory and then the one entry it
needs with HTTP range requests.

## Licenses

Each text keeps the license Sefaria gives for it (field `license` in the file and in `catalog.tsv`): Public Domain / PD
7,274 (incl. CC0 1,431), CC BY 1,002, CC BY-SA 316, CC BY-NC 1,049, CC BY-NC-SA 1, CC BY-NC-ND 39, “unknown” 1,938,
none given 145; the 8,111 `merged.json` files combine several versions, listed in their field `versions`.
Use each text according to its own license and credit Sefaria and the source named in `versionSource`.
Non-commercial (NC) texts may only be used non-commercially; ND texts only unchanged. This mirror is not an official
Sefaria publication. Sefaria's code and data terms: https://github.com/Sefaria/Sefaria-Export#license

---

## Deutsch

Vollständige Kopie des öffentlichen **Sefaria-Exports** (Stand 30. November 2026), damit Safran – und alle anderen –
weiterarbeiten können, falls Sefaria den Export oder die API einschränkt. Alle Dateien sind unverändert (MD5 in
`catalog.tsv`). Die Texte liegen als ZIP-Archive je Bereich im **Release**, dazu Verknüpfungen, Buchstrukturen,
Inhaltsverzeichnis und Katalog. Jeder Text behält seine Lizenz (siehe oben und `catalog.tsv`); nicht-kommerzielle Texte
nur nicht-kommerziell nutzen, ND-Texte nur unverändert. Keine offizielle Veröffentlichung von Sefaria.
