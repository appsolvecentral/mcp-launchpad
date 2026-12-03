---
title: "itsthecsguy/ratchet Review (2026): Deterministic AI Hooks"
description: "Windows verification of itsthecsguy/ratchet v0.1.5: 3.3 MiB Rust CLI that lints SKILL.md files and enforces PreToolUse agent rules across 9 harnesses."
tool_name: "itsthecsguy/ratchet"
tagline: "3.3 MiB Rust linter & PreToolUse hook enforcer for CLAUDE.md, AGENTS.md, and SKILL.md."
repo_url: "https://github.com/itsthecsguy/ratchet"
install_cmd: "irm https://raw.githubusercontent.com/itsthecsguy/ratchet/main/scripts/install.ps1 | iex"
license: "MIT"
category: "cli-coding-agents"
supported_clients:
  - "Claude Code"
  - "Antigravity"
  - "Codex CLI"
  - "Cursor"
  - "Gemini CLI"
  - "Windsurf"
  - "OpenCode"
test_environment: "Windows 11 Laptop (3.3 MiB Native Rust Binary)"
verdict_score: 93
launch_date: 2026-12-03
featured: true
screenshots:
  - "/screenshots/ratchet/shot_1_install.webp"
  - "/screenshots/ratchet/shot_2_config.webp"
  - "/screenshots/ratchet/shot_3_output.webp"
faqs:
  - question: "How does itsthecsguy/ratchet differ from standard Markdown instruction files?"
    answer: "Plain markdown guidelines depend entirely on the LLM remembering to obey them across long context windows. Ratchet embeds explicit YAML rule blocks inside CLAUDE.md, AGENTS.md, and SKILL.md, compiles them deterministically offline, and intercepts violating commands via PreToolUse hooks before execution."
  - question: "Which coding agents does ratchet support natively out of the box?"
    answer: "Running ratchet wire configures native PreToolUse and session lifecycle hooks automatically across all nine supported agent harnesses: Claude Code, Antigravity, Codex CLI, Cursor, Gemini CLI, Amp, GitHub Copilot CLI, OpenCode, and Windsurf, alongside standard Git pre-commit hooks and continuous integration lint checks."
  - question: "Does ratchet require Rust, Cargo, cloud API keys, or heavy runtime dependencies?"
    answer: "No. On Windows, running the official PowerShell install script automatically checked SHA-256 digests and dropped a standalone 3,461,120-byte native executable cleanly onto disk with zero Cargo, Node.js, Python, or cloud API keys needed for local skill linting and deterministic hook enforcement."
---

Every developer team writing `CLAUDE.md`, `AGENTS.md`, or `SKILL.md` eventually hits the same reliability ceiling: once an agent session crosses thirty tool calls, soft prose rules like *"Always use `pnpm`, never `npm`"* quietly evaporate from model attention.

