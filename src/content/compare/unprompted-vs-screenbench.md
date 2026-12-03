---
title: "mocasus/unprompted vs ScreenBench: Benchmarks & Verdict"
description: "Windows 11 benchmark comparing mocasus/unprompted (0-dep linter, 5 MCP tools) vs ScreenBench (24 free mobile UI styles, visual workbench, 24 MCP tools)."
tool_a_slug: "unprompted"
tool_b_slug: "screenbench"
winner_summary: "Pick mocasus/unprompted for zero-dependency code linting, WCAG 2.2 contrast fixes, and CI gates; pick ScreenBench for multi-screen mobile prototyping with a live visual canvas."
publish_date: 2026-12-03
faqs:
  - question: "Do either mocasus/unprompted or ScreenBench require a GPU or paid API key?"
    answer: "No. Both run 100% locally on Node.js 20 or newer with zero GPU requirements. mocasus/unprompted uses zero external npm dependencies and works completely offline, while ScreenBench runs a local HTTP workbench and 24 free bundled UI systems offline with an optional Pro upgrade."
  - question: "Which tool actually catches broken focus rings, 100vh bugs, and low contrast in code?"
    answer: "mocasus/unprompted handles deterministic static source enforcement across React, Astro, and TSX files. Its 25-rule audit gate catches stripped focus rings (U-10), 100vh mobile viewport shells (U-24), and cliché copy, while its WCAG 2.2 contrast solver computes exact hue-preserving AA and AAA hex replacements."
  - question: "How does ScreenBench differ from a standard static design linter?"
    answer: "ScreenBench is a multi-screen visual workbench rather than a code linter. It pairs 24 free mobile UI style guides with a local browser canvas at port 4310 where you inspect 4-to-5-screen app flows side by side and click DOM elements to leave agent annotations."
  - question: "Can developers combine mocasus/unprompted and ScreenBench in one project?"
    answer: "Yes. Because both tools run over standard Stdio MCP in Antigravity, Claude Code, Cursor, and OpenAI Codex, you can prototype multi-screen layouts inside ScreenBench's visual canvas first and then run unprompted's audit gate on production components before shipping."
---

Ask an AI coding agent to build an interface without guardrails and two failures show up fast. Single screens look generic with purple gradients and `100vh` layout bugs. Multi-screen flows drift apart visually by the third page.

Both [`mocasus/unprompted`](/tool/unprompted/) (`v3.2.0`) and `xintu1314/screenbench` (`v0.2.5`) attack AI UI slop over the Model Context Protocol (MCP), yet they sit on opposite ends of the design workflow. I cloned both repositories on a Windows 11 laptop (`Node.js v24.14.0`, `npm 11.9.0`), executed their CLIs and Stdio MCP servers directly, and inspected ScreenBench's live local workbench in headless Chromium.

> [!IMPORTANT]
> **TL;DR Verdict:** Choose [`mocasus/unprompted`](/tool/unprompted/) (`94/100`) if you want a **zero-dependency static linter, WCAG 2.2 contrast solver, and strict CI delivery gate** for web apps. Choose **`xintu1314/screenbench`** if you are building **4–5 screen mobile app prototypes** and want a local side-by-side iPhone canvas with click-to-annotate feedback.

## 7-Axis Hardware & Architecture Benchmark

