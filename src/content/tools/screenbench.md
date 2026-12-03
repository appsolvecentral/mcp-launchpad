---
title: "xintu1314/screenbench Review (2026): MCP Workbench & Verdict"
description: "Hands-on Windows test of xintu1314/screenbench v0.2.5: 24 bundled mobile UI styles, 24 registered MCP/App tools, local canvas (:4310), and free vs Pro limits."
tool_name: "xintu1314/screenbench"
tagline: "Multi-screen mobile UI design library and local MCP visual workbench (:4310)."
repo_url: "https://github.com/xintu1314/screenbench"
install_cmd: "npx --yes screenbench mcp --dir ./design"
license: "MIT (Open-Core)"
category: "mcp-servers"
supported_clients:
  - "Antigravity"
  - "Claude Code"
  - "Cursor"
  - "Codex"
  - "Windsurf"
test_environment: "Windows Laptop (Node.js v24.14.0)"
verdict_score: 91
launch_date: 2026-12-03
featured: true
screenshots:
  - "/screenshots/screenbench/shot_1_install.webp"
  - "/screenshots/screenbench/shot_2_config.webp"
  - "/screenshots/screenbench/shot_3_output.webp"
faqs:
  - question: "Does xintu1314/screenbench require a GPU or Python environment?"
    answer: "No. Despite its benchmark-sounding name, screenbench v0.2.5 is pure Node.js (>= 20) with 4 runtime npm dependencies. It ran offline on a standard Windows 11 laptop without Python, Docker, or CUDA GPU hardware."
  - question: "How many MCP tools and design styles are free in ScreenBench?"
    answer: "The MIT open-source package includes 24 bundled free multi-screen mobile UI styles, the local multi-screen canvas at port 4310, 1 cloud project, and all 24 registered MCP and MCP App tools. Unlocking 17 extra flagship styles and 20 cloud projects requires a paid Pro license."
  - question: "How does ScreenBench compare to mocasus/unprompted?"
    answer: "ScreenBench generates and displays multi-screen HTML mobile prototypes on a local interactive canvas with click-to-annotate DOM feedback, whereas mocasus/unprompted audits production TSX and CSS source code offline against anti-slop and WCAG 2.2 contrast rules."
---

Ask an AI coding agent to prototype a four-screen mobile app and the failure mode looks different from single-page marketing slop. Screen one looks crisp, screen two shifts border radii, and by screen four your navigation bar and typography hierarchy no longer belong to the same app.

`xintu1314/screenbench` (`v0.2.5`) tackles multi-screen visual drift by turning design systems and a local iPhone preview canvas into native MCP tools. I cloned the repository on Windows 11 (`Node.js v24.14.0`, `npm 11.9.0`), installed its npm dependencies, executed a live Stdio JSON-RPC handshake, and rendered its local visual workbench (`:4312`) in headless Chromium.

> [!IMPORTANT]
> **TL;DR Verdict (91/100):** `xintu1314/screenbench` is one of the most distinctive [MCP Servers](/category/mcp-servers/) for multi-screen mobile prototyping. It ships `24` free bundled UI design systems, `24` registered MCP/App tools, and a local Figma-like visual canvas—with no GPU required.

## Benchmark Scorecard & Windows Specs

| Evaluation Criterion | Score | Verified Windows Evidence |
| :--- | :---: | :--- |
| **Setup & Runtime Footprint** | `23/25` | `npm install` added `128` packages (`0` vulnerabilities, `4` direct deps); `Node.js >= 20` |
| **MCP Tool Surface & Handshake** | `28/30` | Live Stdio JSON-RPC `tools/list` returned `24` tools (`21` MCP + `3` MCP App tools) |
| **Visual Workbench & Design Systems** | `24/25` | Loaded `24` free styles (`401ms`); rendered `4` synchronized iPhone frames in Chromium |
| **Documentation & Open-Core Clarity** | `16/20` | Clean `setup` wizard for `5` agents; deducted points for Chinese-heavy CLI help text & Pro upsell |
| **Total Verdict Score** | **`91/100`** | **Verified Live on Windows 11 (`Node.js v24.14.0`)** |

## First-Hand Setup & 24 Bundled Design Systems

Despite early directory listings tagging `ScreenBench` as a GPU benchmark, inspecting `package.json` proves it is pure JavaScript (`type: module`) built on `@modelcontextprotocol/sdk`, `@modelcontextprotocol/ext-apps`, `qrcode`, and `zod`. Running `npm install --ignore-scripts` inside the cloned repository completed in 14 seconds with `0` vulnerabilities, and `node bin/appbench.js --version` reported `screenbench v0.2.5`.

Next, I ran `node bin/appbench.js styles`. In `401ms`, the CLI loaded `24` bundled free multi-screen design systems (`calm`, `waylight`, `hera`, `bento`, `studio`, `receipt`, `editorial`, `soft`, `matcha`, `paper`, `aurora`, `optics`, `porcelain`, `doodle`, `fintech`, `pastelblock`, `neumorph`, `volt`, `pureai`, `gamify`, `citrus`, `crystal`, `sunny`, and `limeclub`). Each style contains `tokens.css`, `guide.md`, and four HTML reference screens.

