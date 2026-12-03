---
title: "seo-turbo vs Ratchet (2026): Skill Pack vs Rule Enforcer"
description: "Hands-on Windows test of BoxiBoxi/seo-turbo (12 SEO skills + Wriai MCP) vs itsthecsguy/ratchet (3.3 MiB Rust skill linter & PreToolUse hook enforcer)."
tool_a_slug: "seo-turbo"
tool_b_slug: "ratchet"
winner_summary: "Choose BoxiBoxi/seo-turbo for turnkey SEO audit, research, and publishing skills; choose itsthecsguy/ratchet to lint SKILL.md files and block forbidden agent commands before execution."
publish_date: 2026-12-03
faqs:
  - question: "Do BoxiBoxi/seo-turbo and itsthecsguy/ratchet solve the same problem?"
    answer: "No. BoxiBoxi/seo-turbo is a 12-skill SEO workflow suite covering audits, keywords, outlines, and CMS publishing via optional Wriai MCP, whereas itsthecsguy/ratchet is an offline 3.3 MiB Rust binary that lints markdown skills and enforces deterministic PreToolUse hooks across coding agents."
  - question: "Does BoxiBoxi/seo-turbo cost money to run in Claude Code or Antigravity?"
    answer: "Installing the 12 MIT-licensed skills and running them with your agent's built-in web search is free. Connecting the optional Wriai HTTP MCP server for Google Ads keyword volume, Search Console data, and automated CMS publishing requires a paid WRIAI_API_KEY starting from $0.99."
  - question: "Can Ratchet actually lint BoxiBoxi/seo-turbo's SKILL.md files?"
    answer: "Yes. Running ratchet.exe lint directly inside the freshly cloned seo-turbo repository on Windows scanned all 12 SKILL.md files cleanly, confirming zero stale file or script references while classifying 15 prose workflow instructions as judgment claims rather than deterministic shell hooks."
  - question: "Which coding agents work with Ratchet and seo-turbo?"
    answer: "Ratchet natively configures hooks across 9 harnesses: Claude Code, Antigravity, Codex CLI, Cursor, Gemini CLI, Amp, GitHub Copilot CLI, OpenCode, and Windsurf. BoxiBoxi/seo-turbo ships a Claude Code plugin, zip packages for Claude.ai, and skill folders compatible with Codex, Antigravity, and Cursor."
---

Every developer working with `SKILL.md` files runs into two distinct problems. Either you need **domain skills** that teach an agent an end-to-end production workflow, or you need **deterministic enforcement** so your agent actually obeys the markdown rules you wrote.

`BoxiBoxi/seo-turbo` (`v0.2.0`) and `itsthecsguy/ratchet` (`v0.1.5`) sit at opposite ends of that `SKILL.md` ecosystem. I cloned both repositories on a Windows 11 laptop (`Node.js v24.14.0`), executed `seo-turbo`'s skill-sync and packaging scripts, installed `ratchet`'s SHA-256-verified Windows binary, and ran `ratchet lint` directly across both codebases.

> [!IMPORTANT]
> **TL;DR Verdict:** Pick [`BoxiBoxi/seo-turbo`](/tool/seo-turbo/) if you want **12 ready-to-run SEO skills** for audits, keyword research, outlines, and publishing. Pick **`itsthecsguy/ratchet`** if you want an **offline Rust CLI** that typechecks `CLAUDE.md` / `SKILL.md` files and blocks forbidden commands before they run.

## 7-Axis Architecture & Windows Verification Matrix

