---
name: verify
description: "Check a change to the status page by requesting every site it watches and trying to break the config. Use before shipping any change to .upptimerc.yml or its check, but not for docs alone."
user-invocable: true
---

Run everything from the repository root.

1. Check: `python3 scripts/check_config.py --live`. If the sandbox blocks a host, run it without `--live` and read the pull request's "Check config" run for the rest.
2. Try to break your change: a renamed site (does it keep its history?), a URL that redirects or answers 200 on an error page, a site listed twice, a check that points at something private.
3. After it merges, don't wait for the schedule, which GitHub often delays by hours. Start "Uptime CI" on `master`, and "Static Site CI" if `status-website` changed. Then `history/<slug>.yml` on `master` should say `status: up` with the right `url`.
4. Say what you ran and what it showed. If a site is down, give its answer; don't loosen the check to pass.
