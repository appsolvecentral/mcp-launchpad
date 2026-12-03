---
title: "rpocket Toolkit vs unprompted (2026): Malware vs Real CLI"
description: "Step 0 security halt on OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit (0/100 dropper alert) compared against verified mocasus/unprompted (94/100)."
tool_a_slug: "rpocket"
tool_b_slug: "unprompted"
winner_summary: "Choose mocasus/unprompted (94/100) for verified, zero-dependency CLI design linting and MCP integration; strictly avoid OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit (0/100), which failed our Step 0 clone audit with classic password-locked executable dropper indicators."
publish_date: 2026-12-03
faqs:
  - question: "Is rpocket-AI-Coding-Agent-Toolkit safe to download or run?"
    answer: "No. Cloning OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit on Windows revealed zero runnable coding-agent source files—only a 20-line C++ vector stub mislabeled initial.html and a CONTRIBUTING.md lure urging developers to extract a password-locked archive (`password: respocket`) from MediaFire and carefully click Run as Administrator on Windows."
  - question: "Why does rpocket-AI-Coding-Agent-Toolkit appear in trending AI coding feeds?"
    answer: "Despite displaying 50 GitHub stars and shiny marketing badges claiming 40K+ downloads and 4.8/5 user ratings, the repository holds just a single December 2, 2026 commit stuffed with trending tags (#vibe-coding, #claude, #openai-codex) commonly abused by automated spam campaigns targeting agent developers."
  - question: "How does mocasus/unprompted prove genuine local verification by contrast?"
    answer: "Inspecting mocasus/unprompted v3.2.0 shows complete auditable JavaScript source modules under cli/, mcp/, skills/, and adapters/ with zero third-party npm packages, passing 13/13 native unit tests cleanly in under four seconds while exposing five deterministic Stdio MCP design tools for local agents."
  - question: "What checklists protect developers from fake AI coding toolkits on GitHub?"
    answer: "Always run git clone --depth 1 and inspect the local file tree before running installer commands, confirm a real top-level open-source LICENSE file, reject repositories distributing binaries exclusively through password-protected third-party hosts like MediaFire, and avoid executables demanding Run as Administrator unnecessarily."
---

Not every trending GitHub repository carrying `"AI Coding Agent"` in its title contains software you should ever let near your terminal. That is why every tool benchmarked at MCP Launchpad goes through **Step 0 live repository inspection** before any binary or installer executes.

When testing Topic #5 from trending developer feeds—[`OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit`](/tool/rpocket/) against [`mocasus/unprompted`](/tool/unprompted/) (`v3.2.0`, `529` stars)—our cloning gate triggered an immediate **Security Halt (`0/100` — Quarantined)**. Here is the exact forensic breakdown comparing a textbook supply-chain lure against an inspectable, zero-dependency open-source CLI (`94/100`).

> [!IMPORTANT]
> **TL;DR Security Verdict:** Do **not** download files linked inside [`rpocket-AI-Coding-Agent-Toolkit`](/tool/rpocket/). The repo contains zero coding-agent software and uses password-locked MediaFire dropper lures (`0/100`). Use [`mocasus/unprompted`](/tool/unprompted/) (`94/100`) instead when you want genuine, auditable CLI + MCP engineering on Windows (`Node.js v24.14.0`).

## 7-Axis Forensic & Engineering Benchmark Matrix

