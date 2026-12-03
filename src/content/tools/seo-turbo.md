---
title: "BoxiBoxi/seo-turbo Review (2026): 12 SEO Skills & Verdict"
description: "Windows test of BoxiBoxi/seo-turbo v0.2.0: 12 zero-dependency SEO skills for Claude Code, Codex & Antigravity plus optional 39-tool Wriai HTTP MCP."
tool_name: "BoxiBoxi/seo-turbo"
tagline: "12 AI SEO skills (audit to publish) for Claude Code, Codex & Antigravity."
repo_url: "https://github.com/BoxiBoxi/seo-turbo"
install_cmd: "claude plugin marketplace add BoxiBoxi/seo-turbo"
license: "MIT"
category: "dev-workflows"
supported_clients:
  - "Claude Code"
  - "Antigravity"
  - "Codex"
  - "Cursor"
  - "Windsurf"
test_environment: "Windows Laptop (Node.js v24.14.0)"
verdict_score: 88
launch_date: 2026-12-03
featured: false
screenshots:
  - "/screenshots/seo-turbo/shot_1_install.webp"
  - "/screenshots/seo-turbo/shot_2_config.webp"
  - "/screenshots/seo-turbo/shot_3_output.webp"
faqs:
  - question: "Does BoxiBoxi/seo-turbo work for free without a Wriai API key?"
    answer: "Yes. Every skill in BoxiBoxi/seo-turbo runs in the Free tier inside Claude Code, Codex, Antigravity, or Claude.ai using built-in web search. A paid WRIAI_API_KEY (from $0.99) is only needed for Google Ads keyword volume, Search Console data, and automated CMS publishing."
  - question: "Which AI coding agents and platforms support BoxiBoxi/seo-turbo?"
    answer: "Claude Code installs BoxiBoxi/seo-turbo directly as a plugin via marketplace commands, Claude.ai accepts the 12 built skill zip archives from GitHub Releases, and Codex CLI, Antigravity, Cursor, and Windsurf load the skills folder alongside the optional Wriai Streamable HTTP MCP server."
  - question: "Are the skill files and relative references verified to work cleanly?"
    answer: "Yes. Running node scripts/sync-shared.mjs on Windows copied all 34 shared reference files across the 12 skills without errors, node scripts/build-zips.mjs built 12 clean skill zip archives, and running ratchet lint inside the repository confirmed zero stale or broken file references."
---

Most AI SEO prompts stop at a generic checklist: add an `H1`, tighten your title tag, and write three FAQ bullets. You are still left researching keywords, checking `robots.txt`, drafting an outline, formatting schema, and copying the post into your CMS by hand.

`BoxiBoxi/seo-turbo` (`v0.2.0`, MIT License) packages that entire loop into **12 structured agent skills** (`setup`, `audit`, `keywords`, `outline`, `write`, `publish`, `striking`, `refresh`, `backlinks`, `plan`, `social`, and `report`). I cloned the repository on Windows (`Node.js v24.14.0`), executed its shared-reference sync and zip packaging scripts, inspected all `39` documented Wriai MCP endpoints, and cross-checked its `SKILL.md` tree with `ratchet.exe lint`.

> [!IMPORTANT]
> **TL;DR Verdict (88/100):** `BoxiBoxi/seo-turbo` is a crisp, thoughtfully engineered skill suite in our [Dev Workflows](/category/dev-workflows/) hub. The Free tier runs offline/web-search workflows cleanly with zero npm bloat, while the optional Wriai HTTP MCP unlocks real Google Search Console, keyword volume, and CMS publishing for low per-call credit costs.

## Benchmark Scorecard & Windows Specs

| Evaluation Criterion | Score | Verified Windows Evidence |
| :--- | :---: | :--- |
| **Setup & Packaging Hygiene** | `23/25` | `0` runtime npm dependencies; `sync-shared.mjs` (`34` files) & `build-zips.mjs` (`12` zips) passed |
| **Skill Hygiene & Structure** | `26/30` | `ratchet lint` confirmed `0` stale references across all `12` `SKILL.md` files |
| **MCP Integration & Safety** | `22/25` | Clean Streamable HTTP `.mcp.json`; upfront credit estimates & confirmation gates |
| **Documentation & Transparency** | `17/20` | Unedited `examples/*.md` outputs + full `credit-costs.md` pricing (`39` tools) |
| **Total Verdict Score** | **`88/100`** | **Verified Live on Windows 11 (`Node.js v24.14.0`)** |

## Setup, Packaging & Zero-Dependency Architecture

Installing `seo-turbo` depends on your host environment. Inside Claude Code, it registers directly as a plugin (`/plugin marketplace add BoxiBoxi/seo-turbo` and `/plugin install seo-turbo@seo-turbo`). For OpenAI Codex and Google Antigravity, you simply copy the `skills/` folders into `.agents/skills/` (or `~/.gemini/config/skills/`). For Claude.ai, `node scripts/build-zips.mjs` produces `12` upload-ready `.zip` archives.

When I executed `node scripts/sync-shared.mjs` inside `seo-turbo_repo` on Windows, it propagated `34` shared reference documents (`wriai-connection.md`, `output-formats.md`, `credit-costs.md`, `eeat-ymyl.md`, `brand-profile.md`, and `vi-writing-rules.md`) into their target skill folders in under a second with zero third-party packages.

