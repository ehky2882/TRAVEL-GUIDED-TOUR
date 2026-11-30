# Handoff 2026-11-30: 36-pin triage batch (23 Instagram creators)

The contributor (arthur.yung) pasted 41 Instagram reels and asked for triage first. Their rules: skip anything already pinned from the **same** creator, and stack a pin on another creator's existing entry when the two share a site. The triage was approved with three answers: keep David #33 over the damage post, keep both painting posts, and stack same-site pins.

## Pinned (36)

Sixteen are from a new creator, @philosophicallyinaccurate (art history): Milan Duomo, Pietà, Cave Canem, Lion Monument, the Medici Chapels trophy, Geefs' *Lucifer* at KMSKA, David, *The Ides of March* (Manchester Art Gallery), Vasa, Strasbourg and Cologne cathedrals, *Éminence Grise* (MFA Boston), the Sistine ceiling and the Mona Lisa theft. The other 20 cover restaurants (Gwanghwamun Jip, Kawai Shokudo, Kotaro, the Downey McDonald's), architecture (Canary Wharf station, Brooklyn Army Terminal, CAM, KAI, Amalienbad, SKAC, Rio cathedral) and oddities (the Belgravia policeman bollard, the Slim Shady cover pier, the Extinct Media Museum).

- **Stacked at 0 m on another creator's entry, as asked:** Kotaro, James Smith & Sons, Brooklyn Army Terminal, Downey McDonald's, Rio cathedral, CAM, Milan Duomo (on Atlas MIL), Pietà (St Peter's), Medici Chapels, Vasa, Sistine Chapel and Mona Lisa (on the Louvre place).
- **Where the coordinates came from:** Kawai Shokudo from geocoding.jp (two lookups agree; GSI only gave the district). The bollard is at the former Gerald Road police station, from the postcode-level hit. Kincsem Palace is OSM's node at Reáltanoda u. 12. The Eames Institute pin uses the city name "Richmond, California", because plain "Richmond, United States" is already Virginia.
- **KAI** opens on 5 Dec 2026. Its only cover is a green text card, so the hero is that card. The building is real (Dezeen, designboom); whether the video shows renders could not be checked.
- 7 reels use licensed music and will not play inline.

## Not pinned (5)

- **Same-creator duplicates:** Museum SAN (@benlookingatart, `DgDWMTqBTwE`; Ed had also dropped it on 11/29) and HSBC (@archimarathon, which already has the HSBC atrium).
- **Dropped by the contributor's choice:** David's damage history (`DgDobsLBQC4`, the same creator's second David post).
- **Not place-based:** Washington DC "before it was the capital" (`Df2bky-tWRD`).
- **Held:** Janome Sushi (@asamapov, `DgIPXurBTHu`). The branch is unknown; Sugamo (1-26-2) is the best guess, and someone needs to watch the video.

## Environment

- `upload-images.py` got HTTP 403 on `gh api`, so the 36 heroes went up by the plumbing method (one gh-pages commit, 36 adds, `83ea2e7`).
- The Wikidata spine lookup was not run (same reason as 11/29), so CI's spine audit will report these pins as missing from the cache.

## For Edward

12 place questions are in `status/owner/place-batch-261130.md`: 6 possible new places and 6 joins to existing places. Two of them are part-vs-whole.
