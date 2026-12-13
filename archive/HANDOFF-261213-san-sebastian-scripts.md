# Handoff 2026-12-13: San Sebastián scripts (44 singles, scripts only)

**What:** an Architecture Hunter-style city guide for Donostia / San Sebastián (44 venues under Stay · Dine ·
Drink · Shop · Visit · Observe, with WGS-84 coordinates from OSM), then one single-stop Atlas audio script per
venue, in a clean and a TTS-safe version, as both `.txt` and `.md`. Everything is in `drafts/san-sebastian-batch1/`.
See its `README.md` for the sources read per venue and the thin ones.

**Not done:** no audio, no images, nothing in `Tours.json`, no maker or studio created, no audio-pending tracker
row. Wiring needs the recorded MP3s first. When it happens, run `check-coordinates.py --drop` on
`coordinates.tsv` and put La Viña and Ganbara to the owner as place candidates (both already exist as creator pins).

**Lessons:**
- Many San Sebastián venue sites refuse automated fetches (403/503, dead domains, two Txepetxa/Bar Nestor
  domains now redirecting to gambling sites). The city tourist board and euskadi.eus pages are the dependable
  primary layer.
- Draft first, then strike every sentence the sources don't carry. About 60 small claims came out that way.
- `tools/make_tts.py` holds the respelling table and fails on any surviving accent, `tx`/`tz`/`ñ`, all-caps word,
  digit or `[beat]`. Reuse it for other Basque/Spanish batches.
