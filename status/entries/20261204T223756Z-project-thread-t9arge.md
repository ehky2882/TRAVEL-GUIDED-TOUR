# Release run 2 blocked by CI bundler files; now gitignored

_2026-12-04 22:37 UTC · branch `project-thread-t9arge`_

Release run 2 (submit build 193) stopped before contacting Apple: the `release` lane's clean-tree check saw `.bundle/`, `Gemfile.lock` and `vendor/` that `ruby/setup-ruby` writes during CI. They are now in `.gitignore`. Nothing reached Apple.