| Benchmark Axis | `mocasus/unprompted` (`v3.2.0`) | `xintu1314/screenbench` (`v0.2.5`) |
| :--- | :--- | :--- |
| **1. Core Layer** | Deterministic anti-slop linter (`40` guidelines; `25` automated CLI audit rules), `fix`, WCAG 2.2 solver | Multi-screen mobile UI design library + local visual canvas (`:4310`) |
| **2. Runtime & Dependencies** | `Node.js >= 20`, **0 external npm dependencies** | `Node.js >= 20`, **4 runtime dependencies** (`128` npm packages installed) |
| **3. Hardware Footprint** | Lightweight Windows/Linux CPU only (`< 4s` full test run) | Lightweight Windows/Linux CPU only (`401ms` style load; no GPU needed) |
| **4. Setup & Agent Targets** | `npx --yes github:mocasus/unprompted mcp`; `18` CLI `--agents` flags | `npm i -g screenbench`; `screenbench setup` configures `5` agents |
| **5. Design Systems** | `6` archetypes (`atelier`, `ledger`, `press`, `instrument`, `nordic`, `brutalist`) | `24` free bundled mobile styles (`waylight`, `calm`, etc.) + `17` paid Pro styles |
| **6. MCP Tool Surface** | `5` Stdio MCP tools (`audit`, `contrast`, `validate`, `init`, `fix`) | `24` registered tools (`21` standard MCP + `3` MCP App Studio tools) |
| **7. License & Pricing** | MIT License — **100% Free & Open Source** (`529` GitHub stars) | Open-core MIT (`24` free styles) + **$14.9 Pro buyout** (`179` stars) |

## Setup Friction & Local Environment Footprint

Neither tool needs Python, Docker, or a cloud GPU. That caught me by surprise: early community listings tagged `ScreenBench` as a GPU workload, likely due to its name. Inspecting `package.json` and running it on Windows proved it is pure Node.js (`>= 20`).

`mocasus/unprompted` pushes minimalism to the extreme with **zero external npm dependencies**. Running `node ./cli/index.mjs doctor` scanned my Windows environment immediately, detected six installed coding clients (`antigravity`, `claude`, `codex`, `cline`, `opencode`, and `gemini-cli`), and passed all `13/13` tests via `npm test` in under four seconds.

![mocasus/unprompted CLI help, doctor output, and passing 13/13 test suite](/screenshots/unprompted/shot_1_install.webp)
*Figure 1: `mocasus/unprompted` v3.2.0 running offline on Windows PowerShell with zero external npm dependencies.*

By comparison, `xintu1314/screenbench` (`v0.2.5`) installs `128` npm packages (`0` vulnerabilities in `14s`) around `@modelcontextprotocol/sdk`, `@modelcontextprotocol/ext-apps`, `qrcode`, and `zod`. Running `node bin/appbench.js styles` loaded all `24` free bundled mobile design systems in `401ms`. Note that its CLI help text and built-in style summaries are written primarily in Simplified Chinese alongside English `meta.json` names (`Waylight Mist`, `Soft Aura`), which may matter for English-only teams inspecting raw terminal output.

![ScreenBench v0.2.5 npm install and 24 bundled UI design systems](/screenshots/screenbench/shot_1_install.webp)
*Figure 2: `xintu1314/screenbench` v0.2.5 CLI output listing the 24 free bundled multi-screen UI design systems.*

> [!TIP]
> You can inspect ScreenBench's full design tokens without connecting an IDE agent first by running `node bin/appbench.js context --dir ./demo_design --style waylight`.

## MCP Tool Discipline vs. Interactive Visual Workbench

The two tools make opposite architectural bets inside your AI coding agent's context window.

`mocasus/unprompted` exposes a tight **5-tool Stdio MCP server** (`./mcp/server.mjs`): `unprompted_audit`, `unprompted_contrast`, `unprompted_validate_design`, `unprompted_init_design`, and `unprompted_fix`. Each tool targets source code hygiene. When I ran `node ./cli/index.mjs contrast --fg "#8e96a4" --bg "#f6f3ec"`, it flagged the `2.69:1` pair as a WCAG failure and solved hue-preserving replacements: `#666f7f` (`4.57:1` AA) and `#4c525e` (`7.08:1` AAA).

```json
{
  "mcpServers": {
    "unprompted": {
      "command": "npx",
      "args": ["--yes", "github:mocasus/unprompted", "mcp"]
    },
    "screenbench": {
      "command": "npx",
      "args": ["--yes", "screenbench", "mcp", "--dir", "./design"]
    }
  }
}
```

