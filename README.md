# Sefaria mirror

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25215456.svg)](https://doi.org/10.5281/zenodo.25215456)

*Deutsch weiter unten.*

A complete copy of the public **[Sefaria-Export](https://github.com/Sefaria/Sefaria-Export)** (the bulk export of the
[Sefaria](https://www.sefaria.org) library) as of **30 November 2026** (`last_export.txt`), kept so that the
[Safran](https://github.com/mitkin89/Safran) library – and anyone else – can keep working if the export or the API changes.

Nothing was altered: every file is byte-identical to Sefaria's (MD5 as published by the bucket, in `catalog.tsv`).

## Contents

The files are in the folder `archives/` as ZIP archives under 95 MB each (GitHub's file limit is 100 MB), split by
category and, where needed, by sub-category; inside, Sefaria's paths are kept:

| Archives | Content |
|---|---|
| `json-<Category>[-<Sub-category>…].zip` | all 19,875 text versions as JSON (`json/<categories>/<title>/<language>/<version>.json`, incl. the `merged.json` files) |
| `links-….zip` | all intertextual links (`links/links0.csv` …) |
| `schemas.zip` | structure of every book (6,607 `schemas/<title>.json`) |
| `misc.zip`, `table_of_contents.json`, `books.json` | table of contents and the catalog of the export |
| `topics-list.zip`, `topics-<a…z, 0…9, _>.zip` | **not part of the export:** Sefaria's topics (4,107), saved on 14 December 2026 from the public API exactly as Safran requests them (`/api/topics?limit=0` and `/api/v2/topics/<slug>?with_refs=1&with_links=1&annotate_time_period=0`), as `topics/list.json` and `topics/t/<slug>.json`; script `scripts/topics.py` |

In the repository: `catalog.tsv` (every text file with title, language, version, **license**, source, size, MD5 and the
archive that contains it), `SHA256SUMS` for the archives, and `scripts/` to download a fresh copy and pack it.

ZIP archives allow reading single files: a program can fetch only the archive's directory and then the one entry it
needs with HTTP range requests.

## Licenses

Each text keeps the license Sefaria gives for it (field `license` in the file and in `catalog.tsv`): Public Domain / PD
7,274 (incl. CC0 1,431), CC BY 1,002, CC BY-SA 316, CC BY-NC 1,049, CC BY-NC-SA 1, CC BY-NC-ND 39, “unknown” 1,938,
none given 145; the 8,111 `merged.json` files combine several versions, listed in their field `versions`.
Archived on Zenodo: doi:[10.5281/zenodo.25215456](https://doi.org/10.5281/zenodo.25215456) (version 2026-11-30).
Use each text according to its own license and credit Sefaria and the source named in `versionSource`.
Non-commercial (NC) texts may only be used non-commercially; ND texts only unchanged. This mirror is not an official
Sefaria publication. Sefaria's code and data terms: https://github.com/Sefaria/Sefaria-Export#license

---

## Deutsch

Vollständige Kopie des öffentlichen **Sefaria-Exports** (Stand 30. November 2026), damit Safran – und alle anderen –
weiterarbeiten können, falls Sefaria den Export oder die API einschränkt. Alle Dateien sind unverändert (MD5 in
`catalog.tsv`). Die Texte liegen als ZIP-Archive (je unter 95 MB, nach Bereichen) im Ordner `archives/`, dazu Verknüpfungen, Buchstrukturen, die Themen (aus der API, 14. Dezember 2026),
Inhaltsverzeichnis und Katalog. Jeder Text behält seine Lizenz (siehe oben und `catalog.tsv`); nicht-kommerzielle Texte
nur nicht-kommerziell nutzen, ND-Texte nur unverändert. Keine offizielle Veröffentlichung von Sefaria.