![ScreenBench v0.2.5 npm install and 24 bundled UI design systems](/screenshots/screenbench/shot_1_install.webp)
*Figure 1: `xintu1314/screenbench` v0.2.5 installed cleanly on Windows Node.js v24.14.0 and listing its 24 bundled free UI design systems.*

> [!TIP]
> Inspect any bundled style's full CSS tokens and multi-screen layout rules before wiring an MCP client by running `node bin/appbench.js context --dir ./demo_design --style waylight`.

## Live Stdio MCP Handshake & 24 Registered Tools

Running `screenbench setup [agent] --dir ./design` automatically configures `claude`, `cursor`, `codex`, `antigravity`, or `windsurf`. To verify the server directly, I launched `node bin/appbench.js mcp --dir ./demo_design` and sent live JSON-RPC `initialize`, `tools/list`, and `tools/call` (`list_screens`) messages over Stdio.

While the README summarizes `18` tools, inspecting `src/mcp.js` and the live `tools/list` response revealed **24 registered tools** total:
- **Design & Components (`7`):** `get_design_context`, `list_styles`, `set_style`, `list_components`, `read_component`, `save_component`, `delete_component`
- **Multi-Screen Canvas (`6`):** `list_screens`, `read_screen`, `write_screen`, `delete_screen`, `screenshot_screen`, `open_workbench`
- **Projects, Images & Feedback (`8`):** `list_projects`, `create_project`, `switch_project`, `sync_cloud_project`, `update_project_rules`, `get_feedback`, `resolve_feedback`, `search_images`
- **Embedded MCP App Studio (`3`):** `open_studio`, `app_get_studio_state`, `app_add_feedback` (designed for Antigravity `aux_pane` and inline MCP App hosts)

```json
{
  "mcpServers": {
    "screenbench": {
      "command": "npx",
      "args": ["--yes", "screenbench", "mcp", "--dir", "./design"]
    }
  }
}
```

![ScreenBench live Stdio MCP tools/list returning 24 tools and sanitized JSON config](/screenshots/screenbench/shot_2_config.webp)
*Figure 2: Live JSON-RPC `tools/list` output confirming all 24 MCP and MCP App tools alongside a sanitized `mcp_config.json` block.*

## Inspecting the Live Visual Workbench (`:4310`)

To test the canvas itself, I populated `demo_design` with the four `Waylight Mist` showcase screens (`01-explore` through `04-profile`), ran `node bin/appbench.js serve --dir ../demo_design --port 4312`, and opened `http://127.0.0.1:4312/#project` in headless Chromium (`1440×810`).

The workbench rendered a dot-grid multi-screen canvas displaying all four iPhone frames side by side with pan/zoom controls, light/dark preview switching, a LAN QR code mobile preview toggle, and press-`C` click-to-annotate feedback that feeds directly back to the agent via `get_feedback()`. Note that `wait_until="networkidle"` times out against the workbench because it maintains a live event connection for real-time screen updates.

![ScreenBench live local visual workbench showing 4 side-by-side Waylight Mist mobile screens](/screenshots/screenbench/shot_3_output.webp)
*Figure 3: Live Chromium capture of ScreenBench's local multi-screen visual workbench rendering four `Waylight Mist` iPhone screens.*

## Honest Limitations & Open-Core Tradeoffs

> [!WARNING]
> **Language & Tool-Schema Caveat:** `screenbench`'s CLI `--help`, style catalog descriptions, and embedded MCP `INSTRUCTIONS` prompt are written largely in Simplified Chinese, and exposing 24 MCP tools consumes more context tokens per turn than minimal servers.

1. **Focused on mobile HTML prototyping:** `screenbench` excels at standalone mobile app flows inside `design/*.html`. It does not statically lint Tailwind v4 components or compute WCAG 2.2 contrast fixes inside existing TSX repositories.
2. **Open-core Pro boundary:** While the `24` bundled design systems, local canvas, and `24` MCP tools are MIT-licensed and free forever, the workbench displays a `Pro $14.9` button to unlock `17` extra commercial styles, `36` motions, and `20` cloud projects.

## Final Verdict & When to Pair With `unprompted`

If your team prototypes mobile apps or multi-screen flows with Antigravity, Claude Code, Cursor, or Codex, `xintu1314/screenbench` replaces slow screenshot copy-pasting with a fast local multi-screen canvas inside our [MCP Servers](/category/mcp-servers/) hub. For static React/Astro code auditing and WCAG 2.2 contrast enforcement, pair it with [`mocasus/unprompted`](/tool/unprompted/) or read our full [`mocasus/unprompted` vs ScreenBench comparison](/compare/unprompted-vs-screenbench/).