[`itsthecsguy/ratchet`](https://github.com/itsthecsguy/ratchet) (`v0.1.5`, MIT License, `373` GitHub stars) turns prose markdown guardrails into machine-enforced contracts. I installed its prebuilt Windows binary (`3,461,120` bytes) via its SHA-256-verified installer, executed `ratchet lint`, `ratchet test`, and `ratchet try` live against its TypeScript service example and external skill packs, and ranked it inside our [CLI Coding Agents](/category/cli-coding-agents/) directory.

> [!IMPORTANT]
> **TL;DR Verdict (93/100):** `itsthecsguy/ratchet` is an essential deterministic safety layer in our [CLI Coding Agents](/category/cli-coding-agents/) hub. A single `~3.30 MiB` offline Rust binary lints broken skill references (`W103`/`W105`), lexes `sh`/`cmd`/`pwsh` invocations across four enforcement levels, and intercepts forbidden tool calls before they run.

## Benchmark Scorecard & Windows Lab Specs

| Evaluation Criterion | Score | Verified Windows Evidence |
| :--- | :---: | :--- |
| **Binary Install & Portability** | `24/25` | Official `install.ps1` SHA-256 checked & installed `ratchet.exe v0.1.5` (`3.30 MiB`) |
| **Rule Engine & Shell Lexing** | `25/25` | `ratchet test` passed `5/5` rules (`24` fixtures); `try` blocked `npm install lodash` |
| **Skill Hygiene Linter** | `23/25` | Audited both `ratchet` (`0` stale refs) & external `BoxiBoxi/seo-turbo` (`12` skills) |
| **Agent Harness Coverage** | `21/25` | Built-in `9`-harness wiring (`Claude`, `Antigravity`, `Codex`, `Cursor`, `Gemini CLI`) |

## SHA-256 Windows Install & Zero-Dependency Binary

Even without `rustup` or `cargo` installed on the test laptop, running `scripts/install.ps1` fetched the release archive, validated its SHA-256 digest automatically, and dropped a clean native binary (`ratchet.exe`, `3,461,120` bytes) reporting `ratchet 0.1.5`.

Note one Windows installer caveat observed during setup: `install.ps1` appends your install directory directly to the user-level Windows `PATH` variable. Developers isolating sandboxes can pass `$env:RATCHET_INSTALL_DIR` cleanly to keep binaries self-contained.

![Ratchet v0.1.5 SHA-256 Windows binary installation and version check](/screenshots/ratchet/shot_1_install.webp)
*Figure 1: Official PowerShell installer verifying SHA-256 checksums and launching `ratchet.exe 0.1.5` (`3.30 MiB`) on Windows.*

## Authoring Deterministic `rule` Blocks Across `9` Agent Harnesses

Instead of inventing a separate JSON DSL away from team documentation, `ratchet` keeps executable policy right beside human explanation inside fenced `rule` code blocks inside `CLAUDE.md`, `AGENTS.md`, or `SKILL.md`:

````markdown
## pnpm-only
Always use pnpm. Never use npm, npx or yarn.

```rule
when: run
level: enforce
match: { command_head: ["npm", "npx", "yarn"] }
fix: "Use pnpm instead of npm/npx/yarn in this workspace."
```
````

Ratchet grades policies across four escalating levels (`shadow < warn < ask < enforce`), covering command execution (`when: run`), file modifications and regex pre-write content checks (`when: write`), secret read guards (`when: read`), MCP tool calls (`when: tool`), and test/diff gates. One command wires hook handlers across nine harnesses—Claude Code, Antigravity, Codex CLI, Cursor, Gemini CLI, Amp, Copilot CLI, OpenCode, and Windsurf—alongside Git pre-commit checks.

![Ratchet fenced rule configuration and 9-harness support overview](/screenshots/ratchet/shot_2_config.webp)
*Figure 2: Inline fenced `rule` syntax inside `CLAUDE.md`/`AGENTS.md` alongside native `9`-harness hook integration.*

> [!TIP]
> **Shadow Rollout Prevents Developer Friction:** Roll out new rules using `level: shadow` first to log simulated violations quietly during CI checks or live sessions, then flip to `level: enforce` once zero legitimate commands collide.

## Live Verification: `lint`, `test` (`24` Fixtures), & `try` Simulation

Running `ratchet` across three real workloads confirmed rock-solid Windows execution:

- **Self-Audit (`ratchet lint` inside `ratchet_repo`):** Returned `5 rules, 24 examples run, 6 unchecked claims, 0 stale references`.
- **Cross-Repo Audit (inside `BoxiBoxi/seo-turbo`):** Audited all `12` `SKILL.md` files (`0 rules, 15 unchecked claims, 0 stale references`), catching unchecked markdown prose claims automatically without false-positive link failures.
- **Fixture Matrix (`ratchet test` inside `examples/ts-service`):** Passed **`5/5` rules across `24` test examples** (`5 passed · 0 failed`).
- **Pre-Tool Interception (`ratchet try`):** Passing `"npm install lodash"` matched `shadow pnpm-only` (`fix: pnpm install lodash`), whereas `"pnpm add lodash"` immediately evaluated to **`allow`**.

![Live ratchet lint, ratchet test 5/5 pass, and ratchet try rule interception on Windows](/screenshots/ratchet/shot_3_output.webp)
*Figure 3: Live Windows CLI verification showing `ratchet test` (`5/5` passed), `lint` diagnostics, and `try` rule interception.*

## What `ratchet lint` Catches Before CI Breaks

Beyond runtime `PreToolUse` command blocking, `ratchet lint` solves an everyday maintenance problem inside fast-moving repositories: markdown skill instructions go stale faster than code. When you rename an npm script, delete a folder, or add contradictory lockfile rules across `CLAUDE.md` and `AGENTS.md`, `ratchet lint` emits structured diagnostics including bad frontmatter (`E006`), cross-file contradictions (`E005`, `W106`), dead globs (`W108`), stale script or file paths (`W103`), broken links (`W105`), and unchecked prose claims (`W102`).

In our Windows cross-check across `BoxiBoxi/seo-turbo` (`12` SEO skill files), `ratchet lint` verified zero broken relative links (`0 stale references`) while identifying `15` prose instructions (`W102`) that remain agent-discretion guidance unless paired with explicit deterministic `rule` blocks. Teams hardening security-sensitive pipelines can also opt into `on_opaque` and `fail_closed` configuration policies so unrecognized shell wrappers are blocked safely instead of bypassed silently.

## Honest Limitations & Quarantined Claims

> [!WARNING]
> **Quarantined Model Benchmark & Upstream Timing Claims:** Running deterministic `ratchet lint`, `test`, and `try` uses zero tokens or API keys; however, `ratchet test --models` (which invokes external LLMs live against rule fixtures) and upstream README claims (`~1.8 ms` hook latency / `36 ms` on a `35k`-file repo) were not re-measured on Windows.

Also remember that enforcing hooks relies on a host harness supporting lifecycle interception (`PreToolUse`, `PostToolUse`, or Git hooks); pure chat-window file uploads without shell hooks fall back to markdown guidance alone—a tradeoff explored directly in our [`BoxiBoxi/seo-turbo` vs Ratchet comparison](/compare/seo-turbo-vs-ratchet/).

## Final Verdict

`itsthecsguy/ratchet` solves the exact gap between written engineering standards and agent behavior at runtime. Whether you author custom skill packs, enforce package-manager hygiene, or block dangerous edits before an agent runs them, dropping this `3.3 MiB` offline Rust binary into your repository pays off immediately alongside the verified tools in our [CLI Coding Agents](/category/cli-coding-agents/) hub.