| Benchmark Axis | `BoxiBoxi/seo-turbo` (`v0.2.0`) | `itsthecsguy/ratchet` (`v0.1.5`) |
| :--- | :--- | :--- |
| **1. Core Layer** | `12`-skill SEO workflow pack + `39`-tool Wriai HTTP MCP | `SKILL.md`/`CLAUDE.md` linter + `PreToolUse` hook enforcer |
| **2. Runtime & Binary Size** | Markdown skills (`0` runtime deps) + optional Node maintainer scripts | Single compiled Rust binary (`3,461,120` bytes / `~3.30 MiB`) |
| **3. Install & Harnesses** | Claude Code plugin, Claude.ai zips, `.agents/skills/` (Codex, Antigravity) | PowerShell/Homebrew/`cargo`; wires `9` agent harnesses automatically |
| **4. Determinism vs. Guidance** | Pure LLM workflow instructions (`0` deterministic hook rules) | Lexes `sh`/`cmd`/`pwsh` & file writes across `4` levels (`shadow`–`enforce`) |
| **5. Live Test Results** | `sync-shared.mjs` copied `34` files; `build-zips.mjs` built `12` zips | `ratchet test` passed `5/5` rules (`24` fixtures); `try` flagged `pnpm-only` |
| **6. External API & Cost** | Free web-search tier; optional Wriai API (`WRIAI_API_KEY`, from `$0.99`) | `100%` free and offline; zero cloud keys or telemetry required |
| **7. License & Stars** | MIT License (`© Wriai`), `41` GitHub stars | MIT License, `373` GitHub stars |

## Setup Friction & Local Installation on Windows

`BoxiBoxi/seo-turbo` does not compile anything because its core product is structured Markdown (`skills/*/SKILL.md`) paired with shared reference guides (`shared/references/`). Running `node scripts/sync-shared.mjs` copied `34` reference files across all `12` skills cleanly on Windows, and `node scripts/build-zips.mjs` packaged all `12` upload-ready `.zip` archives into `dist/` without installing a single npm package.

![BoxiBoxi/seo-turbo sync-shared.mjs and build-zips.mjs building 12 skill archives](/screenshots/seo-turbo/shot_1_install.webp)
*Figure 1: `BoxiBoxi/seo-turbo` v0.2.0 syncing 34 reference files and compiling 12 Claude.ai skill archives with zero npm dependencies.*

`itsthecsguy/ratchet` ships as a compiled Rust workspace (`7` crates, Rust `1.82+`), yet Windows developers do not need Cargo installed. Running the official `scripts/install.ps1` installer downloaded `ratchet-v0.1.5-x86_64-pc-windows-msvc.zip`, verified `SHA256SUMS.txt`, and dropped a `3.46 MB` (`3,461,120`-byte) `ratchet.exe` binary that booted immediately with `ratchet 0.1.5` and `23` CLI subcommands.

![itsthecsguy/ratchet v0.1.5 SHA-256 verified Windows PowerShell binary install](/screenshots/ratchet/shot_1_install.webp)
*Figure 2: `itsthecsguy/ratchet` v0.1.5 installed via SHA-256-verified PowerShell release script on Windows x86_64.*

> [!TIP]
> You can isolate `ratchet` into a project-local folder during evaluation by setting `$env:RATCHET_INSTALL_DIR` before running `scripts/install.ps1`.

## Configuration: Remote Wriai HTTP MCP vs. Local `rule` Blocks

The two tools wire into AI coding agents in fundamentally different ways. `seo-turbo` connects optional paid data—Google Ads volumes, Google Search Console traffic, Core Web Vitals, and WordPress/Shopify publishing—through a Streamable HTTP MCP endpoint (`https://api.wriai.com/mcp`) documented in `.mcp.json` with `39` cataloged tools (`1,000 credits ≈ $0.01`).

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
*Figure 3: `BoxiBoxi/seo-turbo` sanitized Streamable HTTP configuration and free vs. credit-metered Wriai MCP tools.*

