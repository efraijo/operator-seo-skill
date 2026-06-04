# Installation

This guide takes a fresh user from zero to a working `/quick-scan` in ~30 minutes. Google APIs (Search Console / GA4 / Indexing) take longer because of service account setup — they're optional and gated behind §3.

---

## 0. Prerequisites

| Requirement | Version | Why |
|---|---|---|
| Claude Code | latest | Skills runtime |
| Python | 3.11+ | Drift, Google APIs, aggregation scripts |
| Node.js | 20+ | Lighthouse, OSS crawlers, PDF templates |
| `jq` | any | JSON parsing in shell scripts |
| `curl` | any | API calls |

Recommended: a project directory with a `.seo-config.json` at the root (the skill works without one but multi-tenant features and isolated cache dirs require it).

---

## 1. Install the skill pack

```bash
# Option A: as a global Claude Code skill
git clone https://github.com/your-org/operator-seo-skill ~/.claude/skills/seo

# Option B: as a project-scoped skill
cd /path/to/your/project
git clone https://github.com/your-org/operator-seo-skill .claude/skills/seo
```

Verify Claude Code sees it:

```bash
ls ~/.claude/skills/seo/skills/orchestrator/seo-orchestrator/SKILL.md
```

Install Python dependencies:

```bash
cd ~/.claude/skills/seo/scripts
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Install Node dependencies for the OSS crawlers (one-time):

```bash
npm install -g lighthouse @unlighthouse/cli broken-link-checker
```

---

## 2. Configure your project

Create `.seo-config.json` at the root of any project you want the skill to operate on:

```bash
cp ~/.claude/skills/seo/examples/.seo-config.example.json /path/to/your/project/.seo-config.json
$EDITOR /path/to/your/project/.seo-config.json
```

Minimum fields:

```json
{
  "slug": "acme",
  "domain": "acme.com",
  "sitemap": "https://acme.com/sitemap.xml",
  "content_dir": "content/blog",
  "silos": ["product", "company", "guides"],
  "tier_1_first_party": ["acme.com"]
}
```

The `slug` field controls the per-project cache dir at `~/.config/<slug>-seo/`. This is how the skill stays multi-tenant — `acme` and `widgets` get separate drift baselines, separate Google credentials, separate aggregated runs.

Verify:

```bash
cd /path/to/your/project
python3 ~/.claude/skills/seo/scripts/project_config.py
# should print resolved config JSON with cache_dir = ~/.config/acme-seo
```

---

## 3. API keys

### 3a. Required: Apify (competitive intel)

Apify is the spine of competitive analysis. Without it, ~10 of the 51 sub-skills degrade.

1. Create an account at https://apify.com
2. Copy your API token from the console
3. Add to `~/.config/seo-skill/.env`:

```bash
mkdir -p ~/.config/seo-skill
cp ~/.claude/skills/seo/.env.example ~/.config/seo-skill/.env
$EDITOR ~/.config/seo-skill/.env
```

```bash
# ~/.config/seo-skill/.env
APIFY_API_TOKEN=apify_api_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Override the location with `SEO_ENV_FILE=/path/to/env` if you need to.

### 3b. Recommended: Firecrawl + Brave

```bash
FIRECRAWL_API_KEY=fc-xxxxxxxxxxxxxxxxxxxx
BRAVE_API_KEY=BSxxxxxxxxxxxxxxxxxxxxxxxx
```

Firecrawl powers `web_fetch` for full-page extraction. Brave powers `web_search`. Both have generous free tiers.

### 3c. Optional but powerful: Google APIs

If you want Search Console queries, Indexing API submission, CrUX history, or GA4 organic traffic, you need a Google Cloud service account.

**Step 1 — Create a Google Cloud project**

1. Go to https://console.cloud.google.com
2. Create a new project (or reuse one)
3. Enable these APIs: Search Console API, Indexing API, PageSpeed Insights API, Google Analytics Data API

**Step 2 — Create a service account**

1. IAM & Admin → Service Accounts → Create Service Account
2. Name it `seo-skill-<slug>` (e.g. `seo-skill-acme`)
3. Grant role: Project → Viewer
4. Keys tab → Add Key → Create new key → JSON → download

**Step 3 — Grant the service account access to your properties**

- **Search Console**: console.google.com/webmasters → property → Settings → Users and permissions → Add user → paste service account email → Owner (Indexing API requires Owner)
- **GA4**: analytics.google.com → Admin → Property Access Management → paste email → Viewer

**Step 4 — Save credentials**

```bash
SLUG=acme  # match your .seo-config.json slug
mkdir -p ~/.config/$SLUG-seo
mv ~/Downloads/service-account-xxxxx.json ~/.config/$SLUG-seo/service_account.json

cat > ~/.config/$SLUG-seo/google-api.json <<EOF
{
  "service_account_path": "$HOME/.config/$SLUG-seo/service_account.json",
  "api_key": "AIzaSy...",
  "default_property": "sc-domain:acme.com",
  "ga4_property_id": "properties/123456789"
}
EOF
```

**Step 5 — Test it**

```bash
python3 ~/.claude/skills/seo/scripts/gsc_query.py --site sc-domain:acme.com --days 7
```

---

## 4. First run

```bash
cd /path/to/your/project
claude
> /quick-scan https://acme.com/some-page
```

You should see Claude Code:
1. Load the `seo-orchestrator` skill
2. Route to `seo-page` (atomic) + `speed-check`
3. Call Firecrawl, Lighthouse, and CrUX
4. Cite each tool output in the analysis

If the run fails with "no .seo-config.json found", you're not in a configured project dir — `cd` into one or set `SEO_PROJECT_ROOT=/path`.

---

## 5. Hooks (optional)

Wire automatic drift baseline capture after every blog publish:

```bash
cp ~/.claude/skills/seo/hooks/hooks.json ~/.claude/hooks/seo.json
```

This captures a SQLite baseline every time a `content/blog/published/*` file is touched by a `publish` command. See [hooks/hooks.json](hooks/hooks.json) for the matcher pattern.

---

## 6. Verify install

```bash
~/.claude/skills/seo/scripts/run-lighthouse.sh --url https://example.com   # OSS path
python3 ~/.claude/skills/seo/scripts/project_config.py                      # config layer
python3 ~/.claude/skills/seo/scripts/drift_baseline.py --help               # drift
python3 ~/.claude/skills/seo/scripts/gsc_query.py --help                    # Google (if configured)
```

All four should run without errors. If any fail, see [troubleshooting](#troubleshooting) below.

---

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `APIFY_API_TOKEN not set` | Env file not found or wrong path | Set `SEO_ENV_FILE=/your/path/.env` or put key in `~/.config/seo-skill/.env` |
| `No .seo-config.json found` | Not in a project tree with config | `cd` into a project dir or set `SEO_PROJECT_ROOT` |
| `google-api.json not found` | Step 3c not done | Either skip Google sub-skills or complete §3c |
| `permission denied` on GSC | Service account not added as Owner | Re-do §3c step 3 |
| Lighthouse hangs | Headless Chrome can't launch | `npm install -g puppeteer` then retry |
| `module not found: googleapiclient` | venv not activated | `source ~/.claude/skills/seo/scripts/venv/bin/activate` |

---

## Next

- Read [ARCHITECTURE.md](ARCHITECTURE.md) to understand how the orchestrator routes tasks.
- Read [references/constitution.md](references/constitution.md) to understand the quality-gate philosophy.
- Try a strategy run: `/seo-strategy https://yourdomain.com` — writes a state file you can inspect.
