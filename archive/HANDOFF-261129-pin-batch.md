# Handoff 2026-11-29: 39-pin triage batch (36 creators)

Ed pasted 50 links (46 Instagram, 4 TikTok), "new links started 11/13". They were triaged, read by hand, and 39 were pinned. A 40th, the Imanishi Motoakasaka Building, and a 41st, Macchina (the Pagani Zonda café, @cvlager, Centre Point, 181 Gloucester Rd, Wan Chai), were added once Ed supplied their addresses, and a 42nd, the former front door of Marjorie Merriweather Post's apartment at 1107 Fifth Ave, once Ed confirmed it is a different post from the existing 1107 Fifth pin (Imanishi: 1-1-16 Motoakasaka, GSI block-level coordinate).

## Pinned (42)

Mostly architecture (Glenstone, Milwaukee City Hall, Miho Museum, Lingotto, Guardian Building, Fallingwater, Hollyhock House, the V. C. Morris shop, MOA at UBC), plus three NYC food posts (Sea & Sea, Renee's Kitchenette, Church of Sweden Café) and Jade Mountain in Saint Lucia (the first Saint Lucian content).

- Locations came from captions, Nominatim (each hit read for the right building, not a centroid), and cover frames: St. Michael's Church (Tiffany glass, plus the Graphic Content festival concert), The Fitzroy (named on the cover), Flower Power (di Suvero, Iceboat Terrace).
- Judgement calls Ed may want to check:
  - The Fermi post is pinned at Henry Moore's *Nuclear Energy* (the Chicago Pile-1 site).
  - @chicagoindetail's "1890s skyscraper" is pinned at the Reliance Building, from its cover frame.
  - The Joan of Arc statue is at 38.9216, -77.0358 (upper terrace, from published coordinates, not an OSM node).
  - Lingotto is pinned at the Pinacoteca Agnelli on its roof.
- 13 reels use licensed music and will not play inline.
- Instagram rate-limited six fetches mid-run; all succeeded on retry.

## Not pinned (11)

Four were already live. Ed dropped the other four on 2026-11-29: Museum SAN (DgDWMTqBTwE, a second take by the same creator), Arcadia CA (DfsJhe0IKrq, several buildings), the 1970s Toronto plaza (Df2Y92wsk9w, unidentified) and DgH-h61MyG5 (dead post).

## Environment

- The Default cloud environment was on Trusted network access (no Instagram or TikTok). It was switched to unrestricted with Ed's approval.
- `upload-images.py` got HTTP 403 from the proxy on `gh api`, so the heroes went up with the plumbing method in the atlas-upload skill (one gh-pages commit, 43 adds).
- The Wikidata spine lookup could not be run from this session: its privacy guard refuses a script that sends the owner's email address in a User-Agent. CI's spine audit will report that the cache lacks these 39 pins.

## For Edward

Ed answered all fifteen place questions "yes" on 2026-11-29. Ten new places (Central Park Tower, Fallingwater, Sea & Sea, Chicago Board of Trade Building, Museum of Anthropology at UBC, Hatoya Hotel, Arcosanti, Guardian Building, Church of Sweden Café, 1107 Fifth Avenue) and five joins (NACT, Mercedes-Benz Museum, Les Tours Aillaud, Hollyhock House, and the Vanderbilt Acorns into Grand Central Terminal), all 0 m. Places 610 → 620. The owner item is cleared.