Ratchet rejects remote servers and LLM middleware altogether. Instead, you embed declarative ` ```rule ` blocks inside `SKILL.md` or `.ratchet/checks.yaml` (`when: run`, `level: enforce`, `deny: npm *, npx *, yarn *`, `use: npx => pnpm dlx {{args}}`), and `ratchet setup` wires native `PreToolUse` / `PostToolUse` hooks across `9` coding harnesses.

![itsthecsguy/ratchet deterministic rule block and lint output](/screenshots/ratchet/shot_2_config.webp)
*Figure 4: `itsthecsguy/ratchet` declarative `rule` block syntax and `ratchet lint` catching unchecked prose claims (`W102`).*

> [!WARNING]
> Connecting Wriai inside `seo-turbo` invokes metered cloud tools (`500`–`5,000+` credits per audit or generated article), so review the built-in credit estimates carefully before confirming high-volume runs.

## Live Cross-Test: Running Ratchet Directly Inside `seo-turbo`

To see how both tools interact in practice, I executed `ratchet.exe lint` inside both cloned repositories. Inside `ratchet_repo`, `ratchet lint` checked `5` rules across `24` fixtures, flagged `warning[W102]` on two unchecked prose claims in `examples/ts-service/.claude/skills/ts-service/SKILL.md` (`"Always use pnpm."` and migration append rules), and passed `ratchet test` (`5 passed · 0 failed`). Running `ratchet try "npm install lodash"` matched `pnpm-only` immediately and returned `fix: pnpm install lodash`, while `ratchet try "pnpm add lodash"` returned `allow`.

![itsthecsguy/ratchet passing 5/5 fixture tests and dry-run try command](/screenshots/ratchet/shot_3_output.webp)
*Figure 5: Live Windows verification of `ratchet test` (`5 passed`) and `ratchet try` blocking `npm` in favor of `pnpm`.*

Next, I ran `ratchet.exe lint` inside `seo-turbo_repo` across all `12` SEO skill files. Ratchet reported `0 rules, 0 examples run, 15 unchecked claims, 0 stale references`—confirming that `seo-turbo`'s internal file paths (`references/wriai-connection.md`, `references/output-formats.md`) are `100%` valid while classifying its editorial SEO instructions cleanly as prose/judgment rather than deterministic hooks.

![Ratchet lint cross-audit inside BoxiBoxi/seo-turbo finding zero stale references](/screenshots/seo-turbo/shot_3_output.webp)
*Figure 6: Cross-auditing `BoxiBoxi/seo-turbo` with `ratchet.exe lint` confirms zero broken file references across all 12 skills.*

## Security, Approval Gates & CI Rollout Differences

Security and human-in-the-loop control look completely different across these two repositories. `BoxiBoxi/seo-turbo` enforces workflow safety through explicit prompt-level approval gates inside its `SKILL.md` files: any remote step estimated above `5,000` credits asks first, and CMS publishing, Google Indexing submissions, or social cross-posting always show a preview before acting.

`itsthecsguy/ratchet` implements hard technical guardrails inside the harness runtime rather than relying on model memory. Its shell lexer inspects `sh -c`, `cmd /c`, `pwsh -Command`, pipes, redirects, and `git -C` prefixes before execution. If an agent tries to read a protected secret path (`when: read`), write forbidden patterns (`when: write`), or skip tests (`no-test-skip`), Ratchet intercepts the call locally and hands back a structured denial (under `600` bytes) with a concrete `fix:` hint.

Teams rolling out Ratchet on existing repositories can start in `shadow` or `warn` level (`ratchet setup --level warn`), inspect `ratchet status` and `events.jsonl` hits, and promote verified checks to `enforce` (`ratchet promote <id>`) or wire Git pre-commit hooks (`ratchet git-hook`) and GitHub Actions (`ratchet ci`).

## Decision Matrix: Which Should You Install?

- **Install `BoxiBoxi/seo-turbo` if** you want an opinionated, answer-first SEO workflow inside Claude Code, Antigravity, or Codex—especially if you also want optional Search Console, keyword volume, and CMS publishing via Wriai MCP. Browse more [Dev Workflows](/category/dev-workflows/) or read our [`BoxiBoxi/seo-turbo` full review](/tool/seo-turbo/).
- **Install `itsthecsguy/ratchet` if** your team maintains `CLAUDE.md`, `AGENTS.md`, or `SKILL.md` files and wants to catch dead globs (`W108`), stale script paths (`W103`), and forbidden shell commands deterministically at ~`3.3 MiB` offline.
- **Pair them together** when building custom internal agent skill packs: author domain workflows modeled on `seo-turbo`'s clean shared-reference structure, then run `ratchet lint` in CI so broken relative links and stale script references never slip into main.