| Verification Axis | `rpocket-AI-Coding-Agent-Toolkit` | `mocasus/unprompted` (`v3.2.0`) |
| :--- | :--- | :--- |
| **1. Security & Code Audit** | **HALTED (`0/100`):** `2` total files, zero agent code, external dropper lure | **PASS (`94/100`):** Auditable ESM JS (`cli/`, `mcp/`, `skills/`, `test/`) |
| **2. Actual Files in Repo** | `CONTRIBUTING.md` (`4,605` B) + `initial.html` (`505` B C++ decoy stub) | `package.json`, `cli/index.mjs`, `mcp/server.mjs`, `25` rules, `8` adapters |
| **3. Distribution Channel** | Off-platform shortlink -> MediaFire archive (password `respocket`) | Pure GitHub source clone + official npm/Stdio MCP execution |
| **4. Privilege Escalation** | Explicitly instructs: *"right-click and select Run as Administrator"* | Standard user-space CLI + read-only `/audit` and `--dry-run` safe fixes |
| **5. Commit & Metadata Hygiene** | `1` commit (`Dec 2 2026`); `license: null`; fake `40K+` download badges | Full release tags, real `MIT` `LICENSE`, CI workflows, `ROADMAP.md` |
| **6. Live Test Results** | Never executed external binary (**Quarantined at Step 0**) | `npm test` `13/13` passed in `<4s`; `clean-crafted-ui.tsx` `100/100 Grade A` |
| **7. GitHub Signals** | `50` stars (metadata anomaly: `language: HTML` with C++ stub) | `529` stars, verified `6`-agent `doctor` detection (`Antigravity`, `Claude`) |

## Step 0 Clone Forensics: What `rpocket` Actually Ships

Cloning `OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit` with `git clone --depth 1` and listing files immediately surfaced a red flag: **there is no `README.md`, `package.json`, `pyproject.toml`, `Cargo.toml`, or script directory.** The entire repository consists of just two artifacts committed together in a single December 2, 2026 commit (`280da471`): `CONTRIBUTING.md` (`90` lines) and `initial.html` (`20` lines).

![Security Halt clone tree inspection of rpocket-AI-Coding-Agent-Toolkit](/screenshots/rpocket/shot_1_install.webp)
*Figure 1: Step 0 clone inspection revealing just two files, one commit, and zero runnable CLI agent code inside `rpocket_repo`.*

By contrast, running `mocasus/unprompted` locally on the same Windows 11 laptop (`Node.js v24.14.0`, `npm 11.9.0`) installs zero external packages and immediately runs `node ./cli/index.mjs doctor`—detecting six installed AI coding harnesses (`antigravity`, `claude`, `codex`, `cline`, `opencode`, `gemini-cli`)—while `npm test` passes all `13/13` native assertions in under four seconds.

![Live unprompted CLI doctor check and 13/13 test pass on Windows](/screenshots/unprompted/shot_1_install.webp)
*Figure 2: Contrast check running `mocasus/unprompted` natively (`doctor` detecting 6 harnesses + `13/13` passing tests).*

## Anatomy of the `CONTRIBUTING.md` Lure vs. Auditable CLI Config

Reading `rpocket_repo/CONTRIBUTING.md` (`4,605` bytes) statically revealed four textbook malware-distribution signatures often seen in hijacked or astroturfed GitHub trending repositories:

1. **Off-Platform Link Redirect & Password Archive:** Instead of GitHub Releases with SHA-256 checksums, `CONTRIBUTING.md` embeds an HTML badge pointing to an external URL shortener and tells developers: *"Extract the archive (password: `respocket`)."* Password-encrypting `.zip`/`.rar` downloads is routinely used so automated cloud antivirus scanners cannot inspect the executable before extraction.
2. **MediaFire Exclusivity Claim:** Line 29 reads *"We distribute our software ONLY through MediaFire"*, directly contradicting standard open-source CI/CD release hygiene.
3. **Administrator Privilege Prompt:** Step 3 urges users to *"right-click the executable and select Run as Administrator"* for a purported coding-agent helper.
4. **Metadata Mismatch & Fake Proof:** Badges boast `40K+ Downloads`, `4.8/5` rating, and version `3.2.0` inside a single-commit repository whose embedded MIT header credits `pripaklucky95`, commits come from `German Talbot`, and `initial.html` actually contains a 20-line C++ dummy loop sorting hardcoded doc strings!

> [!WARNING]
> **Never Execute Password-Locked Binaries From Trending Repos:** Even if a GitHub card displays `50` stars and claims Claude Code or OpenAI Codex compatibility, repositories lacking inspectable source files under `src/`, `cli/`, or `scripts/` that redirect to password-protected MediaFire installers must be halted immediately.