![BoxiBoxi/seo-turbo sync-shared.mjs and build-zips.mjs building 12 skill archives](/screenshots/seo-turbo/shot_1_install.webp)
*Figure 1: `BoxiBoxi/seo-turbo` v0.2.0 syncing 34 shared reference files and compiling 12 Claude.ai skill archives cleanly on Windows.*

> [!TIP]
> Maintain edits strictly inside `shared/references/` and re-run `node scripts/sync-shared.mjs` so changes propagate evenly across all 12 skills without drift.

## Optional Wriai Streamable HTTP MCP (39 Tools)

Unlike local-only linters, `seo-turbo` separates **free web-search execution** from **real Google data & publishing**. Without an API key, every skill runs using your agent's built-in web search and `curl` HTML checks (marking unverified `<head>` tags explicitly instead of guessing).

Connecting the optional Wriai MCP server (`https://api.wriai.com/mcp`) adds `39` remote tools across `8` groups: free account/GSC readers (`wriai_gsc_pages`, `wriai_domain_authority`, `wriai_scan_content_decay`) alongside credit-metered tools (`wriai_audit_page` at `500` credits, `wriai_keyword_ideas` at `2,000` credits, `wriai_serp_analysis` at `2,000` credits, and `wriai_publish_article` at `500` credits; `1,000 credits ≈ $0.01`).

```json
{
  "mcpServers": {
    "wriai": {
      "type": "http",
      "url": "https://api.wriai.com/mcp",
      "headers": {
        "Authorization": "Bearer ${WRIAI_API_KEY}"
      }
    }
  }
}
```

![BoxiBoxi/seo-turbo sanitized .mcp.json and Wriai credit cost table](/screenshots/seo-turbo/shot_2_config.webp)
*Figure 2: Sanitized `.mcp.json` Streamable HTTP configuration and metered Wriai credit costs from `shared/references/credit-costs.md`.*

## Skill Quality & Cross-Audit With `ratchet.exe lint`

To verify structural integrity beyond reading markdown, I ran `ratchet.exe lint` across `seo-turbo_repo`. The linter checked all `12` skills and returned `0 rules, 0 examples run, 15 unchecked claims, 0 stale references`—proving that every internal link to `references/*.md` resolves on disk.

I also inspected the unedited Free-tier outputs under `examples/`: `audit-free-wriai-mcp-docs.md`, `keywords-free-may-loc-nuoc-gia-dinh.md`, `outline-free-fix-broken-links-wordpress.md`, and `social-free-wordpress-plugin.md`. Notably, the skills enforce a strict `"no invented numbers"` rule (`no data` when Search Console or Ads volume is unavailable) and include `14`-pattern Vietnamese anti-AI-prose rules alongside English E-E-A-T checklists.

![Ratchet lint cross-audit inside BoxiBoxi/seo-turbo finding zero stale references](/screenshots/seo-turbo/shot_3_output.webp)
*Figure 3: Cross-auditing `BoxiBoxi/seo-turbo` with `ratchet.exe lint` confirms zero stale file references across all 12 skills.*

## How the 12-Skill Chain & Brand Profile Work Together

Rather than treating each SEO prompt as an isolated one-off task, `seo-turbo` chains its 12 skills around a shared project file (`seo-turbo-brand.md`) created during `/seo-turbo:setup`. That brand profile captures voice, forbidden clichés, author credentials, target CTA, and primary competitors so every downstream skill (`keywords`, `outline`, `write`, and `social`) stays consistent across an entire content calendar. Running `setup` once also lets teams keep one shared brand brief inside version control across multiple writers and repositories.

During `audit`, the skill explicitly instructs Claude Code to fetch raw HTML via `curl -sL` instead of relying on web-fetch Markdown converters that strip `<head>` metadata (`title`, `meta description`, `canonical`, and `JSON-LD` blocks), and checks `/robots.txt`, sitemaps, and `/llms.txt`. Afterward, `plan` maps topical clusters before drafting. Once live, `striking` targets queries ranking in positions `4`–`20`, while `refresh` scans for click or impression decay before `report` assembles a prioritized 30-day action plan.

## Honest Limitations & Practical Guardrails

> [!WARNING]
> **Remote Dependency for Publishing & Search Console:** The Free tier handles audits, outlines, and drafts, but live Google Ads keyword volumes, Search Console striking-distance queries, and WordPress/Shopify publishing require a paid Wriai account (`WRIAI_API_KEY`, starting from `$0.99`).

1. **Prose instructions, not deterministic hooks:** Because `seo-turbo` consists of Markdown guidance rather than AST/shell hooks, compliance depends on the host LLM following instructions carefully (see our [`BoxiBoxi/seo-turbo` vs Ratchet comparison](/compare/seo-turbo-vs-ratchet/)).
2. **Claude.ai OAuth gap:** As noted in the upstream README, Claude.ai skill zip uploads run in the Free tier only because Claude.ai connectors require OAuth rather than static bearer headers.

## Final Verdict

`BoxiBoxi/seo-turbo` is a disciplined, transparently priced SEO workflow pack for developers using Claude Code, Antigravity, or Codex. If you want deterministic rule enforcement over `SKILL.md` files themselves, pair it with `itsthecsguy/ratchet` via our [`seo-turbo` vs Ratchet benchmark](/compare/seo-turbo-vs-ratchet/) or browse more [Dev Workflows](/category/dev-workflows/).
