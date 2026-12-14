# Vancouver batch 1 — 57 single-stop audio scripts (staged, not wired)

Architecture Hunter's Vancouver guide (25 entries) plus 32 additions, one tour per place.
Coordinates for every stop are in the session's list (guide pins, owner pins, OpenStreetMap).

Per stop, in `scripts/`:
- `vancouver_NN_<slug>.txt` / `.md` — clean script (keeps the `[beat]` marker)
- `vancouver_NN_<slug>_TTS.txt` / `_TTS.md` — TTS-safe: lowercase phonetic respellings, no digits,
  hyphens, brackets or caps; `[beat]` removed for a paragraph break

Regenerate the TTS and Markdown copies after editing a clean script:

    python3 tools/make_variants.py      # must end "problems: 0"

Respellings live in `tools/respell.json`; sourced facts per stop in `research-notes.md`.
Nothing here is in `Resources/Tours.json` yet: no audio, no images, no catalogue entries.
