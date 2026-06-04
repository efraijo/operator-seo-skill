# Contributing

Thanks for your interest. This pack is open to PRs that improve the orchestrator routing, add new tool integrations, tighten the constitution, or fix bugs.

---

## Ground rules

1. **The constitution is the contract.** Changes to [references/constitution.md](references/constitution.md) require explicit justification in the PR description. The 26 articles exist because they prevent specific failure modes — don't relax them without showing the failure mode is gone.

2. **No raw LLM output in deterministic phases.** Phase 2 (Aggregate) of the strategy pipeline MUST stay deterministic Python. If your change introduces an LLM call there, it's the wrong layer.

3. **Cite tool outputs in claims.** Sub-skills must reference the file or tool call that supports any analytical statement. "The title is too long" → "The title is 73 chars (`raw/firecrawl-homepage.json:l8`); quality-gates.md caps at 60."

4. **Multi-tenant by default.** New scripts must read paths from `scripts/project_config.py` and credentials from `$SEO_ENV_FILE` (or `~/.config/<slug>-seo/`). No hardcoded domains, no hardcoded `~/.config/seo-skill/.env`, no slug-baked cache dirs.

---

## What kinds of contributions we want

| Welcome | Less welcome |
|---|---|
| New sub-skills with clear scope | Sub-skills that overlap heavily with existing ones |
| New tool integrations (Apify actors, OSS CLIs, APIs) | LLM wrappers around things tools already do |
| Quality-gate refinements with data | Loosening gates without evidence |
| Bug fixes in scripts/ | Refactors that change architecture without discussion |
| Documentation improvements | Sweeping rewrites of orchestrator routing |
| Example artifacts (redacted real runs) | Generic placeholders |

---

## Adding a new sub-skill

1. **Decide: atomic or command?**
   - Atomic (`seo-page`, `seo-schema`) — orchestrator calls it, not user-invocable. Frontmatter: `user-invocable: false`.
   - Command (`deep-audit`, `quick-scan`) — user-invokable slash command. Wraps one or more atomics.

2. **Choose a category** under `skills/`: `orchestrator/`, `strategy/`, `audits/`, `content/`, `technical/`, `product/`, `monitoring/`, `competitive/`, `reporting/`, `utility/`. If none fit, create a new category folder.

3. **Create the folder:**
   ```
   skills/<category>/seo-<name>/
   ├── SKILL.md
   ├── commands/        (only if you're adding slash commands)
   └── references/      (only if you have sub-skill-specific docs)
   ```

3. **SKILL.md frontmatter:**
   ```yaml
   ---
   name: seo-<name>
   description: One-line purpose (used by orchestrator for routing decisions)
   user-invocable: false   # true only for slash commands
   tools-required:
     - firecrawl
     - lighthouse
   ---
   ```

4. **SKILL.md body must include:**
   - When to invoke (decision criteria for the orchestrator)
   - Inputs expected
   - Output contract (what other sub-skills can rely on)
   - Tools called and minimum count
   - Quality gate references

5. **Update routing:** Add an entry to `skills/orchestrator/seo-orchestrator/SKILL.md` so the orchestrator dispatches to your sub-skill.

6. **Add a CHANGELOG entry** under `[Unreleased]` → `### Added`.

---

## Adding a new tool integration

1. Drop the script in `scripts/`. Python (`*.py`) or POSIX shell (`*.sh`).

2. **Python scripts must:**
   - Import `project_config`:
     ```python
     from project_config import load_config, add_project_arg
     ```
   - Use `--project-root` CLI flag (or `$SEO_PROJECT_ROOT`) for discovery.
   - Write outputs under `cfg["cache_dir"]` (slug-isolated).

3. **Shell scripts must:**
   - Load env from `${SEO_ENV_FILE:-${HOME}/.config/seo-skill/.env}`. Never hardcode a path.
   - Fail fast on missing required env vars with a helpful message.

4. **Document the new env var:**
   - Add to `.env.example` with a comment explaining purpose + where to get the key.
   - Add to `INSTALL.md` §3.

5. **List the tool** in the relevant sub-skill SKILL.md.

---

## Modifying the constitution

This is intentionally a high bar. To change `references/constitution.md`:

1. Open an issue first describing the failure mode the change addresses (or the reason the existing article is over-strict).
2. PR must include:
   - The article diff
   - A test from `TEST-PLAN.md` that exercises the change
   - An entry in CHANGELOG under `### Changed` → "Constitution: ..."

---

## PR checklist

- [ ] No hardcoded domains, slugs, or absolute paths
- [ ] No `~/.config/seo-skill/.env` references (use `$SEO_ENV_FILE`)
- [ ] New env vars documented in `.env.example` + `INSTALL.md`
- [ ] New sub-skills routed from `skills/orchestrator/seo-orchestrator/SKILL.md`
- [ ] New sub-skill placed in an existing category under `skills/` (or new category justified in PR)
- [ ] CHANGELOG entry added under `[Unreleased]`
- [ ] `TEST-PLAN.md` updated if pipeline behavior changes
- [ ] Tool calls cite outputs (no orphan claims)
- [ ] No LLM calls introduced in Phase 2 (Aggregate)

---

## Local testing

```bash
# Validate config layer
python3 scripts/project_config.py --project-root /path/to/test-project

# Run a script in isolation
SEO_ENV_FILE=/tmp/test.env ./scripts/run-apify-ahrefs.sh --domain example.com --preset authority

# Run a full pipeline against a test domain
cd /path/to/test-project
claude
> /quick-scan https://example.com
```

---

## Where to start

- Browse open issues for `good-first-issue` labels (once the repo is public)
- Look at `examples/` — adding more redacted real-world examples is always welcome
- Read `TEST-PLAN.md` and see if any gates are missing assertions

Questions? Open a discussion or DM on the Operator Mode YouTube channel.
