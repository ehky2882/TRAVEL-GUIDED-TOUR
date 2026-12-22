# CLAUDE.md

## Project: Atlas

GPS-anchored audio tour platform. Makers record audio; consumers browse, download, and play while walking — audio auto-triggers at each stop. Closer to AllTrails than a guidebook.

**Spec:** `atlas_claude_code_prompt.md` — read before product decisions.
**Execution plan:** `ROADMAP.md` — read before implementation decisions.

Multi-platform SwiftUI. iOS 26.2 / macOS 26.2 / visionOS 26.2. Store name **Dozent**; the in-code
product name is still "Atlas" — legacy, do not "fix" it.

---

# ⚠️ READ FIRST — run this, do not trust this file for anything live

```bash
bash scripts/session-start.sh
```

**Many sessions work this repo at once.** They share one checkout, they open PRs against the same
files, and they finish in an order nobody controls. Nothing written in this file can keep up with
that, so the script prints the state instead of storing it: whose branch the shared checkout is on,
what PRs are open right now, which branches are ahead with no PR, whether the site and catalog are
serving, and what App Store Connect actually says.

**🔴 THE RULE: NEVER REPORT PERISHABLE STATE FROM A DOCUMENT.** This file is excellent at *durable*
facts — why a bug happened, why a decision was made, how a system works. It is **dangerous** for
facts that change with no commit, because nothing here updates when they do.

