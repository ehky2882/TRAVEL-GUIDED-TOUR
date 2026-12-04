# 1.1.5 submission: release workflow submits an existing build

_2026-12-04 22:21 UTC · branch `project-thread-t9arge`_

Owner said OK to submit 1.1.5. #1208 and #1216 merged. The first `release.yml` dispatch (run 1) was cancelled during setup: it would have stamped build number 1, below build 192 already on 1.1.5. `release.yml` now takes a `build` input and the `release` lane submits that existing TestFlight build without compiling. Build 193 from `main` is the one to submit.