`xintu1314/screenbench` goes much broader. While its README highlights `18` tools, inspecting `src/mcp.js` and running a live JSON-RPC `tools/list` handshake over Stdio returned **24 registered tools**: `21` standard MCP tools (`get_design_context`, `write_screen`, `screenshot_screen`, `get_feedback`, `save_component`, etc.) plus `3` MCP App tools (`open_studio`, `app_get_studio_state`, `app_add_feedback`).

![ScreenBench live Stdio MCP tools/list returning 24 tools and sanitized JSON config](/screenshots/screenbench/shot_2_config.webp)
*Figure 3: Live Stdio JSON-RPC handshake on `screenbench mcp` verifying all 24 registered MCP and MCP App tools.*

> [!WARNING]
> Exposing 24 MCP tools adds schema tokens to every agent turn, and `screenbench`'s built-in system instructions strongly steer agents to generate 4–5 standalone HTML prototype screens inside `design/` rather than editing existing React or Astro components directly.

## Live Output Quality: Code Enforcement vs. Multi-Screen Canvas

When you test live outputs side by side, the complementary split becomes obvious.

Running `node ./cli/index.mjs audit ./test --strict` on `unprompted`'s test suite caught `17 error(s)` and `21 warning(s)` in `bad-ai-slop.tsx` (`0/100 Grade F`), flagging `SLOP-COL-001 (U-01)` gradients, `SLOP-CPY-001 (U-06)` marketing clichés, `SLOP-A11Y-001 (U-10)` missing `:focus-visible` rings, and `SLOP-MOB-002 (U-24)` `100vh` viewport shells. Running `fix ./test/fixtures/bad-ai-slop.tsx --dry-run` proposed `11` safe fixes, and `clean-crafted-ui.tsx --gate` scored `100/100 Grade A (PASS)`.

![mocasus/unprompted live audit, dry-run fixer, and 100/100 clean delivery gate](/screenshots/unprompted/shot_3_output.webp)
*Figure 4: `mocasus/unprompted` catching 17 errors in `bad-ai-slop.tsx` and verifying `clean-crafted-ui.tsx` at 100/100 Grade A.*

ScreenBench does not audit code or auto-fix accessibility defects. Instead, when I loaded the four `Waylight Mist` showcase screens (`01-explore` through `04-profile`) and started `node bin/appbench.js serve --dir ../demo_design --port 4312`, headless Chromium rendered a multi-screen iPhone canvas complete with zoom controls, light/dark toggle, QR LAN mobile preview, and press-`C` click-to-annotate feedback for `get_feedback()`.

![ScreenBench live local visual workbench showing 4 side-by-side Waylight Mist mobile screens](/screenshots/screenbench/shot_3_output.webp)
*Figure 5: Live local ScreenBench visual workbench (`:4312/#project`) rendering four synchronized `Waylight Mist` mobile screens.*

## Pricing, Open-Core Boundaries & Decision Matrix

`mocasus/unprompted` is pure MIT open source with zero paid upgrades. You can export Tailwind v4 `@theme` or `shadcn/ui` tokens across all six archetypes and wire `init-hook` into Git CI without ever hitting a paywall.

`xintu1314/screenbench` follows an open-core model. The CLI, local workbench, `24` MCP tools, and `24` bundled design systems are MIT-licensed and free forever, while unlocking the `17` extra flagship styles, all `36` physics motions, and `20` cloud-synced projects requires a commercial Pro buyout (`$14.9` shown in the local workbench UI).

- **Pick `mocasus/unprompted` if** you build web applications in React, Next.js, or Astro and need deterministic code auditing, Tailwind v4/`shadcn` tokens, and WCAG 2.2 contrast enforcement in CI. Explore more [UI & Design Linters](/category/ui-linters/) or read our full [`mocasus/unprompted` hands-on review](/tool/unprompted/).
- **Pick `xintu1314/screenbench` if** you prototype multi-screen mobile apps or mini-programs with AI agents and want a local side-by-side iPhone canvas where you can click DOM elements to guide revisions.
- **Pair both together** by prototyping multi-screen visual direction inside ScreenBench first, then running `unprompted audit --strict` before merging translated frontend code to production.