| Perishable — check it, never quote it | How |
|---|---|
| Program License Agreement, agreements, tax, banking | No API. A recent build that uploaded and processed = accepted. Otherwise **ask the owner** |
| App Store **released** version | **Checkable from ANY session, no key:** `curl -s "https://itunes.apple.com/lookup?bundleId=com.ehky.TRAVEL-GUIDED-TOUR&country=us"` — returns `version`, `currentVersionReleaseDate` and the live release notes. Use this before saying you could not check |
| App Store **unreleased** version / build / review state | `scripts/session-start.sh` (App Store Connect API). ⚠️ **A remote/web session has no key** (`~/Downloads/AuthKey_*.p8` is on the owner's Mac), so the script SKIPS this check there — say you could not check it, or **ask the owner**. ⚠️ A build **rejected at upload with 90186 `Invalid Pre-Release Train`** is also evidence: that train closed because Apple approved the version |
| What is merged, open, or in flight | `scripts/session-start.sh` (never this file's prose) |
| dozent.world, gh-pages catalog | `scripts/session-start.sh` (HTTP check) |
| Stripe standing · EU DSA trader declaration | **Cannot be checked from here — ask the owner** |

**If you cannot verify one of these, say you could not.** Do not fall back to what is written here.

**🔴 This has already cost the owner real trust.** On 2026-08-19 they were told by four sessions in
a row that an agreement they had *already accepted* was unaccepted — each session read one stale
line here and repeated it as current fact (corrected in #550). The same failure had happened days
earlier with *"our account is in test mode"*, which was false and nearly went to Stripe. The rule
*"check the live system, not a project note"* was written after the first one and then not applied
to the second. **Both were caught by the owner, not by us.**

And the line directly above this block used to read *"V1: Consumer-side only. No backend, auth,
payments, or maker upload"* — while the app shipped accounts, Supabase sync, ten paid IAP tiers and
a tour-upload wizard, and sat in App Store review. It was the **third** instance, in the first ten
lines of the file every session reads.

---

## Session workflow

- **⚡ Web/remote sessions CAN now build + ship real app features — no Mac required (since 2026-07-19).** The on-demand signed-TestFlight CI pipeline (`.github/workflows/testflight.yml`) builds + signs + uploads a device-testable TestFlight build from any branch on a cloud Mac. So a Linux web session writes SwiftUI/app code, pushes a branch, triggers a build (Actions → Run workflow, or a PR `build` label), and the owner reviews it on their phone — then merges. **This is proven: Journeys (PR #395) and Group Listen (PR #396) were both built end-to-end in web sessions and shipped this way.** The old rule "implementation work needs a local Mac session" is **retired** — do NOT tell the owner a feature has to wait for a local session. Details: `docs/testflight-ci.md`; § "On-demand signed TestFlight builds" in Current State.
  - **How a web session ships a feature:** write code on a branch → push → (open a PR so `ci.yml` runs the simulator build + unit tests, the web-session equivalent of `test_sim`) → trigger `testflight.yml` (Actions → Run workflow on the branch, or add the `build` label to the PR) → owner installs the TestFlight build + reviews on device → merge on owner OK + green CI. Repo is **public → Actions minutes are free**, build as often as needed.
  - Web sessions still can't run `test_sim`/simulator locally (no Mac in-session) — `ci.yml` on the PR is the stand-in. Device-only features (Group Listen sync, GPS geofence) still need the owner's real device(s) to verify.
- **Web sessions remain great for** project management, content uploads, planning, and now full feature builds. A separate local session is optional (for tight iterative simulator work), not required.
- Owner does not use Terminal. Claude handles all shell/git work.
- **Supabase / SQL / backend infra is beyond the owner's technical comfort — hand-hold maximally.** When guiding through Supabase (or any dashboard/SQL/infra) work: give **exact copy-paste-ready SQL blocks** (don't link to repo files — the repo is private and links 404), walk the dashboard **click-by-click**, explain each confirmation prompt (e.g. the "destructive operations" warning is just the `drop … if exists` lines on a fresh DB — safe), and never assume Terminal. The owner runs SQL by pasting into the Supabase **SQL Editor**.

## Claude Automation Rules

These happen **automatically, without the owner asking**.

| # | Trigger | What Claude does automatically |
|---|---------|-------------------------------|
| 1 | Every session start | **Run `bash scripts/session-start.sh`** (§ READ FIRST) + read the latest HANDOFF file — before any other work. It prints live state; this file does not have it. |
| 2 | After any edit to `Resources/Tours.json` | Run `swift scripts/validate-tours.swift`; fix errors before continuing |
| 3 | Before pushing any code PR | **Local (Mac) session:** call `test_sim` (XcodeBuildMCP); fix failures before pushing. **Web/remote session (no Mac):** open the PR so `ci.yml` runs the simulator build + unit tests (the `test_sim` stand-in); fix any red before merge. |
| 4 | Doc-only / content-only / asset PR is ready (CI green) | Squash-merge to `main` automatically — no owner approval gate. Resolve merge conflicts in-line. Delete the merged branch. **Code PRs (anything in `*.swift`, `*.xcodeproj`/`*.pbxproj`, `Assets.xcassets/`) wait for explicit owner OK + visual simulator confirmation — see § Merging PRs for the exact boundary.** One narrow exception: **adding new architect tags** auto-merges (§ Merging PRs). |
| 5 | Session ends (touched code or content) | Write `archive/HANDOFF-YYMMDD.md`; add a **one-line** row to `archive/README.md` (it is an index — the long account belongs in the handoff itself) and update `ROADMAP.md`. **🔴 Do NOT append a session narrative to this file.** That is what grew it to 1.5 MB — ~409,000 tokens on *every request of every session* (see § Current state). Touch `CLAUDE.md` only when a **durable rule** changes; a durable *lesson* goes in `docs/lessons.md`; everything else is the handoff's job. |
| 6 | Stale merged `claude/*` branches detected | Delete them via `git push origin --delete` — no prompting |
| 7 | Owner asks for a TestFlight build | **Web/remote session (preferred, no Mac):** push the branch, then trigger `.github/workflows/testflight.yml` (Actions → Run workflow on the branch, or add the `build` label to its PR) — CI builds + signs + uploads automatically; build number = `github.run_number` → `1.1 (N)`. See `docs/testflight-ci.md`. **Local (Mac) session:** bump `CURRENT_PROJECT_VERSION` in `project.pbxproj`, commit + push, `xcodebuild archive` (`docs/testflight.md`), owner uploads via Organizer. |
| 8b | **New city drop received, BEFORE wiring anything** | **Run `python3 scripts/check-coordinates.py --drop "<folder>" --city "<City>, <Country>"`.** A wrong coordinate is the only defect that is invisible to every other check — the validator passes, CI compiles, every URL 200s, and the tour simply never fires. It has shipped twice from the same upstream pipeline (Barcelona ×10, Milan ×2), **always displaced north**. Fix every GROSS before wiring; read every UNVERIFIABLE by hand; and **check the BIAS line — if the northward offset is gone, upstream has been fixed, and if it is still ~+10 m it has not, however clean the gross list looks.** |
| 8d | **A pin or tour needs a coordinate, or one looks wrong** | **Search the venue's NAME before ever saying an address cannot be found.** 🔴 On 2026-09-15 a session tried scraping byFood (403 Cloudflare), Tabelog (403), Overpass (blocked by the web egress proxy) and Instagram embeds (no location tag), concluded 42 Tokyo addresses were unobtainable, and handed the owner a list to source by hand. The owner asked *"the txt list all have names you can look up. you really think my brother can do a better job than you?"* — searching each name found **41 of 42**, taking the day from 4 pins fixed to **85**. **A blocked scrape is not an absent fact.** Search the name (in its own language), read the venue's own site out of the results, check OSM for a named node, and only then ask the owner — saying which routes you tried. ⚠️ **Nominatim CANNOT geocode a Japanese address**: in romaji it returns a postcode centroid indistinguishable from a venue hit (20 of 23). Use the GSI API, which states the precision of its own answer. ⚠️ **Verify by ward, not by distance** — that is what caught an address 229 km away in Aichi and a caption whose postcode contradicted its own place name. 🔴 **Never move a pin on a district-centroid distance**: three such pins came out 11 m right, 220 m wrong and 100 m wrong, having read as 269 m, 144 m and unparseable. Full detail: `docs/link-pin-runbook.md` § Getting the coordinate right. |
| 8c | **A link-pin batch or city drop has been merged** | **Run `python3 scripts/check-place-candidates.py` and put every EXACT group to the owner.** A new batch routinely lands a second entry on a site that already had one, and the pairing is invisible while you are looking at your own pins. 🔴 **This has now been missed twice.** The script exists because a San Francisco batch shipped with three candidates in it and the owner found them on the map; on 2026-09-14 a 34-pin batch shipped with **nine**, and the owner again spotted two of them (La Piscine, the Farnsworth House) before the script was run — then a third, the Fremont Lenin statue, unprompted. ⚠️ **A place is a COORDINATE: creating one MOVES every member onto a single point**, and `validate-tours` errors if a member's first stop is not exactly on it. Read `docs/places.md` first — two entries qualify, and part-vs-whole is explicitly undecided and goes to the owner. 🔴 **Then run `python3 scripts/join-places.py --max-move 100` too.** `check-place-candidates.py` only pairs UNPLACED entries, so an entry that belongs to a place that already exists is invisible to it; and join-places' own default radius is 25 m, which on 2026-09-22 had hidden **nine** exact-name joins at 26–96 m. CI now reports this in the *Place candidates* job. ⚠️ **Read each one before `--apply`** — a join can go the wrong way (MahaNakhon: the stray pin was the accurate one, so the place moved onto it), and **an Atlas tour's stop now sits ON its subject, exactly like a pin** (owner, 2026-09-23: *"as the catalog evolved I think [a deliberate spot to stand] would be increasingly difficult to manage for a large catalog"*). Move it as you would a pin. The one exception is a multi-stop walk whose stops are separate parts of one site (AMNH *Four Facades*): each stop's subject is its own facade, not the building's centre. |
| 8 | New tour added (to `Tours.json`) that lacks images | Run the image pipeline (§ Image Pipeline) automatically — no prompting — and **publish the **image picker** (§ Image Pipeline step 3: `scripts/make-image-picker.py` → Artifact) with ~12 verified candidates per tour, so the owner can tap hero + gallery and paste the picks back** (e.g. `"3 hero, 1, 7, 9"`). This is the standard "upload tours without images" flow. **Exception: owner-supplied images (Portugal/Porto/Lisbon tours) — do not run pipeline, use the provided assets.** **Always finish with `python3 scripts/check-image-duplicates.py --maker <CODE>` — or **`--pins`** for a link-pin batch (§ Image Pipeline step 8) — it is the only thing that catches an image written under the wrong tour's filename.** |
| 9 | Triggering ANY TestFlight build | **Always attach build notes — never ship a mystery build.** Provide two short sections: **What changed** (the features/fixes in this build) and **What to test** (concrete on-device steps + anything device-only). Put them in **(a)** the reply to the owner in chat, **(b)** the build's `notes` workflow input (Actions → Run workflow → *Build notes*, or the trigger call's inputs) — **the workflow then auto-attaches them to the build's "What to Test" field in TestFlight** (confirmed working 2026-07-25, via fastlane `upload_to_testflight` with `distribute_only: true` + `app_platform: "ios"`; falls back to PR title+body, then commit subject), so the owner reads them right in the TestFlight app — and **(c)** the PR body if a PR exists. Keep it plain-English for a non-technical owner. |
| 10 | Opening or merging a PR · dispatching a TestFlight build · finding or clearing an owner-blocked item | **Record it with `python3 scripts/status.py`, in the same commit — NEVER by editing `STATUS.md` by hand.** `--add-entry` for a session update, `--add-owner <slug> <title>` for something the owner owes, `--add-build <n> <title>` after dispatching, `--clear-owner <slug>` when it is done (a **delete**, not an edit). 🔴 **This is why:** the board used to be one file every session prepended to, so two sessions writing at once collided every time — **67 commits in a week, and #776, #820 and #843 each blocked by a documentation conflict, none of them a disagreement about code.** One file per entry cannot collide. **Re-derive, never predict:** `gh pr list --state open`, and read a build number back from the Actions run list. ⚠️ A **merged** PR that still needs an owner paste is NOT finished — it becomes a `status/owner/` item. |
| 11b | Editing catalog data BY HAND in the Supabase SQL Editor | **End with `select public.refresh_catalog_snapshot();`.** The catalog is materialised (`backend/catalog_snapshot.sql`) — `get_catalog()` serves a pre-built row, so an upsert is invisible to the app until the snapshot is rebuilt. `seed_from_toursjson.py` does this itself, so a normal content merge needs nothing. |
| 11 | Applying ANY SQL that touches `get_catalog` — or the owner reporting a feature "missing" that the code clearly ships | Run `python3 scripts/check-catalog-contract.py`. It asks the LIVE RPC what keys it returns and diffs them against the Swift models, which is the only way to catch a dropped key: every one of them is optional in Swift, so it decodes as nil and the feature silently stops existing — no crash, no log, no failed CI. This is how `places`, `priceTier` and `isPrivate` vanished for 14 hours on 2026-08-19. **Run it after the migration, not before.** |

## ⚠️ Egress — `get_catalog` is 2.3 MB and Supabase bills every byte

**2026-09-08: the owner was emailed for exceeding the free egress quota.** The
cause was not growth. `get_catalog()` returns the **whole catalogue in one
document**, and there is no way to ask it "has anything changed?" (it is a
POST RPC, so no ETag, no `If-None-Match`, no 304). **A fetch that finds
nothing new costs exactly as much as one that finds a whole new city.**

**Measured on the live RPC, 2026-09-14: 2,426,870 bytes on the wire,
TTFB 0.51 s** (was 2,276,264 bytes / **2.3 s** on 2026-09-12 — the payload grew
with content, and the TTFB fell 4.5x because the database moved off `t4g.nano`;
see the outage note below). ⚠️ **Egress is billed COMPRESSED, so measure
compressed** — take the wire bytes by sending `Accept-Encoding: gzip` by hand
rather than `--compressed`, which decompresses and reports the raw figure.
This file said **3.4 MB** until #795 dropped `stops.transcriptText`
(3.77 M characters, **37.5% of every billed byte**, rendered by no consumer
screen). 🔴 `longDescription` is **43.9% compressed — the largest single thing we send.**
The **8.2% this file carried was simply WRONG**, at every compression level
(re-measured twice on 2026-09-14: 43.9% at gzip level 1, which is what PostgREST
uses, 44.4% at level 9, against 29.4% raw). **It is still KEPT** — `TourDetailView`
renders it, `SearchView` searches it — and 🔴 **dropping it would be catastrophic
rather than a mere regression: `Tour.longDescription` is NON-OPTIONAL in
`Models/Tour.swift`, so a payload without it decodes `tours` as ZERO elements while
`ToursData` still succeeds, and `RemoteCatalogLoader` then overwrites the good
cache with the empty result.** See `docs/delta-catalog-fetch-design.md`.
🔴 **Re-measure rather than quoting this paragraph — it has been wrong twice.**

So the rules below are not micro-optimisation — they are the difference
between a session costing 44 MB and costing 8 KB.

| If you need… | Do this | Cost |
|---|---|---|
| the whole catalogue (keys, contract, audits) | `curl --compressed` / `Accept-Encoding: gzip` — **neither curl nor urllib asks for compression on its own** | 2.3 MB (was 3.4, was 10.5) |
| only the **status code** (liveness / timeout probes) | also `--max-filesize 2000`; the status arrives in the headers before the body, so a 57014 timeout is still caught. ⚠️ curl exits **63** on success here — read `%{http_code}`, not the exit code | **2 KB** |
| only a **row count** | `GET /rest/v1/tours?select=id&limit=1` with `Range: 0-0` + `Prefer: count=exact`; the answer is in the `content-range` response header | **47 bytes** |
| the catalogue's **freshness** | `POST /rest/v1/rpc/catalog_snapshot_age` | **34 bytes** |

🔴 **Egress is billed on the COMPRESSED bytes, so measure compressed.** Raw size
overstates text fields badly and two separate cuts here were nearly decided on
it — **and the example this file used for years was itself wrong**:
`longDescription` is **29.4% raw and 43.9% gzipped**, so compression made it a
*bigger* share, not a smaller one. ⚠️ **Compress at level 1, not Python's default
9** — PostgREST uses level 1, and level 9 understates the bill and mis-ranks
fields. Save one payload
(`curl --compressed … -o catalog.json`), then in Python remove one key at a
time and `len(gzip.compress(...))` the result — that one saved copy answers
every such question afterwards for free.

⚠️ **The count query counts DB rows, not app-facing tours.** Link pins are
`tours` rows with `kind='link'`, so it returns tours **+** pins (3,441 on
2026-09-12 against the RPC's 1,553 tours). Use it for "is the row count what I
expect", never as the catalogue's tour count.

🔴 **And when it does NOT match, that gap is a real signal — the database can
only ever be a SUPERSET of `Tours.json`.** `seed_from_toursjson.py` is
**upsert-only for tours and pins**, so a deletion from the catalogue reaches
the gh-pages mirror and the bundled seed and **never reaches Postgres, which
is the app's primary source**; removing content is always a two-part change,
the catalogue edit **plus** an SQL paste. Diff them with a paged id fetch
(`?select=id,title,kind&order=id&limit=1000&offset=N`, ~45 KB a page —
PostgREST silently caps at 1,000 rows, so **a single un-paged fetch will
invent thousands of false differences**), and **compare ids case-insensitively:
`Tours.json` stores pin ids UPPERCASE and Postgres returns them lowercase**, so
a naive diff reports every pin as missing. Two legitimate sources of extra rows:
**in-app maker uploads**, which live only in Postgres by design, and maker rows
with no content. Anything else is content the app is still serving after it was
deleted.

**🔴 Never poll `get_catalog` in a loop.** `scripts/session-start.sh` sampled it
**four times per session** purely to read a status code and threw all of it away
to `/dev/null` — **44 MB of egress at the start of every session**, likely the
single largest line item behind that email. It is now 8 KB and reports the same
`4/4 OK`. If you add a check that touches the RPC, the flags above are
load-bearing; do not "tidy" them off.

**⚠️ The app has the same shape, and raising the debounce only buys time.**
`DataService.foregroundRefreshInterval` is **900s** (was 60 — see the comment on
that init, which explains why it is an egress dial and not a freshness dial). A
cold launch always refreshes regardless.

### 🔴 The 2026-09-10 escalation, and what the dashboard actually said

A second notice arrived on **2026-09-10: 11.82 GB against 5 GB, grace period cut
from 4 October to 13 September.** The per-day breakdown settles the cause for
good, and it is worth knowing because two plausible theories were both wrong:

| | |
|---|---|
| **PostgREST** | **100.0% — every single day** |
| Auth | 28–64 KB/day |
| Storage | 977 bytes – 20 KB/day |
| Edge Functions | does not appear at all |

So it is this payload and nothing else. ⚠️ **238,583 Edge Function invocations
looked alarming and produce essentially zero egress** — do not chase that
number. ⚠️ And **it is not the users**: MAU was **17**.

The daily figures, which are the honest scoreboard for every fix here:

| 8 Sep | 9 Sep (the `--compressed` / debounce fixes land) | 10 Sep |
|---|---|---|
| **1,963 MB** | **493 MB** | **241 MB** |

The allowance is 5 GB/month ≈ **167 MB/day**. That is the number to beat.

**Two fixes now exist for it:**
1. **The cheap version check** — the app asks `catalog_snapshot_age()` (34 bytes)
   before downloading, and skips the fetch when nothing changed. Built; see
   `docs/catalog-version-check-design.md`. **Cuts how OFTEN we pay.**
2. **The transcripts are off the wire** (`backend/drop_transcript_from_catalog.sql`,
   2026-09-10). `stops.transcriptText` was **1.105 MB of 2.945 MB gzipped —
   37.5% of every byte billed** — sent for all 1,924 stops on every fetch and
   **displayed by no consumer screen at all** (only `Models/Stop.swift` and the
   maker paths, which query the `stops` table directly). Not a feature
   withdrawn; a field nobody read, taken off the wire. The column is untouched,
   and `String?` in Swift means every build already in the field decodes its
   absence as nil — so it needs no App Store release. **Cuts how MUCH we pay.**
   `check-catalog-keys.py` now carries a **`FORBIDDEN_STOP`** set that fails if
   the key ever returns: the damage runs that way, and nothing else would notice.

⚠️ **`longDescription` was considered in the same pass and deliberately KEPT.**
⚠️ **The reasoning recorded here was wrong on its numbers.** It said the "18%"
was raw and that gzipped it was only **8.2%**. Re-measured twice independently on
2026-09-14: **43.9% gzipped** at level 1 (which is what PostgREST uses) and 44.4%
at level 9, against **29.4% raw**. It is *used* — `TourDetailView` renders it,
`SearchView` searches it — so the KEEP decision stands, but it stands on being
load-bearing, not on being small.

**Delta fetching: both halves are LIVE — 1.1.3 was released on 2026-09-23 (build 176), with phased release over 7 days.**
`get_catalog_since(rev)` (`backend/catalog_since.sql`, #912) is applied to
production and returns **only the rows whose `rev` exceeds the cursor** — measured
2026-09-15 on a real change: **43 rows in 19,496 bytes against 2,427,222 for the
full catalogue**, and a **131-byte** envelope when nothing has changed. The client
that consumes it is merged (#914) and **device-verified on build 161** — a real
43-row delta applied on the owner's phone and the catalogue count came back
exactly right. It shipped in **1.1.3**, released by the owner on **2026-09-23**.

🔴 **It helps only the phones that have updated, and it arrives gradually.** Phased
release hands 1.1.3 to a growing share of automatic-update users over **7 days**, and
every phone still on 1.1.2 or older keeps downloading the **entire** catalogue whenever
anything changes. So egress falls **as adoption rises**, not on release day: judge it
by the Supabase daily egress figures (§ above, 167 MB/day is the line to beat), not by
the calendar. ⚠️ **Now that deltas are live, a catalogue-wide rewrite has a price** —
a migration that touches every row bumps every `rev`, and each updated phone then pays
**more than a full fetch** for it (`docs/delta-catalog-fetch-design.md` § the
2,752,051-byte case). Batch such backfills and do them rarely. **Re-derive the state
rather than quoting this paragraph** — the released version comes from the
`itunes.apple.com/lookup` one-liner in § READ FIRST, which lags App Store Connect by
hours (it still said 1.1.2 on the afternoon 1.1.3 was released).

**What is still NOT built:** **removals.** `removedIds` is always empty, so content
*deleted* from the catalogue reaches phones only via a full download — which
compounds the upsert-only deletion gap described above. City-scoped fetching is
also unbuilt, and is the separate answer to first-sync cost.

## Image Pipeline

Standard process for sourcing hero + gallery images for tours that don't have owner-supplied assets. Run this automatically whenever a new tour is added without images, or when the owner asks to improve existing images.

**Tools:** Unsplash API + Openverse API (sources) → Gemini vision (verification gate) → Pillow (resize/crop) → gh-pages (hosting) → Tours.json patch.

**Sources & API keys** (owner pastes secret-bearing keys fresh each session — do not store):
- **Unsplash:** `Client-ID <key>` header on `https://api.unsplash.com/search/photos`. Generic/atmospheric travel shots; weakest at exact-subject match.
- **Openverse:** `GET https://api.openverse.org/v1/images/` — aggregates 800M+ CC/public-domain works across 45+ sources (Wikimedia Commons, Flickr, Europeana, …) in one call. Search the place by name. No key needed for low volume, but **anonymous is throttled hard (~5 req/hr, 100/day)** — too low for a full pipeline run. To get the Standard tier (much higher limits): register once via `POST https://api.openverse.org/v1/auth_tokens/register/` (JSON: `name`, `description`, `email`) → returns `client_id` + `client_secret`; exchange them for a Bearer token via OAuth2 `client_credentials` at `POST /v1/auth_tokens/token/`, then send `Authorization: Bearer <token>`. Useful query params: `q`, `license`/`license_type`, `source`, `category`, `aspect_ratio=wide`, `size`, `page`, `page_size`. **License policy (owner decision 2026-06-08): prefer public-domain only — `license=cc0,pdm`.** The app has NO attribution UI (no credit field on `Tour`), and CC BY / BY-SA legally require crediting creator + license. PD images (`cc0`, `pdm`) carry no such obligation, so they're safe to ship as-is. Only fall back to BY/BY-SA if PD coverage is too thin *and* the owner OKs it for that tour. Wikimedia downloads: send a descriptive `User-Agent` and space requests ~1.5s apart — `upload.wikimedia.org` returns **HTTP 429** on rapid bursts. **Caveat: Openverse depth varies wildly by subject** — strong for some landmarks, near-empty for others (e.g. Seagram Building = one Wikimedia "Park Av" series + false matches). For a thin subject, query **Wikimedia Commons directly** (MediaWiki API, no key — e.g. the building's `Category:` page) for a deeper, cleaner pool, or add Unsplash.
  - ⚠️ **PD-only and "modern photos" pull AGAINST each other on famous old landmarks** (Rome extras, 2026-07-27). Public-domain imagery of a well-known monument is overwhelmingly 19th-century prints, because modern photographs of it are rarely released as PD — so a strict `cc0,pdm` search returns beautiful engravings and almost no photography. After mining Openverse *and* Commons deeply, Piazza del Quirinale / Santa Maria Maggiore / Trajan's Column / Porta San Sebastiano yielded only **1–2 usable modern photos each**. **Unsplash is the practical source for these** (modern, and needs no credit line, so it's policy-safe), with **owner-supplied photos** the reliable fallback — the owner pasted 3 of the 7 Rome heroes directly. Don't grind PD sources for a subject that plainly has no PD photography; say so early and ask.
  - **Unsplash free tier is 50 searches/hour**, and a full pipeline run burns it fast (`per_page=30` + 2 pages × 5 queries × 2 subjects ≈ the whole budget). Check `x-ratelimit-remaining` before a big sweep; on 403, the window resets hourly. Budget queries across subjects rather than exhausting them on the first one.
- **Gemini:** `?key=<key>` on `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-lite:generateContent`
- Gemini key format: starts with `AQ.` (NOT `AIzaSy` — do not prepend anything)

**Pipeline steps:**
1. **Search** — 5–6 targeted queries per tour, ~3 results each, covering different vantage points (exterior, interior, aerial, detail, night, golden hour, etc.). **Sourcing order under the CC0-only policy:** (a) **Openverse** `license=cc0,pdm` (search the landmark by name); (b) if too thin, **Wikimedia Commons directly** filtered to PD (the building's `Category:` page, no key); (c) **Unsplash** (`orientation=landscape&content_filter=high`) for atmospheric coverage — Unsplash needs no per-image credit so it's policy-safe. Filter to images that can crop to 1200×900 without upscaling (`min(w,h)≥900` and the long side ≥1200). Dedupe by image URL before the verify step.
2. **Verify — TWO INDEPENDENT GEMINI CALLS, never one combined question.** Both must pass.
   - **Gate A — "is this a MODERN COLOUR PHOTOGRAPH?"** Reject engravings, etchings, lithographs, drawings, paintings, book-page scans, historical B&W/sepia prints, antique photographs, maps, plans, museum catalogue reproductions.
   - **Gate B — "is this the required subject?"** with the subject described physically (what the viewer would actually see) **and the look-alikes named explicitly** ("answer NO if this is instead: …").
   - ⚠️ **Why two calls (learned the hard way, Rome extras 2026-07-27):** a single compound prompt ("is this the subject AND a usable photo, not an engraving…") gets answered on subject match only — the model silently drops the second half. That shipped a whole set of **Rijksmuseum 19th-century prints** to the owner as "photos" of Piazza del Quirinale and Santa Maria Maggiore. Owner: *"i need actual photos not scans of old books."*
   - ⚠️ **Naming the distractors is what catches wrong-monument errors.** Without it, Gate B passed the **Column of Marcus Aurelius** as Trajan's Column and **Porta Asinaria** (3 arches) as Porta San Sebastiano (1 arch) — both reached the owner, who spotted the second. With distractors named, both were rejected. For any subject with a famous sibling (columns, city gates, basilicas, obelisks, squares), list the siblings in the prompt.
   - **Mandatory for Openverse — its result titles are unreliable** (generic strings like "Park Av Nov 2025 01", or "Rúa preto da Piazza del Quirinale" = a street *near* the square); never trust Openverse metadata for subject match, always verify the pixels. Typical survival rate through both gates is **~25%** (Rome extras: 375 candidates → 105).
   - **Exclude `rijksmuseum` as an Openverse source** (`excluded_source=rijksmuseum`) and drop any title containing `RP-F` — that single collection is the origin of nearly all the "old book scan" false positives under a PD-only policy.
3. **Label — build the IMAGE PICKER and publish it as an Artifact (owner's preferred way, 2026-10-02: *"i really like the image picker - can we remember that for future sessions"*).** Write the verified candidates as ~1000–1600 px JPEGs plus a `data.json` (schema in the script's docstring), then run `python3 scripts/make-image-picker.py <dir> --city <City> --subtitle "<n> tours · Atlas Studio <CODE>"`. Publish the page it writes with the Artifact tool, passing `files.json` as the `files` map. On the page the owner taps the first photo as the **hero** and further photos as gallery 1, 2, … in tap order. A lightbox shows each photo full size, picks survive a reload, and **Copy** gives one line per tour (`01 massachusetts-state-house: 01-4 hero, 01-1, 01-7`) to paste back. CC BY / BY-SA candidates show as **CREDIT NEEDED**. Boston's 36 rows and 206 photos came to 33 MB in one publish. ⚠️ **Never** a small contact-sheet grid (owner, 2026-06-08: the tiles are too small to judge). Sending images inline in batches through `SendUserFile` remains the fallback for a handful of photos, or if publishing fails.
4. **Owner picks** — Owner pastes the picker's output, or replies e.g. `"U07 hero, U01, U22, U20"`. First = hero; the rest = gallery order. Default target is **1 hero + up to ~5 gallery** (owner can pick fewer/more, mix sources, or say "none, leave as-is" / "keep current hero" / "find more on unsplash").
5. **Process** — Crop selections to final 1200×900 WebP (no label). Name: `{audio-slug}_hero.webp`, `{audio-slug}_2.webp`, etc.
6. **Upload** — Commit to `gh-pages` branch under `images/`. Pull + rebase if non-fast-forward.
7. **Patch Tours.json** — Replace `heroImageURL` + set/update `additionalImageURLs`. Commit + push to session branch.
8. **Verify the bytes, not the filename** — run `python3 scripts/check-image-duplicates.py --maker <CODE>`, or **`--pins`** for a link-pin batch (`--all` covers both and takes ~7 minutes). **This is not optional when staging a city or a batch of pins.** ⚠️ **`--maker <CODE>` is tours only, deliberately** — a pinned creator's handle collides with city codes as a substring (`STO` matches `@urbanstoriesyt`), so scoping a city must not sweep pins in. Two images written back-to-back can silently share content: in the Madrid batch the Thyssen hero was byte-identical to the Reina Sofía hero written 40 seconds earlier, and shipped the wrong building for a month. `validate-tours.swift` cannot see it — the URLs are distinct and all return 200. **⚠️ The same run ALSO reports shared URLs — two entries pointing at ONE file — which is a different bug the byte check is structurally blind to** (one file hashed once is one file, so it never forms a group): the London Natural History Museum tour played Los Angeles' narration for six and a half weeks because both used the bare slug `natural-history-museum`. That half is **catalogue-wide on every invocation and deliberately NOT scoped** (the collision spanned two cities and two makers, so any scope would hide it) and costs nothing — no network. **When an owner-pasted image is the only copy, hash the written file against the decode before committing** (a fresh web-session container has no prior transcripts, so a lost paste is unrecoverable). After a gh-pages push, **confirm the live URL's hash** rather than trusting the push — Pages deploys can be cancelled and serve stale for ~10 min.

9. **🔴 CORRECTING AN IMAGE MEANS A NEW FILENAME — NEVER OVERWRITE BYTES AT A LIVE URL.** Publish the replacement as its own file (`..._hero-2.webp`) and repoint `Tours.json` at it. **A phone that has downloaded a tour reads that tour's photographs off its own disk and never asks the server again** (PR #567), and the offline fallback serves whatever `URLCache` holds for a URL (PR #568) — so bytes swapped underneath an unchanged URL reach neither. Someone who downloaded a tour would keep the wrong photograph until they deleted and re-downloaded it, which nobody would think to do. **A new filename is a new address, so every phone fetches it automatically.** This is exactly how the Thyssen hero was corrected — in place, at the same URL — and that fix would not have reached a downloaded tour. Costs nothing; the old file can stay on gh-pages, orphaned, or be deleted once nothing references it.

**Special cases:**
- Owner says "keep current hero" → leave `heroImageURL` as-is; only add `additionalImageURLs`.
- Owner says "keep current hero in gallery" → put original URL as last entry in `additionalImageURLs`.
- Too few verified images → tell owner, offer to fetch more with different queries, or skip.
- Unsplash rate limit (50 req/hr free tier) → pause, note time to reset, continue other work.
- Openverse rate limit → anonymous is ~5 req/hr (100/day); if hit, authenticate (register → Bearer token, see Sources above) for the Standard tier, or fall back to Unsplash-only for that run.
- Openverse subject too thin (few/no PD matches) → say so, then try Wikimedia Commons directly (the building's `Category:` page) and/or Unsplash, rather than settling for off-subject or BY-SA shots.

**Audio slug** = the filename stem of the tour's `audioURL` (e.g. `audio/empire-state-building.mp3` → `empire-state-building`). Use this as the image filename prefix. Some older slugs use dots or mixed case — match exactly.

**Image URL base:** `https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/images/`

**gh-pages worktree:** `/tmp/ghpages` (already set up; `git pull origin gh-pages --rebase` before push if rejected).

## Current state

🔴 **Run `bash scripts/session-start.sh` first — it prints live state; this file does not have
it.** § READ FIRST above explains why that is not optional.

**🚀 Dozent 1.1.3 is live on the App Store**, released by the owner on **23 September 2026** on
build 176 (**phased release, 7 days**), after 1.1.2 on build 160 (14 September) and 1.1.1 on
build 139 (1 September). 1.1.3 is the release that carries **delta catalogue fetching** (§ Egress).
⚠️ **After every release, `MARKETING_VERSION` must be bumped** in its own PR (a `project.pbxproj`
change, so it waits for the owner's OK) before the next TestFlight upload will be accepted.
**Whether that bump is still owed is perishable. Read the current value from `project.pbxproj`
on `origin/main` and compare it with the released version. Never assume it is owed from this
paragraph.** It said "must now go 1.1.3 → 1.1.4" for days after #1078 had already done it, and on
2026-09-29 a session repeated that to the owner as outstanding work. The owner corrected it. This is the
durable fact; **the live number is not** — the released version is checkable from any session with
no key (§ READ FIRST's table has the one-line `curl`), so re-derive it rather than quoting this
paragraph. ⚠️ **That public lookup lags App Store Connect by hours** — on release day it still
said 1.1.1 while ASC said `READY_FOR_SALE`. `MARKETING_VERSION` was bumped to **1.1.3** the same
day, because a released version's train closes: an upload on it is refused with 90186 `Invalid
Pre-Release Train`. **Bump it again after every release** — re-derive the current value from
`project.pbxproj`, never from this line. ⚠️ The board once said 1.1.1 was still owed for a week after it
shipped; the account is in `archive/STATUS-HISTORY.md` (§ "1.1.1 SHIPPED") and the rule it
produced is in `docs/lessons.md` § 2.

**Where the history went.** Every dated `## Current State` block written between 2026-05-25
(session 8) and 2026-09-07 (session 148) — 34 of them — now lives verbatim in
**`archive/CURRENT-STATE-HISTORY.md`**. Nothing was deleted.

It was moved out on **2026-09-08** because it had reached **1.47 MB: 97.7% of this file, roughly
409,000 tokens injected into every request of every session.** That single fact was producing
three symptoms at once — plan limits burned through in a few turns, `prompt too long` on short
prompts (the history exceeded a 200k context window on its own), and sessions that stopped
auto-compacting (compaction summarises the *conversation*; this file is re-injected fresh
afterwards, so none of it could ever be reclaimed).

**⚠️ Search that archive, never load it whole** — doing so reinstates the problem for the rest of
the session:

```bash
grep -n "Thyssen" archive/CURRENT-STATE-HISTORY.md            # a specific incident
grep -n "^### .*Barcelona" archive/CURRENT-STATE-HISTORY.md   # a city launch
```

Most entries name an `archive/HANDOFF-YYMMDD*.md` carrying the fuller account; 94 distinct
handoffs are cited, and `archive/README.md` indexes 215 of the 221 files in `archive/` —
**re-derive that count, never quote it** (`grep -c '^| ' archive/README.md`), and note the
index carries one row for a handoff that was never committed, marked as such.

**The rules that history taught** are lifted into **`docs/lessons.md`** — verification discipline,
the live-systems-over-documents rule, content and geocoding traps, the image rules, the Supabase
`get_catalog` hazard, shell and gh-pages gotchas, SwiftUI patterns, and how the owner works. Read
it **before a tour or link-pin batch, before touching `get_catalog`, and whenever a check tells
you something surprising.** It is short enough to read in full.

### Key facts
- **2967 tours + 5157 link pins, 947 makers, 3455 tour stops (8612 including one per pin), 620 places** in `Resources/Tours.json` (re-derived 2026-12-22 after the Serra da Estrela launch — Atlas Studio COV, the 89th studio, based in Covilhã, 19 singles; five new cities (Covilhã, Manteigas, Seia, Celorico da Beira, Gouveia), no new country, no new place; before that, re-derived 2026-12-14 after The Unfiltered Route batch 5 — 9 Los Angeles-area singles, 8 in Los Angeles and 1 new city, Inglewood (Mariscos Chente); no new maker, country or place; before that, re-derived 2026-12-14 after The Unfiltered Route batch 4 — 2 Seoul singles (Garak Market, Mapo Jeong Daepo); no new maker, city, country or place; before that, re-derived 2026-12-14 after The Unfiltered Route batch 3 — 7 Hungary singles, 5 in Budapest and 1 new city, Szeged, with 2; no new maker, country or place; before that, re-derived 2026-12-14 after a 20-pin triage batch from 18 Instagram creators — 3 new creators, 4 new cities (Freeport, Hachioji, Seminyak, Santa Cruz on Madeira), no new country, no new place (four place questions left for Edward: Komiyama Shoten, Shun Hing Restaurant, Wells Cathedral, Rievaulx Abbey); before that, re-derived 2026-12-13 after the Da Nang launch — Atlas Studio DAD, the 88th studio, 30 singles; cities, countries and places did not move, because a creator pin already covered Da Nang, and the contributor asked for every tour, Bà Nà, Mỹ Sơn and the Hải Vân Gate included, to be listed as Da Nang; before that, re-derived 2026-12-10 after the Luxembourg launch — Atlas Studio LUX, the 87th studio, 33 singles; two new cities (Esch-sur-Alzette, Moutfort) and one merged away, because a creator pin spelled 'Luxembourg' was folded into 'Luxembourg City'; no new country, no new place (three place questions left for Edward: Philharmonie Luxembourg, Pont Adolphe, Mudam and Mudam Café); before that, re-derived 2026-12-08 after The Unfiltered Route batch 2 — 4 Bronx singles (188 Cuchifritos, Liebman's Deli, Sea Shore on City Island, White Castle on Boston Road); no new maker, city, country or place; before that, re-derived 2026-12-08 after the Seville launch — Atlas Studio SVQ, the 86th studio, 44 singles; cities, countries and places did not move, because creator pins already covered Seville (three place questions left for Edward: Metropol Parasol, Seville Cathedral, Eslava); before that, re-derived 2026-12-07 after a 21-pin triage batch from 21 Instagram creators — 12 new creators, 4 new cities (Best, Yunyang, Anaheim, Tromsø), no new country, no new place (two place questions left for Edward: Botín and Denmark Street); before that, re-derived 2026-12-04 after The Unfiltered Route — a new original-audio creator, 6 New York singles at restaurants Anthony Bourdain visited; no new city, country or place; before that, re-derived 2026-12-03 after a 37-pin triage batch from 3 Instagram creators, 34 of them @scalienn's architecture films, merged on top of Osaka and the 11-pin batch — 2 new creators, 4 new cities (Odawara, Obanazawa, Jingdezhen, Exeter), no new country, no new place (twenty place questions left for Edward); before that, re-derived 2026-12-03 after the Osaka launch, merged on top of the 11-pin batch below — Atlas Studio OSA, the 85th studio, 35 singles; one new city (Kanan, for the Chikatsu Asuka Museum), no new country, no new place (one place question left for Edward: the Tower of the Sun); before that, re-derived 2026-12-03 after an 11-pin triage batch from 10 creators — 3 new creators, 2 new cities (Hiroshima, Zapallar), no new country, no new place (three place questions left for Edward); before that, re-derived 2026-11-30 after a 36-pin triage batch from 23 Instagram creators, merged on top of Girona — 10 new creators, 4 new cities (Hirogawa, Strasbourg, Malibu, Richmond, California), no new country, no new place (twelve place questions left for Edward); before that, re-derived 2026-11-30 after the Girona launch — Atlas Studio GRO, the 84th studio, 34 singles; one new city (Girona), no new country, no new place; before that, re-derived 2026-11-29 after a 42-pin triage batch from 37 creators, mostly architecture — 24 new creators, 6 new cities, 1 new country (Saint Lucia), 10 new places and 5 joins, all approved by Edward, all 0 m; before that, re-derived 2026-11-27 after the Italy regions batch — 16 singles across nine regions: six new studios, the 78th to 83rd — Atlas Studio AOT (Castel Savoia, Gressoney-Saint-Jean), TRS (Aquileia Basilica, the Devil's Bridge at Cividale), PEG (the Bosco di San Francesco in Assisi, the Ponte delle Torri in Spoleto), SUF (the Giganti della Sila), RAN (Theodoric's mausoleum and palace, Sant'Apollinare in Classe, Ravenna) and AOI (the Orto sul Colle dell'Infinito in Recanati, the Rotonda a Mare in Senigallia) — plus Ieranto Bay and Salerno Cathedral for NAP, Castello Tramontano in Matera for BRI, and the Parco degli Acquedotti and Villa Gregoriana in Tivoli for ROM; 11 new cities, no new country, no new place; before that, re-derived 2026-11-27 after the Sardinia batch — Atlas Studio CAG, the 77th studio, 4 singles across Sardinia (Batteria Militare Talmone in Palau, the Idrovora di Sassu in Arborea, Saline Conti Vecchi in Assemini, the Jacques Couëlle villas in Arzachena); 4 new cities, no new country, no new place — the first Atlas content in Sardinia; before that, re-derived 2026-11-27 after the Puglia batch — Atlas Studio BRI, the 76th studio, 5 singles across Puglia (Teatro Margherita and Teatro Petruzzelli in Bari, Troia Cathedral, Cerrate Abbey near Lecce, the Greek Fountain in Gallipoli); 4 new cities (Bari, Lecce, Troia, Gallipoli), no new country, no new place — the first content in Puglia; before that, re-derived 2026-11-27 after the Sicily batch — Atlas Studio PMO, the 75th studio, 6 singles across Sicily (Fontana Pretoria and San Giovanni degli Eremiti in Palermo, Segesta, Catania, Agrigento, Pantelleria); 4 new cities, no new country, no new place; before that, re-derived 2026-11-26 after the Lombardy batch, merged on top of Piedmont — Atlas Studio LOM, the 74th studio, 16 singles across Lombardy, plus 3 Milan-area singles for MIL (Villa Necchi Campiglio, San Siro and Leonardo's Horse, Palazzo Mondadori in Segrate); 15 new cities, no new country, no new place (one place question left for Edward); before that, re-derived 2026-11-26 after the Piedmont batch, merged on top of Liguria — Atlas Studio PIE, the 73rd studio, 5 singles across Piedmont (Manta, Caravino, Magnano, Verbania, Sant'Ambrogio di Torino); 5 new cities, no new country, no new place; before that, re-derived 2026-11-26 after the Liguria batch — Atlas Studio GOA, the 72nd studio, 6 singles along the Ligurian coast (Villa Rezzola, San Fruttuoso, Antica Barberia Giacalone, Casa Carbone, Casa e Collezione Laura, Tellaro); 5 new cities (Genoa, Lerici, Camogli, Lavagna, Ospedaletti), no new country, no new place; before that, re-derived 2026-11-26 after the Tuscany batch, merged on top of Trentino — Atlas Studio SIE, the 71st studio, 3 singles (San Galgano, San Gimignano, Vetriano), plus 2 Florence-area singles for FLR (Villa Gamberaia, Sammezzano); 4 new cities (Chiusdino, Reggello, San Gimignano, Pescaglia), no new country, no new place; before that, re-derived 2026-11-26 after the Trentino batch — Atlas Studio TNO, the 70th studio, 6 singles across Trento, Rovereto and Avio; 3 new cities (Trento, Rovereto, Avio), no new country, no new place; before that, re-derived 2026-11-25 after the Veneto batch — Atlas Studio PDA, the 69th studio, 8 singles across Padua and the Veneto mainland, plus 3 Venice singles for VCE; 6 new cities (Arquà Petrarca, Torreglia, Stra, Bassano del Grappa, Ferrara di Monte Baldo, Seren del Grappa), no new country, no new place (one place question left for Edward); before that, re-derived 2026-11-24 after a 55-pin triage batch from 30 creators — 17 of them @garyhe's McDonald's — 19 new creators, 15 new cities, 1 new country (Guatemala), no new place (place questions left for Edward); before that, re-derived 2026-11-22 after the Venice launch — Atlas Studio VCE, the 68th studio, 31 singles; cities, countries and places did not move, because creator pins already covered Venice and its two island tours (Mazzorbo, Burano) are listed as Venice; before that, re-derived 2026-11-18 after a 32-pin batch from one new TikTok creator, @scenescout_ — Los Angeles-area film and TV filming locations, merged on top of #1194; 12 new cities, no new country, no new place (four same-site place questions left for Edward); before that, re-derived 2026-11-18 after a 69-pin triage batch from 14 creators, 52 of them @pauleldwinglade's architecture films — 9 new creators, 26 new cities, 1 new country (Slovenia), no new place (sixteen place questions left for Edward); before that, re-derived 2026-11-18 after the Florence launch — Atlas Studio FLR, the 67th studio, 34 singles; one new city (Campi Bisenzio, for the Church of the Motorway), no new country, no new place (three place questions left for Edward); before that, re-derived 2026-11-16 after a 38-pin triage batch from 35 creators — 21 new creators, 8 new cities (Yokohama, Nishinomiya, Eccles, Bursa, Gdańsk, Garway, Montreuil, Chenonceaux), no new country, no new place (nine place questions left for the owner); before that, re-derived 2026-11-14 after the Lyon launch — Atlas Studio LYS, the 66th studio, 34 singles; 3 new cities (Villeurbanne, Éveux, Colombier-Saugnieu), no new country, no new place; before that, re-derived 2026-11-13 after the Nice launch — Atlas Studio NCE, the 65th studio, 32 singles; cities, countries and places did not move, because creator pins already covered Nice; before that, re-derived 2026-11-11 after six held posts were pinned on the owner's "ad-like posts are fine" ruling (Vienna Central Cemetery, Ganterie Boon, Marisfrolg HQ, Kakinama, Hoshino Tea Museum, Menya Kanetora), merged on top of the Brasília launch — 6 new creators, 1 new city (Yame), 1 new place (Vienna Central Cemetery); before that, re-derived 2026-11-11 after the Brasília launch — Atlas Studio BSB, the 64th studio, 31 singles; cities, countries and places did not move, because creator pins already covered Brasília; before that, re-derived 2026-11-11 after the owner answered the place backlog, merged on top of the 61-pin random batch and Washington DC: 12 entries joined existing places, 81 new places were created and the held Napoleon's Tomb post was pinned; cities and countries did not move for it; before that, re-derived 2026-11-11 after a 61-pin random triage batch from 46 creators, merged on top of Washington DC — 23 new creators, 8 new cities, no new country; places 515 → 528 (13 new, 6 joins, all approved by the owner, all 0 m); before that, re-derived 2026-11-11 after the Washington DC launch, merged on top of the seven held pins below — Atlas Studio WAS, the 63rd studio, 31 singles + 5 walks (34 stops); cities and countries did not move, because creator pins already covered Washington; places 513 → 515 on the owner's word — National Archives and Old Post Office are new, and the Washington Monument and Union Station tours joined existing places; before that, re-derived 2026-11-11 after the seven held pins from the 2026-10-11 and 10-07 batches were cleared by the owner — Raffles London at The OWO, Beaverbrook, Preserve Life Nutrition Nest, CenTrio Cooling Plant, Museum SAN (joined its place), Evergreen Museum & Library, Hermès Williamsburg; 6 new creators, 2 new cities (Leatherhead, Douglasville), no new country, no new place; before that, re-derived 2026-11-10 after the Kuala Lumpur launch — Atlas Studio KUL, the 62nd studio, 42 singles; cities, countries and places did not move, because creator pins already covered Kuala Lumpur; before that, re-derived 2026-11-09 after one more pin, @laureen's Takayama Shichiten Kasuga — 1 new creator, 1 new city (Kasuga), no new place; before that, re-derived 2026-11-09 after the owner made six Fukuoka sites places — Hilton Sea Hawk, ACROS, Il Palazzo, Coffee Bimi, ALSO MOONSTAR, Meiji Park — no member moved; before that, re-derived 2026-11-09 after a 22-pin Fukuoka/Kyushu triage batch from 19 creators — 17 new creators, 6 new cities (Itoshima, Soeda, Yufuin, Takachiho, Mine, Matsumoto), no new country, no new place; before that, re-derived 2026-11-08 after Ocean & Resort Marizon, a 31st Fukuoka single for FUK — nothing else moved; before that, re-derived 2026-11-08 after the Fukuoka launch — Atlas Studio FUK, the 61st studio, 30 singles; one new city (Dazaifu, for the Kyushu National Museum), no new country, no new place, because creator pins already covered Fukuoka; before that, re-derived 2026-11-07 after a 50-pin triage batch from 38 creators, mostly Fukuoka food — 28 new creators, 9 new cities, no new country, no new place; before that, re-derived 2026-11-05 after the Mexico City launch — Atlas Studio MEX, the 60th studio, 35 singles; cities, countries and places did not move, because creator pins already covered Mexico City; before that, re-derived 2026-11-04 after the Athens launch — Atlas Studio ATH, the 59th studio, 29 singles; one new city (Kallithea, for the Stavros Niarchos Foundation Cultural Center), no new country, no new place, because creator pins already covered Athens; before that, re-derived 2026-11-02 after the Mecca launch — Atlas Studio MAK, the 58th studio, 29 singles; cities, countries and places did not move, because a creator pin already covered Mecca; before that, re-derived 2026-11-01 after the Valencia launch — Atlas Studio VLC, the 57th studio, 30 singles; three new cities (Godella, Bétera, Benimantell), no new country, no new place, because creator pins already covered Valencia; before that, re-derived 2026-10-30 after the Santiago launch — Atlas Studio SCL, the 56th studio, 22 singles; one new city (Santiago) and one new country (Chile), the first Chilean content; no new place; before that, re-derived 2026-10-29 after a 72-pin triage batch, 64 of them @thecinematiccountry's Irish and Scottish castles and country houses, merged on top of Turin and #1163 — 1 new creator, 50 new cities, no new country, no new place; before that, re-derived 2026-10-29 after the Turin launch — Atlas Studio TRN, the 55th studio, 29 singles, merged on top of the 16-pin batch below; one new city (Turin), no new country, no new place; before that, re-derived 2026-10-29 after a 16-pin triage batch, 12 of them @the.rjj.travel's rural Chinese temples, walls and villages, two of those posts exploded into two pins each — 1 new creator, 10 new cities, no new country, no new place; before that, re-derived 2026-10-27 after 2 more @globalfoodquest pins, Rio de Mel and Churrasqueira O Galaró — nothing else moved; before that, re-derived 2026-10-27 after a 37-pin triage batch from 6 Instagram creators — mostly @globalfoodquest's Portuguese restaurants, @urban_garbagebin's post-war architecture and @historianaisha's UK history — 4 new creators, 11 new cities, no new country, no new place; before that, re-derived 2026-10-27 after the Naples launch — Atlas Studio NAP, the 54th studio, 19 singles; cities, countries and places did not move, because creator pins already covered Naples; before that, re-derived 2026-10-27 after the Rotterdam launch — Atlas Studio RTM, the 53rd studio, 28 singles, plus one Amsterdam single for AMS; cities, countries and places did not move, because creator pins already covered Rotterdam; before that, re-derived 2026-10-26 after a 54-pin triage batch, mostly @igobart_'s Seoul history reels — 3 new creators, 2 new cities (Cheonan, Seosan), no new country, no new place; before that, re-derived 2026-10-23 after the Lille launch — Atlas Studio LIL, the 52nd studio, 19 singles; 4 new cities (Lille, Wasquehal, Tourcoing, Croix), no new country, no new place; before that, re-derived 2026-10-22 after a 143-pin triage batch, 136 of them Vienna posts from the new creator @architectphilipp, merged on top of #1153; cities, countries and places did not move; before that, re-derived 2026-10-22 after 8 @liambedfordyt "Behind The Cover" album-cover pins — 3 new cities (Mapledurham, Isleworth, St Neot), no new country, no new place; before that, re-derived 2026-10-22 after the Helsinki launch — Atlas Studio HEL, the 51st studio, 19 singles; cities, countries and places did not move, because creator pins already covered Helsinki; before that, re-derived 2026-10-21 after the Belém launch — Atlas Studio BEL, the 50th studio, 10 singles (Muamba held); one new city (Belém), no new country, no new place; before that, re-derived 2026-10-21 after the Oslo launch — Atlas Studio OSL, the 49th studio, 17 singles; cities, countries and places did not move, because creator pins already covered Oslo; before that, re-derived 2026-10-20 after a 26-pin triage batch from 17 creators, merged on top of Warsaw — 4 new cities (Tårnby, Norton St Philip, Memphis, Carmel), no new country, no new place; before that, re-derived 2026-10-20 after the Warsaw launch — Atlas Studio WAW, the 48th studio, 34 singles; cities, countries and places did not move, because creator pins and SovMod already covered Warsaw; before that, re-derived 2026-10-18 after the Vienna launch — Atlas Studio VIE, the 47th studio, 35 singles; cities, countries and places did not move, because creator pins already covered Vienna; before that, re-derived 2026-10-16 after the Udaipur launch — Atlas Studio UDR, the 46th studio, 23 singles; 2 new cities (Udaipur, Delwara), no new country, no new place; before that, re-derived 2026-10-15 after the Mumbai launch — Atlas Studio BOM, the 45th studio, 28 singles; cities, countries and places did not move, because creator pins already covered Mumbai; before that, re-derived 2026-10-14 after a 52-pin triage batch from 23 creators, merged on top of Hanoi — 6 new cities (Jiménez de Jamuz, Gruyères, Rievaulx, Sagaponack, St Julian's, Oaxaca), no new country, no new place; before that, re-derived 2026-10-14 after the Hanoi launch — Atlas Studio HAN, the 44th studio, 28 singles, merged on top of Nairobi; cities and countries did not move for it, because a creator pin already covered Hanoi; before that, re-derived 2026-10-14 after the Nairobi launch — Atlas Studio NBO, the 43rd studio, 13 singles; one new city (Kiambu), no new country, because a creator pin already covered Nairobi and Kenya; no new place; before that, re-derived 2026-10-13 after Les Espaces d'Abraxas, a ninth Grands Ensembles tour — no new city, country or place; before that, re-derived 2026-10-13 after Grands Ensembles 🏢 — 8 original single-stop audio tours of post-war Paris housing estates from a new creator, 3 new cities (Drancy, Grigny, Montigny-le-Bretonneux), no new country, no new place; before that, re-derived 2026-10-11 after a 67-pin random triage batch from 50 creators — 17 new cities, no new country, 10 new places; before that, re-derived 2026-10-10 after SovMod batch 2 — 53 more SovMod singles plus Atlas Studio TAO, the 42nd studio, with one Qingdao single; 22 new cities and 2 new countries, Armenia and Cuba; before that, re-derived 2026-10-07 after the Philadelphia launch — Atlas Studio PHL, the 41st studio, 30 singles + 5 walks; cities, countries and places did not move, because creator pins already covered Philadelphia and its Eastern State tour joined the existing place; before that, re-derived 2026-10-07 after the 88-pin triage batch (#1128: mostly @hungrywolfgrams restaurants in Melbourne, KL, Bangkok and Seoul), merged on top of #1127 — 10 new cities, no new country; before that, re-derived 2026-10-07 after a 25-pin triage batch from 10 creators, merged on top of Auckland — 10 new cities, no new country; before that, re-derived 2026-10-07 after the Auckland launch — Atlas Studio AKL, the 40th studio, 20 singles; cities and countries did not move, because creator pins already covered Auckland; before that, re-derived 2026-10-03 after the SovMod launch — 72 original single-stop audio tours from a new creator, 43 new cities and 8 new countries (Belarus, Bulgaria, Georgia, Kosovo, Moldova, Montenegro, North Macedonia, Ukraine); before that, re-derived 2026-10-02 after the 33-pin triage batch from 18 creators — 5 new cities (Teshima, Liège, Abydos, Ubud, Giverny), no new country; before that, on `main` after the place-backlog sweep (#1118: 19 new places, 4 joins, The Social Hub Glasgow dropped) and, before that, the Boston launch (#1115) — Atlas Studio BOS, the 39th studio, 30 singles + 5 walks; cities did not move for it, because creator pins already covered Boston and Cambridge; before that, after #1072's 12 pins (open since 22 Sep, unblocked by adding its missing spine lookups) and, before that, a 114-pin batch from 98 creators, one of which replaced a cross-posted Instagram duplicate — 27 new cities, no new country, and 21 new places; before that, a 54-pin batch from seven creators — 22 new cities and the first in Cambodia; before that, the five Miami walks — 32 stops; before that, the Miami launch — Atlas Studio MIA, 30 singles; cities and countries did not move, because creator pins already covered Miami and Miami Beach; **1269 cities, 107 countries** (one fewer of each since 'Czechia' was folded into 'Czech Republic', which had counted Prague twice), counted as distinct city + country pairs). 🔴 **The link pins are NOT in the `tours` array — they are a sibling top-level `linkPins` array**, because one unknown `kind` inside `tours` fails the whole catalog decode on every build shipped before `TourKind.link` (see `TRAVEL GUIDED TOUR/Data/ToursData.swift`). The app merges them back at decode, so everything downstream still sees one list. **89 of the makers are Atlas studios, three are original-audio creators — **SovMod** 🗿 (socialist-era architecture), **Grands Ensembles** 🏢 (post-war French housing estates) and **The Unfiltered Route** 🧭 (places Anthony Bourdain visited), none of them a studio or a pinned creator — and the other 855 are pinned creators (616 Instagram, 227 TikTok, 12 YouTube) — pinned creators now outnumber the studios more than eleven to one, and Instagram has overtaken TikTok as the largest platform.** ⚠️ This line has gone stale FORTY-FOUR times already, and **three parallel sessions invalidated it on the same afternoon** — it has been rewritten inside a single session more than once because `main` moved under it every time, and not one session's own number has survived its merge — #733 invalidated it AGAIN during the very merge that was correcting it, while that branch sat open, and **#738 did it a fifteenth time while session 144’s own PR sat open with green CI, so it went stale inside the very merge that was correcting it — then #737 and #739 did it a sixteenth, invalidating session 145’s own number while ITS PR sat open, #742 did it a seventeenth while session 147’s batch was being validated, and #743 did it an eighteenth while session 148’s heroes were mid-upload, and **#758 did it a NINETEENTH inside its own merge — it landed 83 pins and left this line reading 1,343; a later session simply counted and got 1,426 — and a TWENTIETH time when #769 made Trinity Church, Madison Square Garden and Penn Station places and left this line reading 137 against a real 140 — and a TWENTY-FIRST time: this line read 1,551 pins while the catalogue held 1,588 — and a TWENTY-SECOND time, when it read 1,588 / 353 against a real 1,635 / 354 before session 155's own batch had added anything, because #784 and #787 both landed between the last correction and that session's start**. Session 156's own #790 (21 pins) landed cleanly on top of #789 with nothing else merging mid-flight — and #801 moved the **places** figure from 141 to **181** in one merge, the largest single jump it has taken; ⚠️ #802 landed between that branch's CI going green and its merge, so `main` moved under it once more — and a TWENTY-THIRD time, hours later: this line had just been corrected to 1,773 / 380 against the base carrying `ddba8ba` when #811's six pins merged and made it stale again, and `places` moved 250 → 266 in the same window — then a TWENTY-FOURTH, inside the very PR correcting the twenty-third: #814 and #815 landed while that docs branch waited on an 18-minute simulator build, taking 1,779 / 381 to 1,794 / 384 before it could merge, which is the whole argument for never quoting this line — and a TWENTY-FIFTH on 2026-09-12, when #834's 16 pins landed after the previous correction and left this line reading 1,870 / 387 / 499 against a real 1,886 / 388 / 501 — and a TWENTY-SIXTH the next day, when #867's 52 pins and #870's coordinate fix left it reading 1,886 / 388 / 501 against a real 2,043 / 389 / 532, **and the countries figure moved too, 64 → 67, which this line's own history shows it almost never does** — — and a TWENTY-SEVENTH on 2026-09-15, in the quietest way yet: #896's 20 Tokyo/Hakone pins and three place PRs (#901, #903, #905) landed in the hours after the previous correction, leaving this line reading 2,195 / 302 / 544 against a real 2,215 / 305 / 545 — **and the STUDIO count moved for the first time in this chain, 34 → 35, because Atlanta (#900) opened the 35th bureau; a session that corrected only the tour and pin figures would have left that one wrong.** — and a TWENTY-EIGHTH on 2026-09-15, the same day as the twenty-seventh: #910's 103 pins landed while a coordinate-precision pass was mid-flight, leaving this line reading 2,215 / 425 against a real 2,318 / 429 — **and CITIES moved 545 → 579 in that one merge, 34 of them, on the figure this line's own history calls the one that almost never moves**; a session correcting only tours and pins would have left the largest error of the three behind — and a TWENTY-NINTH on 2026-09-16, the plainest case yet: this line read 2,318 / 429 / 305 against a real 2,474 / 469 / 323 **before this session's own batch had added anything**, because #938, #940 and #941 all landed in the hours after the previous correction — the figure was wrong on every one of the three counts the moment it was written — **and then a THIRTIETH, inside this very PR: #943's 65 pins merged to `main` while #946's own CI was queuing, so the corrected 2,474 / 600 was stale before a single check had reported and had to be re-derived a second time, on the merge commit, to 2,539 / 606** — — and a THIRTY-FIRST on 2026-09-16, the largest single-day drift yet: **2,539 → 2,799 pins, 324 → 344 places, 604 → 619 cities and 469 → 472 makers**, from #959/#961's 260 food pins landing in an afternoon. — and a **THIRTY-SECOND on 2026-09-17, the largest COUNTRIES move this line has ever recorded**: it read 2,799 pins / 344 places / 619 cities / **69 countries** against a real 2,984 / 351 / 685 / **88**. Nineteen countries and sixty-six cities in a day, on the two figures this line's own history keeps calling the ones that almost never move — and the pinned-creator split moved with them (434 → 437, Instagram 273 → 276). **A session correcting only tours, pins and places would have left four of the six figures wrong.** 🔴 **And the COUNTER had fallen THREE behind the corrections it counts** — it still read TWENTY-SEVEN while #918 called itself the 28th and a 29th was made in a PR that then sat unmerged for a day, so the tally undercounted every time someone fixed the numbers without fixing the sentence. **The tally is part of the line; move it in the same edit.** — — and a THIRTY-THIRD on 2026-09-18, the first time PLACES was the figure that moved most: **351 → 388, thirty-seven of them**, because #993/#995 began minting places automatically from a shared Wikidata id rather than one at a time by hand. Pins went 2,984 → 3,083, cities 685 → 704, countries 88 → 89. — **a THIRTY-FOURTH on 2026-09-20, and the plainest demonstration yet that the line cannot be maintained by hand: it read 3,083 pins / 388 places / 704 cities / 89 countries while `origin/main` ALREADY held 3,226 / 390 / 707 / 90 before this session's batch added anything — every one of the four already wrong, from merges in the intervening days. This session's 54 pins then took it to 3,280 / 724 / 91, and MAKERS moved 473 → 514, forty-one of them, the largest single move that figure has taken. 🔴 A session correcting only tours and pins would have left four of the six figures wrong, again.** — and a **THIRTY-FIFTH on 2026-09-20, hours after the thirty-fourth, in a NEW way: the session that corrected the line then invalidated it TWICE MORE ITSELF.** #1017 set it to 3,280 / 390; that same session's #1022 and #1024 took places 390 → 398 and it did not go back. Every previous staling in this chain was another session moving `main` underneath; this one was the author's own later merges. 🔴 **The rule 'a live count moved → re-derive' applies to your OWN subsequent PRs, not just to other people's.** Five of seven figures were wrong when re-derived (pins 3,280 → 3,293 with #1025 landing too, makers 514 → 515, places 390 → 398, cities 724 → 731, creators 479 → 480); only tours and countries held. — and a **THIRTY-SIXTH on 2026-09-21**, the quietest kind: an overnight run's own #1023 took places 398 → 408 and another session's pins 3,293 → 3,294 while this line sat unchanged. Only two of seven figures moved, which is exactly when a session is most tempted to skip the re-derivation and quote the rest. — and a **THIRTY-SEVENTH on 2026-09-21**, hours after the thirty-sixth and in the way this chain keeps proving is the normal one, not the exception: the line read 3,294 pins / 515 makers / 731 cities / 91 countries against a real 3,348 / 520 / 743 / 92 **before this session had added a single entry** — five of seven figures wrong from other sessions' merges alone, including Instagram 304 → 309. Only tours and places held. 🔴 **A figure that had only ever moved a few at a time now moves in batches, because the thing that produces it stopped being a person.** — and a **THIRTY-EIGHTH on 2026-09-21, the sharpest demonstration in the whole chain: it went stale inside the very hour a session wrote "re-derived and UNCHANGED" in a commit message.** That claim was TRUE when made — nothing had merged in between — and #1040's 60 pins landed minutes later, while that session's own docs PR was still in CI. Pins 3,348 → 3,408, makers 520 → 526, cities 743 → 752, countries 92 → 93, Instagram 309 → 314: **five of seven figures, from one merge.** 🔴 **Verifying the line is not the same as the line staying verified, and the window between the two is minutes.** Re-derive at the moment you write, and expect it to be wrong again by the time anyone reads it — which is the whole reason this line says to re-derive rather than quote. — and a **THIRTY-NINTH on 2026-09-21**, which is the thirty-eighth's own lesson arriving by return of post: that entry was written to say the window between verifying the line and the line going stale is *minutes*, and it was itself stale by the time the PR carrying it merged. Pins 3,408 → 3,540 and cities 752 → 768, from #1045's 64 pins and the merges around it; tours, makers, places, countries and the Instagram split all held. 🔴 **And the TALLY had fallen SIX behind again** — the sentence still read THIRTY-THREE while the chain below it had reached thirty-eight, the same drift this line recorded at the thirty-second and then repeated. **The tally is part of the line; move it in the same edit.** — and a **FORTIETH on 2026-09-22**, which arrived with a matching lesson about a DIFFERENT number going stale the same way. Pins 3,540 → 3,657 and cities 768 → 774 from #1054's 88 pub-crawl pins and #1056's 29, with makers 526 → 527 and TikTok 165 → 166; tours, places, countries and the Instagram split held. 🔴 **The same re-derivation caught a live regression** — captions cut at 140 characters had been driven down to 24 the day before and were back to **111**, because #1054 was built on a branch taken BEFORE `make-link-pin.py` stopped truncating and carried the old code into `main`. Every check was green and the validator clean; it surfaced only because this line was being re-derived by hand. **Re-deriving a count is not bookkeeping — it is the only check some defects meet.** — and a **FORTY-FIRST on 2026-09-22**, which is the thirty-fifth's lesson repeating with nobody else involved: the line read **408 places** while `origin/main` ALREADY held **416**, because #1058 minted eight and did not move the figure it had just invalidated. 🔴 **Every other count held** — tours, pins, makers, stops, cities and countries were all still right — **which is exactly when a session skips the re-derivation and quotes the rest**, and the one figure that had moved was the one this session's own previous PR moved. The pinned-creator split was a second, quieter miss in the same sentence (491 / 165 TikTok against a real 492 / 166), stale from a merge nobody had reconciled. **A PR that changes a counted thing owes this line an edit in that same PR, and 'only one number moved' is the weakest possible reason to trust the others.** — **re-derive it, never quote it** — `grep -c '"displayName": "TikTok \|"displayName": "YouTube \|"displayName": "Instagram '` against the catalogue is the whole check. (101 Atlas Studio NYC + 100 Atlas Studio LDN + 71 Atlas Studio KYO + **68 Atlas Studio BCN** + **51 Atlas Studio MIL** + 66 Atlas Studio LIS + 63 Atlas Studio TYO + 57 Atlas Studio BKK + 54 Atlas Studio OPO + 52 Atlas Studio HKG + 50 Atlas Studio PAR + 46 Atlas Studio RIO + **45 Atlas Studio STO** + **40 Atlas Studio CPH** + 43 Atlas Studio CNX + 43 Atlas Studio SEL + 43 Atlas Studio SGN + 42 Atlas Studio LAX + 42 Atlas Studio SAO + 42 Atlas Studio YYZ + 39 Atlas Studio AMS + 39 Atlas Studio ROM + 36 Atlas Studio BER + 36 Atlas Studio BUE + 35 Atlas Studio MEL + 35 Atlas Studio SFO + 34 Atlas Studio MAD + **30 Atlas Studio CPT** + 30 Atlas Studio ORD + **30 Atlas Studio ATL** + 29 Atlas Studio SYD + 29 Atlas Studio YUL + 26 Atlas Studio DXB + 26 Atlas Studio RAK + **51 Atlas Studio IST** + 15 Atlas Studio NAO + **35 Atlas Studio MIA** + **35 Atlas Studio BOS** + **20 Atlas Studio AKL** + **35 Atlas Studio PHL** + **1 Atlas Studio TAO** + **13 Atlas Studio NBO** + **28 Atlas Studio HAN** + **28 Atlas Studio BOM** + **23 Atlas Studio UDR** + **35 Atlas Studio VIE** + **34 Atlas Studio WAW** + **17 Atlas Studio OSL** + **10 Atlas Studio BEL** + **19 Atlas Studio HEL** + **19 Atlas Studio LIL** + **28 Atlas Studio RTM** + **21 Atlas Studio NAP** + **29 Atlas Studio TRN** + **22 Atlas Studio SCL** + **30 Atlas Studio VLC** + **29 Atlas Studio MAK** + **29 Atlas Studio ATH** + **35 Atlas Studio MEX** + **31 Atlas Studio FUK** + **42 Atlas Studio KUL** + **36 Atlas Studio WAS** + **31 Atlas Studio BSB** + **32 Atlas Studio NCE** + **34 Atlas Studio LYS** + **36 Atlas Studio FLR** + **34 Atlas Studio VCE** + **8 Atlas Studio PDA** + **6 Atlas Studio TNO** + **3 Atlas Studio SIE** + **6 Atlas Studio GOA** + **5 Atlas Studio PIE** + **16 Atlas Studio LOM** + **6 Atlas Studio PMO** + **6 Atlas Studio BRI** + **4 Atlas Studio CAG** + **1 Atlas Studio AOT** + **2 Atlas Studio TRS** + **2 Atlas Studio PEG** + **1 Atlas Studio SUF** + **3 Atlas Studio RAN** + **2 Atlas Studio AOI** + **34 Atlas Studio GRO** + **35 Atlas Studio OSA** + **44 Atlas Studio SVQ** + **33 Atlas Studio LUX** + **30 Atlas Studio DAD** + **19 Atlas Studio COV**); audio on `gh-pages` at `https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/audio/<file>.mp3`. **The catalog is remote-loaded** via `RemoteCatalogLoader`: since **PR #255 (2026-06-27)** the primary source is the **Supabase `get_catalog` RPC** (project "Dozent"), with `https://ehky2882.github.io/TRAVEL-GUIDED-TOUR/Tours.json` as a fallback mirror, then the on-disk cache, then the bundled offline seed. `.github/workflows/publish-catalog.yml` still auto-publishes the gh-pages mirror on every content merge to `main`; **but Supabase is now primary, so content changes must also reach the DB (rerun `backend/seed_from_toursjson.py`)** or the mirror could be newer than the live source. (Shipped in **TestFlight 1.0 (50)**, live 2026-06-27.)
- **2873 single-stop + 94 multi-stop** — all geofenced. **Serra da Estrela (COV) added 19 singles, no walks**; **The Unfiltered Route batch 5 added 9 Los Angeles-area singles, no walks**; **The Unfiltered Route batch 4 added 2 Seoul singles, no walks**; **The Unfiltered Route batch 3 added 7 Hungary singles, no walks**; **Da Nang (DAD) added 30 singles, no walks**; **Luxembourg (LUX) added 33 singles, no walks**; **The Unfiltered Route batch 2 added 4 Bronx singles, no walks**; **Seville (SVQ) added 44 singles, no walks**; **The Unfiltered Route added 6 singles, no walks**; **Osaka (OSA) added 35 singles, no walks**; **Girona (GRO) added 34 singles, no walks**; **The Italy regions batch added 16 singles — 11 for six new studios (AOT, TRS, PEG, SUF, RAN, AOI), 2 for NAP, 1 for BRI, 2 for ROM — no walks**; **Sardinia (CAG) added 4 singles, no walks**; **Puglia (BRI) added 5 singles, no walks**; **Sicily (PMO) added 6 singles, no walks**; **The Lombardy batch added 16 singles for Atlas Studio LOM and 3 for MIL, no walks**; **Piedmont (PIE) added 5 singles, no walks**; **The Liguria batch added 6 singles for Atlas Studio GOA, no walks**; **The Tuscany batch added 3 singles for Atlas Studio SIE and 2 for FLR, no walks**; **Trentino (TNO) added 6 singles, no walks**; **The Veneto batch added 8 singles for Padua (PDA) and 3 more for Venice (VCE), no walks**; **Venice (VCE) added 31 singles, no walks**; **Florence (FLR) added 34 singles, no walks**; **Lyon (LYS) added 34 singles, no walks**; **Nice (NCE) added 32 singles, no walks**; **Brasília (BSB) added 31 singles, no walks**; **Washington DC (WAS) added 31 singles + 5 walks**; **Kuala Lumpur (KUL) added 42 singles, no walks**; **Fukuoka (FUK) added 31 singles, no walks**; **Mexico City (MEX) added 35 singles, no walks**; **Athens (ATH) added 29 singles, no walks**; **Mecca (MAK) added 29 singles, no walks**; **Valencia (VLC) added 30 singles, no walks**; **Santiago (SCL) added 22 singles, no walks**; **Turin (TRN) added 29 singles, no walks**; **Naples (NAP) added 19 singles, no walks**; **Rotterdam (RTM) added 28 singles, no walks, and Amsterdam (AMS) 1**; **Lille (LIL) added 19 singles, no walks**; **Helsinki (HEL) added 19 singles, no walks**; **Belém (BEL) added 10 singles, no walks**; **Oslo (OSL) added 17 singles, no walks**; **Warsaw (WAW) added 34 singles, no walks**; **Vienna (VIE) added 35 singles, no walks**; **Udaipur (UDR) added 23 singles, no walks**; **Mumbai (BOM) added 28 singles, no walks**; **Hanoi (HAN) added 28 singles, no walks**; **Nairobi (NBO) added 13 singles, no walks**; **Grands Ensembles added 9 singles, no walks**; **SovMod batch 2 added 53 singles and Qingdao (TAO) 1, no walks**; **Philadelphia added 30 singles + 5 walks**; **Auckland added 20 singles, no walks**; **SovMod added 72 singles, no walks**; **Boston added 30 singles + 5 walks**; **Miami added 30 singles + 5 walks**; **Glasgow added 49 singles + 1 walk (University of Glasgow, 3 stops)**; Istanbul added 50 singles + 1 walk (Galataport, 4 stops); Atlanta added 30 singles with no walks; Copenhagen added 40 singles with no walks; Rio launched as 46 singles with no walks; São Paulo added 41 singles + 1 walk; Berlin added 31 singles + 5 walks; Marrakech added 26 singles with no walks; Buenos Aires added 34 singles + 2 walks; Chicago added 25 singles + 5 walks; Melbourne added 34 singles + 1 walk; Sydney added 29 singles with no walks; Cape Town added 30 singles with no walks; Barcelona added 66 singles + 2 walks; Milan added 47 singles + 1 walk; **Stockholm added 42 singles + 3 walks**. Multi-stop walks by maker: **Washington DC 5**, **Philadelphia 5**, **Boston 5**, **Miami 5**, London 5, Paris 5, Amsterdam 5, Rome 5, Berlin 5, Chicago 5, San Francisco 4, Toronto 4, Los Angeles 4, Madrid 4, Montreal 4, Dubai 4, Seoul 3, **Stockholm 3**, NYC 2, Naoshima 2, Buenos Aires 2, **Barcelona 2**, Bangkok 1, São Paulo 1, Melbourne 1, **Milan 1**, **Istanbul 1**. The 4 originally-named NYC/London walks ("American Museum of Natural History: Four Facades" (5 stops, NYC), "Fifth Avenue Walk" (6 stops, NYC), "After the Fire: Wren's City" (6 stops, London), "Albertopolis" (6 stops, London)) are still the reference multi-stop test cases; AMNH unblocks M-qa items 6 + 7.
- **Bilingual titles (`English | native script`) on both tour + stop across the Asian bureaus:** Tokyo (TYO), Kyoto (KYO), Naoshima (NAO) — `日本語`; Hong Kong (HKG) — `中文`; Seoul (SEL) — `한국어`; Bangkok (BKK) — `ไทย`; Ho Chi Minh City (SGN) — `Tiếng Việt` (where a Vietnamese name exists; proper-noun venues carry a single name); and Marrakech (RAK) — `العربية` (18 of 26; same proper-noun rule); and Vienna (VIE), the first European bureau to do it — German, on the 8 of 35 where the English and German names differ (venues and names used as-is keep one); and Warsaw (WAW) — Polish, on the 23 of 34 where the names differ, same rule; and Oslo (OSL) — Norwegian, on the 6 of 17 where the names differ, same rule; and Belém (BEL) — Portuguese, on the 5 of 10 where the names differ, same rule; and Helsinki (HEL) — Finnish, on the 6 of 19 where the names differ, same rule; and Lille (LIL) — French, on the 5 of 19 where the names differ, same rule; and Rotterdam (RTM) — Dutch, on the 6 of 28 where the names differ, same rule; and Naples (NAP) — Italian, on the 3 of 19 where the names differ, same rule; and Turin (TRN) — Italian, on the 7 of 29 where the names differ, same rule; and Santiago (SCL) — Spanish, on the 5 of 22 where the names differ, same rule; and Valencia (VLC) — **Valencian**, not Spanish, on the 9 of 30 where the names differ, same rule; and Mecca (MAK) — `العربية`, on 24 of 29 (brand-name hotels and one café keep one name); and Athens (ATH) — `Ελληνικά`, on 16 of 29 (brand-name hotels, bars and shops keep one name); and Mexico City (MEX) — Spanish, on the 8 of 35 where the English and Spanish names differ (venues, brands and names used as-is in English keep one); and Fukuoka (FUK) — `日本語`, on 28 of 31 (manu coffee, REC COFFEE and B·B·B POTTERS keep their brand names); and Kuala Lumpur (KUL) — a deliberate **mix**, on the contributor's choice: Bahasa Malaysia on 13 national and civic sites, simplified Chinese on 6 Chinese-community sites; the other 23 (brand names, bars, cafés, names used as-is) keep one name; and Brasília (BSB) — Portuguese, on the 20 of 31 where the English and Portuguese names differ (venues, brands and names used as-is keep one); and Nice (NCE) — French, on the 7 of 32 where the names differ, same rule; and Lyon (LYS) — French, on the 13 of 34 where the names differ, same rule; and Florence (FLR) — Italian, on the 13 of 34 where the names differ, same rule; and Venice (VCE) — Italian, on the 13 of 34 where the names differ, same rule; and Padua (PDA) — Italian, on the 3 of 8 where the names differ, same rule; and Trento (TNO) — Italian, on the 4 of 6 where the names differ, same rule; and Siena (SIE) — Italian, on all 3; and Genoa (GOA) — Italian, on the 2 of 6 where the names differ, same rule; and Piedmont (PIE) — Italian, on all 5; and Lombardy (LOM) — Italian, on the 9 of 16 where the names differ, same rule, and the 3 new MIL tours on the same rule (San Siro bilingual); and Sicily (PMO) — Italian, on the 4 of 6 where the names differ, same rule; and Puglia (BRI) — Italian, on the 3 of 5 where the names differ, same rule; and Sardinia (CAG) — Italian, on all 4; and the Italy regions batch (AOT, TRS, PEG, SUF, RAN, AOI and its NAP, BRI and ROM tours) — Italian, on the 14 of 16 where the names differ (Rotonda a Mare and Villa Gregoriana keep one); the two new FLR tours follow FLR's rule (Sammezzano bilingual, Villa Gamberaia one name); and Girona (GRO) — **Catalan**, not Spanish, on the 19 of 34 where the names differ, same rule; and Seville (SVQ) — Spanish, on the 22 of 44 where the names differ (venues, brands, streets and names used as-is keep one); and Osaka (OSA) — `日本語`, on 27 of 35 (HAJIME, Bar Nayuta, LiLo Coffee Roasters, TRUCK, graf studio, VS., and the two hotels that write their names in Latin letters keep one name); and Luxembourg (LUX) — French, on the 12 of 33 where the English and French names differ (venues, brands and names used as-is keep one); and Da Nang (DAD) — Vietnamese, on the 17 of 30 where the English and Vietnamese names differ (restaurants, cafés, hotels and brands keep one name); and Serra da Estrela (COV) — Portuguese, on the 10 of 19 where the names differ, same rule.
- **All tours have `heroImageURL`.** NYC tours use CC-licensed Wikimedia Commons 1280px thumbs; Porto/Lisbon/Braga tours use owner-supplied webps on `gh-pages` at 1200×900. Tours that received a gallery this session have an `additionalImageURLs` array of webps under the same slug — see catalog for the full list. Tours may also carry an optional **`videoURLs: [String]?`** (`.mp4` on gh-pages under `videos/`) — **videos LEAD the carousel** (owner decision 2026-07-26), so a tour with one opens on it and the still hero becomes page two. **`backend/add_video_urls.sql` HAS been applied** — verified against the live `get_catalog` on 2026-08-23, which emits the key on every tour; no SQL is owed, and `seed_from_toursjson.py` carries `video_urls` so a content merge cannot wipe it. Each video is openable **fullscreen** (session 107), and a tour also carries **`videoRole: TourVideoRole?`** — `gallery` (the default: b-roll beside the photographs) or **`narration`** (the clip **is** the tour, so its play bar and picture scrub together). ⚠️ **A `narration` tour may carry exactly ONE video**, validator-enforced. **Two tours carry video:** `via-57-west` (**`narration`**, 1080×1920 vertical with audio — a generated stand-in, replace when real footage exists) and `shinsegae-media-facade` (**`gallery`**, two clips: a 1200×900 silent one, plus `landscape-test.mp4`, **a 1920×1080 test card rather than real content**, added so rotation has something to run against — one-line revert). ⚠️ **`video_role` must reach Supabase to have any effect** — `seed_from_toursjson.py` carries it and `backend/add_video_role.sql` has been applied and verified live, but a catalogue edit alone is never enough. ⚠️ An earlier Key-facts note said no tour carried video; that was already false when written.
- **Every tour carries `city` AND `country`** (`country` added session 99 — **704 cities, 89 countries**, re-derived 2026-09-17 on `main` + #988 — ⚠️ cities went DOWN by two, which this line has never done before: `Sao Paulo`/`São Paulo` and `Zurich`/`Zürich` were the same city spelled two ways and were merged, so an accent-folded duplicate check belongs in any batch that authors a city name — a TWENTY-EIGHTH staling: this line read 579 / 68 against a real 600 / 69 before this session's batch landed, **and the countries figure moved for the third time in four days**, on the figure this line's own history keeps calling the one that almost never moves; before that #910's 103 pins added 34 cities in a single merge; a TWENTY-SEVENTH staling: this line read 532 / 67 while a 33-pin batch took it to 542 / 68 in a single merge, **and the countries figure moved again — twice in two days, on a figure this line's own history says almost never moves**; the figures this line carried before that read 532 / 67, re-derived 2026-09-13 on `808af766`; the figures this line carried before that read 501 / 64; the figures this line carried before that read 466 / 64 and were **35 cities stale** across tours and link pins together — before that 447 / 63 — the figures this line carried before that read 442 / 63 — the figures this line carried before that read 427 / 63 — the figures this line carried before that read 414 / 61; the figures this line carried before that read 404 / 59 — stale within hours, because #758 added 83 pins without touching them — and before that 389 / 58 — session 147's batch alone added **eleven countries**, the largest single expansion — and before that 359 / 47, the figures this line carried before that read 274 / 41, then 250 / 40, then 203 / 37 — and the 250 was already stale against `main`'s 259 when it was written, so **re-derive rather than quoting it** — `docs/app-store-screenshots.md` § Scale figures has the one-liner). `country` is denormalised onto the tour exactly as `city` is, so it travels with the content and updates over the air; **a new city batch must author it** or that tour drops out of the Settings → About count. `Tour.country` is optional so the bundled seed, the gh-pages mirror and maker-authored tours all keep decoding. Its column + `get_catalog` key are live (`backend/add_country.sql`, applied 2026-08-19).
- **Tours AND link pins carry `relatedTourIds` — the "More like this" section** (up to 8 neighbour ids; 3,482 of 3,900 entries have at least one — re-derive, never quote). **Pins take part in both directions and may name other pins**, on the owner's decision of 2026-09-15; #915 had excluded them on an unmeasured guess about transcripts that turned out to be wrong (`docs/lessons.md`). 🔴 **A pin takes NO cross-city fill — a tour does.** 978 pins sit in a city with no Atlas tours, and filling their slots from elsewhere offers someone in Prague a walk in Vienna; `validate-tours.swift` enforces this and it is the only mechanical guard on it. ⚠️ **Letting pins in costs +291 KB gzip-1 on a payload that has drawn two egress overage notices** — measured on the live body, not estimated; see § Egress. Generated **offline** by `scripts/build-embeddings.py --write-related` from sentence embeddings and shipped in the catalogue, so **the phone runs no model**. ✅ **The re-run is AUTOMATIC since 2026-09-15** — the `rebuild-related` job in `.github/workflows/publish-catalog.yml` regenerates on every content merge, validates, and commits to `main` with `[skip ci]` before the mirror and the Supabase seed run, so a new city ships WITH its suggestions. Do not run it by hand after a city launch; do still **re-check the 0.45 floor with `--related-of`** rather than assuming it still separates good matches from filler. ⚠️ **The vectors are deliberately NOT cached** — a stale cache would keep a wrong neighbour list with no error and no red build, and the compute is free; only the model download is cached. ✅ **What IS cheap is knowing whether a rebuild is owed at all:** `scripts/related-text.digest` is a sha256 of exactly what the model reads, and the job skips in under a second when it matches. **Most content merges change no embedded text** — #930 moved 34 entries' coordinates across 170 changed lines and the digest did not move one bit, because `tour_text` never reads a coordinate or an image URL. 🔴 **The digest is committed in the SAME commit as the catalogue and advances only after a rebuild that actually succeeded**, which is what makes it self-correcting where a per-entry cache would not be. 🔴 Similarity is **mean-to-mean, deliberately not `tour_scores`' best-chunk blend** — see `docs/lessons.md`. **`createdAt` is served from a NEW nullable `authored_on` column, never from `created_at`** (an audit column holding seed time; serving it would rank four sort controls by seed order while looking fixed). ⚠️ **`backend/add_related_tours.sql` ends with `refresh_catalog_snapshot()` and that line is load-bearing** — `get_catalog()` serves a pre-built snapshot, so the migration patched the builder correctly, printed "Success. No rows returned." and changed nothing a phone could see for 25 minutes (`docs/lessons.md`). ⚠️ **It must also be applied BEFORE a content merge** — the seed writes both columns under `ON_ERROR_STOP=1`, so without them every catalogue publish aborts. ⚠️ **36 tours have no `createdAt` and were deliberately not invented**: 35 are the whole of Atlas Studio SFO, and this checkout is a shallow clone whose history stops at 2026-08-17, so the dates are not recoverable here. They sort last, as `Tour.createdAt`'s optionality promises.
- `MiniPlayerBar` above tab bar at all times: marquee titles, skip-forward-10s, progress ring, idle welcome message
- `MarqueeText.swift` in `Components/` — scrolls overflow text continuously
- AppIcon is placeholder (green sphere); AccentColor: **dark gold (brass) `#8B7535` — owner-confirmed brand color (2026-07-04)**, same value in light + dark deliberately; terracotta is fully removed
- Theme tokens in `Theme/Atlas*.swift` are placeholder values pending design pass (color is now decided; type/spacing still placeholder)
- `UIBackgroundModes=audio` now in explicit `Info.plist` (not INFOPLIST_KEY — Xcode ignores that for arrays)

- **Public surfaces (as of 2026-08-19):** website **`https://dozent.world`** (Vercel project `dozent-world`, deployed from `site/` on every push to `main`) — a **splash front page** plus `/about/`, `/privacy/`, `/terms/` and `/acceptable-use/`, all sharing `site/atlas.css`, a port of the app's `Theme/Atlas*.swift` tokens, plus **`/confirmed/`**, where Supabase Auth lands people after they tap the button in a signup email (unlisted in the footer, `noindex`) · **outbound mail sends as "Dozent" from `noreply@send.dozent.world`** via Resend on a verified subdomain (SPF + DKIM + DMARC), wired into Supabase as Custom SMTP; the body is `backend/email-templates/confirm-signup.html` and the Site URL is `https://dozent.world/confirmed/` — see `archive/HANDOFF-260909-2.md` · contact **`hello@dozent.world`** (ImprovMX free tier — **forwards to the owner's Gmail, receive-only**; replying as the domain needs a real mailbox). `Theme/AtlasLegalLinks.swift` holds the three URLs for the app, and `fastlane/metadata/en-US/{support,privacy,marketing}_url.txt` for the App Store listing — **all three must agree with the Privacy Policy URL registered in App Store Connect.**
- **🔴 `dozent.world` and `ehky2882.github.io` are two hosts with two jobs.** The github.io host is the **asset CDN** — every tour's audio and images, and **7,713 absolute URLs in `Tours.json` point at it**. Never attach the custom domain to GitHub Pages; it would redirect all of them.

See `ROADMAP.md` for full milestone history. Read latest `archive/HANDOFF-*.md` for mid-flight context.

## Session-start ritual (automatic — Claude runs this first, every session)

```bash
bash scripts/session-start.sh      # ← this replaces the checks below; it also reports live
                                   #   external state, which none of them could
```

It prints: whose branch the shared checkout is on, uncommitted work, open PRs with mergeability,
branches ahead of main with no PR, recent merges to main, the staged-content tracker read from
`origin/main`, live HTTP checks, and the App Store version/build state. **Read § READ FIRST at the
top of this file for why perishable facts must never be quoted from documentation.**

The underlying commands, if you need them individually:

```bash
git fetch && git status && git branch --show-current && git log origin/main..HEAD && gh pr list --state open
ls archive/HANDOFF-*.md | tail -1   # then read that file

# What is staged but not yet live? ALWAYS read this from origin/main, never from your branch:
git show origin/main:drafts/AUDIO-PENDING-SURVEY.md
# Wire-in spec for any staged city (slug/coord/category/hero+gallery) — also on main:
# ls drafts/*/README.md   ·   index: drafts/README.md
```

Run before any substantive work. Investigate uncommitted changes before acting on them.

**⚠️ Read the audio-pending tracker from `origin/main`, not from your checkout.** Staged drafts
(`drafts/<city>-batch*`, `drafts/<city>-*-walk`) live only on their staging branch and **never
reach `main`** — so `drafts/AUDIO-PENDING-SURVEY.md` on `main` is the *only* cross-session signal
that a staged city exists. Long-lived staging branches drift 100+ commits behind `main`, and their
copy of the tracker goes stale and contradicts reality (2026-07-28: a branch copy still listed Rome
as pending two days after Rome shipped). Same rule when writing: land a city's tracker row on `main`
via a docs-only PR **as soon as the batch is staged** — not at the end of the city, and never only
on the staging branch.

## Reading a check's result

🔴 **A check that cannot run must not be able to return a pass.** Three ways that
has already happened here, and the one habit that closes all three:

| Trap | What it looks like | The habit |
|---|---|---|
| **The stale output file** | `sed … && grep -n "<anchor>" f.py && python3 suite.py > out.txt; cat out.txt` — the `grep` matches nothing, the `&&` short-circuits, `python3` **never runs**, and `cat` prints a file left by a run two days ago. It reads exactly like a pass. | **Confirm the stamp on the first line before believing anything under it**, and prefer a checker's own `--out` over shell redirection. Every checker in `scripts/` now prints `RUN <name> · rev <hash> · <UTC timestamp>` first (`scripts/runstamp.py`); `--out PATH` truncates and stamps the file *before* the work starts, so a previous run cannot survive underneath it. A stamped file with no verdict line under it is a run that **died**, not a run that passed. |
| **`PIPESTATUS`** | `python3 check.py \| tail; echo "EXIT=$?"` reports **tail's** status, so a script that exited 1 reads as 0. | Read the exit code **directly**, never through a pipe — redirect to a file, or use `${PIPESTATUS[0]}`. |
| **The checker that fetched nothing** | `check-image-duplicates.py` once printed `OK — no suspicious duplicates` having failed every fetch with an SSL error. | A checker that cannot reach the network **exits 2 — COULD NOT VERIFY** and says so; it does not exit 0. Read the counts it prints, not only its verdict (a run reporting 161 images when 173 were uploaded is a finding). |

⚠️ **The 2026-09-07 stale-file case was caught only because the counts happened to
disagree** — the stale run said 22/22 where the current suite has 20 faults. Had
they matched, an unverified change would have shipped with an apparent clean bill
of health. Do not rely on that.

## Merging PRs

**Auto-merge (squash, no owner approval) — content/docs/assets/CI/test code:**
- `*.md`, `docs/`, `archive/`, `ROADMAP.md`, `CLAUDE.md`, `CONTRIBUTING.md`
- `Resources/Tours.json` (content additions and edits)
- `scripts/` (developer tooling, doesn't ship in the app)
- `TRAVEL GUIDED TOURTests/` (test target; doesn't affect the running app)
- `.github/workflows/` (CI definitions)
- Lint / tooling configs (`.swiftlint.yml`, etc.)
- Audio + image uploads to `gh-pages` branch
- **Adding new architect tags. This is the one `.swift` exception** (owner, 2026-09-29), and a content contributor may do it. It qualifies only when **every** Swift change is a new, quoted name **added** to the Architect list in `Models/Tag.swift` (`(.architect, [ … ])`) and to the same name in `architectTags` in `scripts/validate-tours.swift`, and the PR otherwise touches only `Tours.json` (tagging the tours), docs and `status/`. It does not qualify if it renames or removes a tag, touches another facet or any other Swift line, or changes the Xcode project, assets or `Info.plist`. Those go back to owner OK. It must also pass `python3 scripts/validate-tours-mirror.py` with 0 errors and green CI (the simulator build and unit tests), and every attribution must come from the tour's own script or a reliable source. How to do it is in `.claude/skills/atlas-upload/SKILL.md` § Job 5. **Why this is safe:** `Tour.tags` is `[String]`, so builds already on phones decode a new tag without trouble. They just don't offer it as a browse filter until the next App Store release.

Flow for auto-merge PRs: open PR → wait for CI green → `gh pr merge --squash --delete-branch`.

**Wait for owner OK (visual simulator review required) — code:**
- Anything else in `TRAVEL GUIDED TOUR/<source-folder>/*.swift` (`Audio/`, `Components/`, `Data/`, `Features/`, `Location/`, `Models/`, `Theme/`, `ContentView.swift`, `SplashView.swift`, the App entry)
- Xcode project file (`*.xcodeproj`/`*.pbxproj`)
- Asset catalogs (`Assets.xcassets/`)
- `Info.plist`

Owner reviews via iOS Simulator or TestFlight before merge — not by reading code. **Reason:** the previous auto-merge-everything policy (briefly in effect 2026-05-25/27) produced visible regressions on `main` that required follow-up fix PRs (#68→#69→#70 chain after #66; #77→#78 chain after #76). Pre-merge visual review catches these in the simulator and avoids the fix-forward thrash.

**Merge conflicts: resolve them automatically** when they're structural (file renames, neighboring edits, import reorderings, doc reformats, version-number bumps). Stop and ask only if the conflict reflects a real business-logic disagreement between two PRs.

**When in doubt, ask** — better to over-confirm than merge something the owner hadn't seen yet.

## Keep Docs in Sync (automatic — no prompting needed)

Every session that touched code or content writes `archive/HANDOFF-YYMMDD.md` and indexes it in
`archive/README.md`. A shipped milestone or a cut in scope also updates `ROADMAP.md`. Non-negotiable.

🔴 **The session narrative goes in the handoff, NOT in this file.** Appending it here is exactly
what grew `CLAUDE.md` to 1.5 MB — ~409,000 tokens on every request of every session, which
exceeded a context window on its own (§ Current state). Three things earn an edit to `CLAUDE.md`:

| Change | Where it goes |
|---|---|
| A **durable rule** changed (workflow, an automation rule, a convention, the pipeline) | `CLAUDE.md`, edited in place — replace the stale text, never append beside it |
| A **durable lesson** learned (a trap, a gotcha, a precedent worth not re-paying for) | `docs/lessons.md` |
| A **live count** moved (tours, makers, cities, countries) | `CLAUDE.md` § Key facts — **re-derived, never quoted from the previous value** |

Everything else — what shipped, what was verified, what is in flight, what the owner decided —
is the handoff's job, and `STATUS.md`'s for anything still in flight across parallel sessions.

## Repo Layout

| Path | Purpose |
|------|---------|
| `atlas_claude_code_prompt.md` | Canonical product spec |
| `ROADMAP.md` | Execution plan + milestone history |
| `docs/authoring-tours.md` | Tour content authoring guide |
| `docs/link-pin-runbook.md` | **How a batch of creator links becomes catalog entries** — the verified uuid5 id scheme, the `make-link-pin.py` → `merge-link-pins.py` flow that keeps pin JSON out of the conversation, hero-filename rules, and the traps. Read before a pin batch |
| `docs/cdn-decision.md` | Audio hosting decision |
| `docs/design-tokens.md` | Typography/color/spacing reference |
| `docs/places.md` | **What qualifies as a place page** — the owner's settled rules from ~60 decisions. 🔴 **TWO entries qualify; never wait for a third** (73% of places have exactly two). Two names for one thing is always a place; an editorial angle never is; **co-location is not identity**; a tenant is not the site; and a place is a COORDINATE, so one point must be honest for every member. Part-vs-whole is explicitly undecided. **Read before offering place candidates** |
| `docs/lessons.md` | **Rules this project paid for** — verification discipline, live-systems-over-documents, content/geocoding/image traps, the `get_catalog` hazard, shell + gh-pages gotchas, SwiftUI patterns, how the owner works. Read before a tour batch or any `get_catalog` change |
| `docs/partner-onboarding.md` | **Zero-to-first-upload guide for a non-technical contributor** — accounts, repo access, Claude Code on the web/desktop, and the link-pin job written for someone who has never used a terminal. Send this to a new content contributor |
| `.claude/skills/atlas-upload/SKILL.md` | The skill a content contributor loads ("use the atlas-upload skill"). Routes link pins / city drops / images / scripts and carries the guardrails a novice cannot be expected to know |
| `archive/CURRENT-STATE-HISTORY.md` | The dated Current State blocks moved out of `CLAUDE.md`. **Search, never load whole** |
| `archive/ROADMAP-STATUS-HISTORY.md` | The 113 dated `**Status (…)**` blocks moved out of `ROADMAP.md` § Where we are right now, which they had grown to 86% of. **Search, never load whole** |
| `archive/INDEX-DETAIL.md` | The long-form entries moved out of `archive/README.md`, which they had grown to 94% of. **Search, never load whole** |
| `scripts/status.py` | **The live board.** One file per entry under `status/`, so parallel sessions cannot conflict. Read with `python3 scripts/status.py`; write with `--add-entry` / `--add-owner` / `--add-build` / `--clear-owner`. **Never hand-edit `STATUS.md` to log something** |
| `status/owner/` | One file per thing the owner owes. **Clearing one is `git rm`, not an edit** — which is what keeps it conflict-free |
| `archive/STATUS-HISTORY.md` | The finished items moved out of `STATUS.md`, plus the dated header chain and the build/branch tables the 2026-09-13 restructure retired. **Search, never load whole** |
| `docs/launch-runbook.md` | **Step-by-step App Store launch walkthrough — start here to ship** |
| `docs/fastlane.md` | How the release automation works (lanes, metadata, screenshots) |
| `fastlane/` | The release toolchain: lanes, App Store metadata, screenshot config |
| `site/` | **The public website, `dozent.world`** — home + privacy/terms/acceptable-use. Deployed by Vercel (project `dozent-world`, Root Directory `site`) on every push to `main`. **Not** the asset CDN |
| `docs/testflight.md` | Per-release upload runbook (~10 min) |
| `docs/troubleshooting.md` | Xcode + git landmines from real incidents |
| `scripts/validate-tours.swift` | Validates `Tours.json`; run: `swift scripts/validate-tours.swift` |
| `scripts/make-place-menu.py` | **Regenerates `docs/place-candidates-260911.md`, the live place-candidate menu** — re-run it, never hand-patch it: 45 of the first sweep's rows became places within hours. Escapes pipes in bilingual titles (24 entries carry one) and refuses to write a table whose columns do not line up |
| `scripts/merge-link-pins.py` | Merges `make-link-pin.py`'s output into `Tours.json` disk-to-disk, so a batch's JSON never passes through context. Idempotent; refuses pins in `tours`, missing coordinates, and a non-byte-stable catalog |
| `TRAVEL GUIDED TOURTests/` | XCTest classes covering the data/logic layer — **re-derive the count, never quote it** (`grep -rc 'XCTestCase' 'TRAVEL GUIDED TOURTests'/*.swift`); this cell read "6" while the target held 68 |
| `archive/` | Dated session snapshots |

**`validate-tours.swift` mirrors `Tour/Stop/Maker/TourCategory.swift` — update the script in the same commit if any model changes.**

## Build & Run

Use **XcodeBuildMCP tools** — prefer over raw `xcodebuild` shell commands.

| Task | XcodeBuildMCP tool |
|------|--------------------|
| Verify session defaults | `session_show_defaults` — **call first every session before any build/test** |
| Build for iOS Simulator | `build_sim` |
| Build + launch in Simulator | `build_run_sim` |
| Run unit tests | `test_sim` |
| Take simulator screenshot | `screenshot` |

**Run `test_sim` automatically before pushing any code PR.** Skip for doc-only, CI-only, `Features/`/`Components/`/`Theme/`-only, or `Tours.json` content-only changes.

Fallback raw commands (CI + macOS builds):
```bash
xcodebuild -scheme "TRAVEL GUIDED TOUR" -configuration Debug build
xcodebuild test -scheme "TRAVEL GUIDED TOUR" \
  -destination "platform=iOS Simulator,name=iPhone 16,OS=latest" -configuration Debug
```

## Architecture

```
TRAVEL GUIDED TOUR/
├── TRAVEL_GUIDED_TOURApp.swift    App entry + SwiftUI Environment setup
├── ContentView.swift              AtlasTabBar — 3 tabs: Home / Library / Me
├── SplashView.swift
├── Models/                        Tour, Stop, Maker, TourCategory, Tag, TourList, RecentSearch, LibraryEntry
├── Data/                          DataService, RemoteCatalogLoader, LibraryStore, TourListService, SaveState, TourSaveActions, RecentSearchStore, RecentlyViewedStore, ToursData
├── Resources/Tours.json
├── Audio/                         AudioPlayerService (AVQueuePlayer + lock-screen), TourDownloader
├── Features/
│   ├── Home/                      HomeView, HomeMapSection, CategoryChipRow, TourListCard, HomeRailsViewModel, RailCarousel
│   ├── Search/                    SearchBar, SearchView
│   ├── Tour/                      TourDetailView
│   ├── Player/                    PlayerView, MiniPlayerBar
│   ├── Maker/                     MakerView
│   ├── Library/                   LibraryView, LikedEmptyState, LibraryTourRow
│   ├── Lists/                     TourListDetailView (named lists AND Liked), TourListTarget, TourListPresenter, TourListEditorSheet, TourListMembershipSheet
│   └── Settings/                  SettingsView, ManageDownloadsView
├── Location/                      LocationManager, ProximityMonitor
├── Components/                    HeroImageView, MarqueeText, TagChip, BottomSheet, PlatformHelpers
├── Theme/                         AtlasColors, AtlasTypography, AtlasSpacing
└── Assets.xcassets/
```

Environment services (instantiated once at app entry, injected via SwiftUI Environment — never in views): `DataService`, `LibraryStore`, `RecentSearchStore`, `RecentlyViewedStore`, `LocationManager`, `AudioPlayerService`, `TourDownloader`.

## Conventions

- `@Observable` not `ObservableObject`. `NavigationStack` not `NavigationView`.
- Hero images: use `Components/HeroImageView.swift` — never raw `AsyncImage`.
- Audio: always through `AudioPlayerService`. Never create `AVPlayer` in a view.
- No third-party libraries in V1. Apple frameworks only: SwiftUI, MapKit, CoreLocation, AVFoundation, MediaPlayer, SwiftData/UserDefaults.
- Design tokens: use `AtlasColors.*`, `AtlasTypography.*`, `AtlasSpacing.*`. No hardcoded colors/fonts/padding.
- Support Dynamic Type and Dark Mode.

## Design System

Tokens in `Theme/` are single source of truth. **Brand accent is decided: dark gold (brass) `#8B7535` (owner, 2026-07-04) — one value in both light and dark mode; never re-propose terracotta.** Type/spacing values remain placeholders pending the design pass. Build for function first.

## Build Config

- Bundle ID: `com.ehky.TRAVEL-GUIDED-TOUR`
- Swift 5.0; deployment targets iOS 26.2 / macOS 26.2 / visionOS 26.2
- Device families: iPhone, iPad, Apple Vision; code signing automatic, team `CPC7M72JTP`
- `Info.plist` at repo root (explicit file — `GENERATE_INFOPLIST_FILE = NO`)
- Keys: `NSLocationWhenInUseUsageDescription`, `NSLocationAlwaysAndWhenInUseUsageDescription`, `UIBackgroundModes=audio`, `ITSAppUsesNonExemptEncryption=NO`

## Out of Scope for V1

No: backend/API, user accounts/auth, in-app maker upload, payments/IAP, moderation, comments/reviews/ratings, follow/sharing/social, push notifications (local geofence notifications OK), in-app search, analytics SDK. Don't introduce any without a spec update.

**🔴 "onboarding tutorial" was removed from that list on 2026-09-26.** A first-run flow is in scope and is being built — `Features/Onboarding/`, once per install, replayable from Settings → HELP, never a gate. See `atlas_claude_code_prompt.md` § Out of Scope for why the original line no longer held. ⚠️ Seven of the ten items on this list shipped anyway before anyone revisited it; if you are about to build something else named here, amend the spec in the same PR rather than contradicting it quietly.
