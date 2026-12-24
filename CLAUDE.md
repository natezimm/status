# CLAUDE.md

This repository is the status page at status.nathanzimmerman.com, run by [Upptime](https://upptime.js.org).

**Before you change anything,** write the goal and a `done_when` in your first reply, such as "the Know Ball check reads its `/health` endpoint".

**Where things live**

- `.upptimerc.yml` is the only file to edit by hand: the sites checked, the status page's settings.
- `history/`, `api/`, `graphs/` and the status table in `README.md` are written by Upptime's workflows several times a day. Never edit them, except to remove a site as below.
- `.github/workflows/` other than `agent-rules.yml` and `check-config.yml` belong to Upptime, and its update workflow rewrites them.
- A site's history is filed under a slug made from its `name`. To rename a site, set `slug` to the old one, or Upptime deletes the history. Removing a site deletes it too, so ask first, then delete its `history/` file in the same pull request.

**Done means checked:** follow [the verify skill](.claude/skills/verify/SKILL.md). `python3 scripts/check_config.py --live` and `python3 scripts/check_agent_rules.py` pass, and after merging an Uptime CI run shows the new or changed site as up.

**Rules a check enforces** (`agent-rules.yml` runs `scripts/check_agent_rules.py` on pull requests):

- Branch names never start with `claude`.
- No IP addresses, home folder paths, SSH user names or private instance names; the `AGENT_RULES_FORBIDDEN` repository variable lists the private terms. Check sites by their public URLs.
- The config parses, every site answers 200, and no site with recorded history loses its slug: `check-config.yml` runs `scripts/check_config.py --live` when a pull request changes the config.
