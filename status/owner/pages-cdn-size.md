# GitHub Pages media CDN is 8.85 GB (limit 1 GB): deploys time out, held the Luxembourg launch

_opened 2026-12-10 · clear with `git rm status/owner/pages-cdn-size.md`_

**The media CDN (GitHub Pages on `gh-pages`) has outgrown GitHub Pages and new uploads are failing to deploy.**

- The site artifact is **8.85 GB** (8,853,618,727 bytes). GitHub Pages' published limit is **1 GB**, and every deploy
  now logs *"Uploaded artifact size … exceeds the allowed size of 1 GB. Deployment might fail."*
- The deploy step then often hits its **10-minute timeout** (`Timeout reached, aborting!`). Since early December
  most deploys fail or are cancelled; the last one that succeeded was `ba657ee` (2026-12-08 19:04 UTC).
- **What it cost today:** the Luxembourg launch (#1227). Its 174 files (`fdd4e2f`) failed to deploy twice on
  2026-12-10 and only went live on the third attempt (19:26 UTC), after the PR had been held for ~2 hours so the
  app never got 33 silent, picture-less tours. Already-live content was unaffected.
- **What it will block:** every future city launch and pin batch, because each one has to redeploy the whole site.

**Your call:** where media should live from here (e.g. a CDN/object store such as Cloudflare R2 or S3, with
`Tours.json` URLs moved over), or whether to keep retrying deploys in the meantime. Nothing has been moved.
