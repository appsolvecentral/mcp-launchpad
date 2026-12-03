---
title: "mocasus/unprompted Review (2026): Setup, CLI Benchmarks & Verdict"
description: "Hands-on Windows test of mocasus/unprompted v3.2.0: 25-rule AI slop audit, WCAG 2.2 contrast solver, 5-tool MCP server, and deterministic auto-fixer."
tool_name: "mocasus/unprompted"
tagline: "Zero-dependency anti-slop UI linter, WCAG 2.2 solver, and 5-tool Stdio MCP server."
repo_url: "https://github.com/mocasus/unprompted"
install_cmd: "npx --yes github:mocasus/unprompted mcp"
license: "MIT"
category: "ui-linters"
supported_clients:
  - "Antigravity"
  - "Claude Code"
  - "Cursor"
  - "Gemini CLI"
  - "Codex"
  - "OpenCode"
test_environment: "Windows Laptop (Node.js v24.14.0)"
verdict_score: 94
launch_date: 2026-12-03
featured: true
screenshots:
  - "/screenshots/unprompted/shot_1_install.webp"
  - "/screenshots/unprompted/shot_2_config.webp"
  - "/screenshots/unprompted/shot_3_output.webp"
faqs:
  - question: "Does mocasus/unprompted require an API key or GPU?"
    answer: "No. It runs 100% locally on Node.js >= 20 with zero external npm dependencies, zero API keys, and no GPU requirement."
  - question: "Which AI coding agents work with unprompted?"
    answer: "The CLI --agents flag supports 18 clients, including antigravity, claude, codex, cursor, gemini-cli, opencode, cline, copilot, and windsurf, plus a standard Stdio MCP server."
  - question: "Can I export design tokens directly to Tailwind v4 or shadcn/ui?"
    answer: "Yes. Run npx github:mocasus/unprompted init-design --archetype ledger --format tailwind or --format shadcn to scaffold CSS variables for any of the six archetypes."
---

Ask an AI coding agent to build a SaaS hero section without strict design guardrails, and you get the same template every time. Purple-to-pink gradient headings. Floating blur orbs. Three identical rounded cards filled with buzzwords like "next-generation" and "game-changing."

`mocasus/unprompted` (`v3.2.0`) attacks that exact problem with deterministic rules instead of vague prompt advice. I cloned the repository on a Windows 11 laptop (`Node.js v24.14.0`, `npm 11.9.0`) and ran its CLI diagnostics, test suite, WCAG 2.2 contrast solver, Stdio MCP server, and auto-fix gates directly against its sample TSX fixtures. Everything executed offline in under four seconds with zero external npm packages installed.

## Quick Specs & Windows Test Summary

| Specification | Verified Value |
| :--- | :--- |
| **Repository** | `https://github.com/mocasus/unprompted` |
| **Package / Version** | `unprompted-ai` (`v3.2.0`) |
| **License & Cost** | MIT License — 100% Free & Open Source (No API Key Required) |
| **Runtime** | Node.js `>= 20.0.0` (0 external npm dependencies) |
| **Rules & Archetypes** | 40 anti-slop rules (`U-01`–`U-40`) across 7 skills; 6 WCAG design archetypes |
| **CLI & MCP Gates** | 25-rule `audit` scanner, `fix` auto-fixer, WCAG 2.2 `contrast` solver, 5-tool Stdio MCP |
| **Supported Clients** | 18 `--agents` targets (`antigravity`, `claude`, `codex`, `cursor`, `gemini-cli`, etc.) |
| **Test Environment** | Windows 11 Laptop (Lightweight CLI/MCP — no GPU required) |
| **Verdict Score** | `94/100` (Verified Live) |

## First-Hand Setup & Local Diagnostics on Windows

Installation requires zero external npm dependencies, which immediately removes supply-chain bloat and flaky native compilation on Windows. You can launch the interactive setup wizard via `npx github:mocasus/unprompted`, install skills via `npx skills add mocasus/unprompted`, or install natively in Antigravity with `agy plugin install https://github.com/mocasus/unprompted`.

When I ran `node ./cli/index.mjs doctor` inside the cloned repository directory on Windows, the CLI scanned my local environment immediately without hanging on shell differences. It detected six installed coding clients (`antigravity`, `claude`, `codex`, `cline`, `opencode`, and `gemini-cli`), reported the active `ask` session mode, and noted that no project `DESIGN.md` existed yet in the working directory.

Next, running `npm test` executed `node ./test/run-tests.mjs` and passed all 13 verification checks in under four seconds. Those automated checks cover manifest version synchronization across 21 files, `agentskills.io` frontmatter validation, Tailwind v4 `@theme` and `shadcn/ui` token generation across all six built-in archetypes, and live JSON-RPC handling for the Stdio MCP server.

### Six Built-In Design Archetypes & Workflow Modes

Rather than letting AI coding agents invent inconsistent palettes and font pairings per component, `unprompted` scaffolds a deterministic `DESIGN.md` contract via `init-design --archetype <id>`:

- **`atelier` & `press`:** Editorial serif pairings built for D2C storefronts, technical blogs, and documentation sites.
- **`ledger` & `instrument`:** Tabular monospace and crisp dark or mineral-paper palettes designed for B2B SaaS, billing dashboards, and developer CLIs.
- **`nordic` & `brutalist`:** Minimalist single-canvas layouts or sharp `0px`-radius exposed-grid launches.

You can switch between `during` mode (which appends the `UNPROMPTED DELIVERY GATE` checklist to substantive agent turns) and `after` mode (which audits existing files with `[U-xx] file:line` citations before edits are finalized). In practice, `during` mode works best on greenfield features while `after` mode fits pre-merge cleanup on inherited repositories.

## Copy-Paste `mcp_config.json` & 5-Tool Stdio MCP Server

To let AI coding agents invoke these checks mid-turn without manual terminal prompts, `unprompted` ships a 5-tool Stdio MCP server (`./mcp/server.mjs`). Drop this sanitized block into your `mcp_config.json` for Antigravity, Claude Code, Cursor, or Gemini CLI:

```json
{
  "mcpServers": {
    "unprompted": {
      "command": "npx",
      "args": ["--yes", "github:mocasus/unprompted", "mcp"]
    }
  }
}
```

Once connected over Stdio, the server exposes five focused tools with compact parameter schemas:

1. `unprompted_audit` — executes the 25-rule static scanner on a target file or directory and returns structured `[U-xx] file:line` diagnostics.
2. `unprompted_contrast` — calculates WCAG 2.2 contrast ratios and proposes hue-preserving AA (`4.5:1`) and AAA (`7.0:1`) hex fixes.
3. `unprompted_validate_design` — validates a project's `DESIGN.md` structure and archetype token definitions.
4. `unprompted_init_design` — generates `DESIGN.md`, Tailwind v4 `@theme` CSS variables, or `shadcn/ui` theme tokens.
5. `unprompted_fix` — applies deterministic safe code fixes or returns a dry-run diff preview.

### Testing the Hue-Preserving WCAG 2.2 Contrast Solver

Most linters report contrast failures without offering a usable replacement color. `unprompted` solves that right in the CLI. I tested `node ./cli/index.mjs contrast --fg "#8e96a4" --bg "#f6f3ec"`. That muted grey-on-cream pair scored `2.69:1`, failing both AA and AAA thresholds. The solver immediately returned `#666f7f` (`4.57:1`) for AA compliance and `#4c525e` (`7.08:1`) for AAA compliance while keeping the original slate hue intact instead of snapping to generic `#000000`.

## Live Slop Audit & Auto-Fix Stress Test

To verify detection accuracy, I ran `node ./cli/index.mjs audit ./test --strict` against the repository's sample TSX fixtures. On `test/fixtures/bad-ai-slop.tsx`, the scanner flagged `17 error(s)` and `21 warning(s)`, assigned a score of `0 / 100 (Grade F)`, and exited non-zero for CI enforcement.

Representative catches included:
- `SLOP-COL-001 (U-01)`: Default indigo/purple/pink gradient hero styling.
- `SLOP-CPY-001 (U-06)`: Banned marketing clichés such as `"next-generation"` and `"game-changing"`.
- `SLOP-A11Y-001 (U-10)`: Stripped focus outlines lacking a `:focus-visible` ring.
- `SLOP-MOB-002 (U-24)`: Brittle `100vh` / `h-screen` viewport shells instead of `min-h-dvh`.
- `SLOP-MOT-001` & `SLOP-MOT-002`: Unbounded animations missing `prefers-reduced-motion` media queries.

Next, running `node ./cli/index.mjs fix ./test/fixtures/bad-ai-slop.tsx --dry-run` proposed `11 fix(es)` across six rule IDs (`SLOP-COD-001`, `SLOP-CPY-002`, `SLOP-MOB-002`, `SLOP-A11Y-001`, `SLOP-MOT-001`, `SLOP-MOT-002`). Finally, auditing `test/fixtures/clean-crafted-ui.tsx --gate` returned `100/100 Grade A` with `Verdict: PASS`.

## Honest Limitations & Windows/Linux Gotchas

Although `mocasus/unprompted` earned a `94/100` Verdict Score in our testing lab, it has three practical limits worth knowing upfront:

1. **Auto-fix only handles deterministic patterns:** On `bad-ai-slop.tsx`, `fix --dry-run` repaired 11 safe CSS, accessibility, and comment defects. It cannot rewrite your grid architecture or replace generic marketing copy—you still need a real `DESIGN.md` and authentic product writing.
2. **Strict mode fails CI on warnings:** Passing `--strict` in pre-commit hooks (`init-hook`) returns a non-zero exit code even on advisory warnings such as `SLOP-TYP-001`. Start with standard `audit` before enabling `--strict` in CI.
3. **Node.js 20+ minimum floor:** `package.json` enforces `node >= 20.0.0`. Older Ubuntu LTS or Windows setups stuck on Node 18 will fail on startup until upgraded via `nvm` or `winget`.

## Final Verdict

For developers building web interfaces with Antigravity, Claude Code, Cursor, or Gemini CLI, `mocasus/unprompted` is one of the fastest, cleanest zero-dependency guardrails available. It turns subjective UI taste into sub-second CLI checks and a lightweight 5-tool MCP server that runs identically on Windows and Linux without an API key.
