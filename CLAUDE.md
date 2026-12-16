# CLAUDE.md

This repository is the status page at status.nathanzimmerman.com, run by [Upptime](https://upptime.js.org).

**Before you change anything,** write the goal and a `done_when` in your first reply, such as "the Know Ball check reads its `/health` endpoint".

**Where things live**

- `.upptimerc.yml` is the only file to edit by hand: the sites checked, the status page's settings.
- `history/`, `api/`, `graphs/` and the status table in `README.md` are written by Upptime's workflows every few minutes. Never edit them.
- `.github/workflows/` other than `agent-rules.yml` belong to Upptime, and its update workflow rewrites them.

**Done means checked:** the YAML parses (`python3 -c "import yaml; yaml.safe_load(open('.upptimerc.yml'))"`), `python3 scripts/check_agent_rules.py` passes, and after merging the Uptime CI run shows the new or changed site as up.

**Rules a check enforces** (`agent-rules.yml` runs `scripts/check_agent_rules.py` on pull requests):

- Branch names never start with `claude`.
- No IP addresses, home folder paths, SSH user names or private instance names; the `AGENT_RULES_FORBIDDEN` repository variable lists the private terms. Check sites by their public URLs.