```cpp
// Exact verbatim contents of rpocket_repo/initial.html (mislabeled HTML decoy)
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
int main() {
    std::vector<std::string> repo_docs = {"README.md", "CONTRIBUTING.md", "SECURITY.md"};
    std::sort(repo_docs.begin(), repo_docs.end());
    for (const auto& doc : repo_docs) std::cout << "[*] Found: " << doc << std::endl;
    return 0;
}
```

![Static inspection of CONTRIBUTING.md red flags in rpocket repository](/screenshots/rpocket/shot_2_config.webp)
*Figure 3: Redacted static inspection of `rpocket_repo/CONTRIBUTING.md` highlighting the password-protected MediaFire archive lure.*

Inspecting `mocasus/unprompted` illustrates what legitimate AI coding infrastructure configuration looks like instead. Every setting sits inspectably in human-readable JavaScript and JSON: passing `contrast --fg "#8e96a4" --bg "#f6f3ec"` deterministically flags WCAG failures (`2.69:1`) and suggests compliant replacements (`#666f7f` at `4.57:1`), while `unprompted mcp` exposes five inspectable Stdio tools (`unprompted_audit`, `unprompted_contrast`, `unprompted_validate_design`, `unprompted_init_design`, `unprompted_fix`) with zero opaque binaries.

![Live unprompted WCAG solver and clean Stdio mcpServers JSON configuration](/screenshots/unprompted/shot_2_config.webp)
*Figure 4: Clean, inspectable `mocasus/unprompted` WCAG contrast output and `mcpServers` JSON config without external installers.*

## Quarantine Boundary vs. Real Deterministic Outputs

Because we enforced Step 0 strictly, `rpocket-AI-Coding-Agent-Toolkit`'s external link was never fetched, extracted, or run. Every functional claim inside its markdown (`Multi-Agent Compatibility`, `40K+ Downloads`, `4.8/5` score, `3.2.0` binary) remains **quarantined as unverified vaporware**.

![Static verification showing decoy C++ file in rpocket initial.html](/screenshots/rpocket/shot_3_output.webp)
*Figure 5: Forensic inspection of `initial.html` confirming zero AI agent code inside the repository (`0/100 Rejected`).*

Meanwhile, real-world tooling like [`mocasus/unprompted`](/tool/unprompted/) (and Rust CLI guardrails like [`itsthecsguy/ratchet`](/compare/seo-turbo-vs-ratchet/)) produce verifiable, reproducible CLI telemetry on disk: running `node ./cli/index.mjs audit ./test --strict` immediately grades broken AI slop `0/100 (Grade F)` (`17` errors, `21` warnings), `fix --dry-run` patches `11` safe issues non-destructively (`SLOP-COD-001`, `SLOP-A11Y-001`, `SLOP-MOB-002`), and `clean-crafted-ui.tsx --gate` returns `100/100 (Grade A · PASS)`. Every rule, regex check, WCAG formula, and MCP handler inside `./mcp/server.mjs` sits visibly in plain text so developers and CI pipelines never gamble on unverified opaque archives.

![Live unprompted audit Grade F vs Grade A gate output on Windows](/screenshots/unprompted/shot_3_output.webp)
*Figure 6: Live reproducible `unprompted` audit, dry-run fixer, and `100/100 Grade A` release gate on Windows.*

> [!TIP]
> **Five-Second GitHub Safety Gate:** Before installing any trending AI coding tool, inspect three signals locally via `git clone --depth 1`: (1) source directory depth matching the repo's advertised runtime (`package.json`, `Cargo.toml`, or `pyproject.toml`), (2) authentic commit history with a matching root `LICENSE`, and (3) reproducible release digests via GitHub Releases—never unverified third-party file hosts.

## Final Verdict: Quarantine vs. Production Adoption

- **Never Install [`OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit`](/tool/rpocket/) (`0/100`):** It failed our Step 0 clone audit completely, shipping zero agent code alongside password-protected third-party executable lures.
- **Deploy [`mocasus/unprompted`](/tool/unprompted/) (`94/100`) or [`itsthecsguy/ratchet`](https://github.com/itsthecsguy/ratchet):** Both offer open, inspectable codebases, deterministic offline checks, native MCP/agent harness hooks, and repeatable Windows test suites—making them safe building blocks for real agent engineering pipelines.
