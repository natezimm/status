---
name: verify
description: Check a change to the status page's config, before the pull request and after it merges. Use for any edit to .upptimerc.yml.
---

Before the pull request:

1. Run `python3 scripts/check_config.py --live`. It requests every site. If the sandbox blocks a host, run it without `--live` and let the pull request's "Check config" run do that part.
2. Run `python3 scripts/check_agent_rules.py`.

After it merges, don't wait for the schedule, which GitHub often delays by hours:

1. Start the "Uptime CI" workflow by hand on `master`, or ask Nathan to if you can't.
2. When it finishes, read `history/<slug>.yml` on `master` for the new or changed site: `status: up` and the new `url`.
3. If the change touched `status-website`, start "Static Site CI" too, then look at https://status.nathanzimmerman.com.

Say what you ran and what it showed. If a site is down, say so rather than changing the check to pass.
