---
description: List all available SEO commands with usage, inputs, and expected results
argument-hint: "[command-name]"
---

# /seo-help

Show all available SEO commands or get detailed help for a specific command.

## Help

If the first argument is `help` or no arguments provided, print this block verbatim and stop:

```
/seo-help — List all SEO commands or get help for a specific one

USAGE:  /seo-help [command-name]

EXAMPLES:
  /seo-help                        Show all commands
  /seo-help keyword-opportunities  Show detailed help for that command
  /keyword-opportunities help      Same thing — works on any command
```

## Trigger

User runs `/seo-help`, asks "what SEO commands are available?", "list SEO tools", "help", or "what can you do for SEO?".

If a specific command name is provided (e.g. `/seo-help keyword-opportunities`), read that command's `## Help` section and print it.

If no command name is provided, print the full directory below.

## Full Command Directory

Print this block verbatim:

```
SEO COMMAND DIRECTORY
=====================

STRATEGY & PLANNING
  /seo_strategy <domain>              Full 6-phase strategy pipeline → 9-page PDF + briefs + checklist (~75-110 min, ~$3.25)
  /seo-plan <domain>                  Strategic SEO plan with roadmap (~20-30 min, ~$1.00)
  /keyword-opportunities <domain>     Quick wins, content gaps, rising trends → client PDF (~20-30 min, ~$1.25)
  /content-cluster <domain> "<topic>" Keyword research → silo → 12-20 article briefs (~15-25 min, ~$0.75)

AUDITS
  /quick-scan <url>                   Fast 2-min health check (~2 min, FREE)
  /seo-audit <url>                    Full SEO audit — technical + content + schema + CWV + GEO (~15-25 min, ~$0.75)
  /deep-audit <url>                   Maximum-depth audit using every tool (~30-45 min, ~$1.00)
  /technical-audit <url>              Technical SEO focus — crawl, index, security, CWV (~10-20 min, ~$0.25)
  /speed-check <url>                  Performance & Core Web Vitals only (~3-5 min, FREE)
  /geo-analysis <url>                 AI search optimization — citability, llms.txt (~10-15 min, FREE)
  /page-analysis <url>                Deep single-page analysis (~5-10 min, FREE)

COMPETITIVE
  /competitor-seo <domain>            Bulk competitor comparison — authority, keywords, gaps (~15-20 min, ~$1.50)

PRODUCT PAGES
  /product-page-audit <url>           Audit against 16-step SOP (~10-15 min, ~$0.50)
  /product-page-spec <url>            Generate full SEO spec — keywords, meta, schema (~10-15 min, ~$0.50)
  /product-page-report <url>          Full pipeline → print-ready PDF proposal (~45-75 min, ~$2.50)

REPORTS
  /generate-seo-report <domain>       Client-facing 7-page PDF audit report (~45-75 min, ~$3.00)

HELP
  /seo-help                           This directory
  /<any-command> help                  Detailed help for that command

TIP: All commands run fully autonomously. Just provide the domain/URL and let it run.
     Competitors are auto-discovered if not provided.
     All output is saved to projects/{project}/research/seo/
```
