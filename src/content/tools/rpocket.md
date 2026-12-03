---
title: "rpocket-AI-Coding-Agent-Toolkit Audit (2026): Security Halt"
description: "Step 0 security rejection (0/100): OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit ships zero code and password-locked MediaFire dropper lures."
tool_name: "rpocket-AI-Coding-Agent-Toolkit"
tagline: "QUARANTINED (0/100): Zero coding-agent source files; MediaFire password archive risk."
repo_url: "https://github.com/OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit"
install_cmd: "# DO NOT INSTALL — Quarantined during Step 0 repo audit"
license: "Unverified (Inline Claim Only)"
category: "cli-coding-agents"
supported_clients:
  - "NONE VERIFIED (Quarantined)"
test_environment: "Windows 11 Laptop (Read-Only Git Audit)"
verdict_score: 0
launch_date: 2026-12-03
featured: false
screenshots:
  - "/screenshots/rpocket/shot_1_install.webp"
  - "/screenshots/rpocket/shot_2_config.webp"
  - "/screenshots/rpocket/shot_3_output.webp"
faqs:
  - question: "Why did rpocket-AI-Coding-Agent-Toolkit fail Step 0 lab verification with 0/100?"
    answer: "Cloning the repository on Windows revealed zero runnable coding-agent source code—no scripts, configs, packages, plugins, or builds inside GitHub—accompanied only by a 20-line C++ vector snippet misnamed initial.html and a markdown lure pointing toward a password-locked third-party MediaFire binary download."
  - question: "Did MCP Launchpad download or run the external MediaFire release archive?"
    answer: "No. Following strict security quarantine protocol on our bench, we halted immediately after read-only static inspection of CONTRIBUTING.md, initial.html, and git history. Any repository insisting on password-protected external archives (`respocket`) and Windows Administrator privileges without open-source build code is rejected before execution."
  - question: "What verified CLI coding-agent tools can engineers use instead of rpocket?"
    answer: "Developers seeking verifiable, auditable open-source agent tooling should instead evaluate itsthecsguy/ratchet (a 3.3 MiB offline Rust skill linter and PreToolUse hook enforcer, 93/100) or mocasus/unprompted (zero-dependency Node.js CLI design linter and 5-tool MCP server, 94/100), both tested live locally on Windows."
---

Every open-source benchmark site claims to review trending developer tools—yet automated scraper directories routinely index trending GitHub cards without opening a single file inside the repository.

At MCP Launchpad, **Step 0 live cloning comes before everything else.** When auditing `OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit` (listed in daily trending feeds at `50` GitHub stars under *"AI Coding Agent toolkit for Claude Code, OpenAI Codex"*), our read-only inspection triggered an immediate **Security Halt (`0/100 — Rejected & Quarantined`)** inside our [CLI Coding Agents](/category/cli-coding-agents/) directory.

> [!WARNING]
> **Security Rejection (0/100 — Do Not Download):** `rpocket-AI-Coding-Agent-Toolkit` contains **zero** AI coding agent software. External download links inside `CONTRIBUTING.md` ask developers to extract a password-protected MediaFire archive (`password: respocket`) and run an opaque executable as Administrator. Do not download or execute those external files.

## Forensic Audit Scorecard & Repository Metadata

| Verification Check | Verdict | Read-Only Git Inspection Finding |
| :--- | :---: | :--- |
| **Inspectable Agent Source** | `0/30` | `0` CLI scripts, `0` MCP configs, `0` `package.json`/`Cargo.toml`/`pyproject.toml` files |
| **Release & Build Provenance** | `0/30` | Off-platform link shortener to MediaFire; password-encrypted archive; `"Run as Admin"` lure |
| **Git History & Authorship** | `0/20` | `1` commit total (`280da471`, `Dec 2 2026`); author/copyright/org identities mismatched |
| **Metadata Accuracy** | `0/20` | Tagged `HTML` with fake `40K+` download badges; `initial.html` contains `20` lines of C++ |

## Cloning the Repository: What Is Actually on Disk

Running `git clone --depth 1 https://github.com/OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit` followed by a directory and commit inspection revealed only two files in the entire tree:

1. `CONTRIBUTING.md` (`4,605` bytes, `90` lines)
2. `initial.html` (`505` bytes, `20` lines)

Checking `git log --stat -n 5` confirmed one lone commit (`280da4711e2f88e737a984b97fc9d8fc1602be5c`, timestamped `Wed Dec 2 19:45:39 2026 +0000`) authored by `German Talbot`. Querying GitHub repository metadata returned `stargazers_count: 50`, `license: null` (despite text inside Markdown), and `language: HTML`. Even checking hidden paths via `Get-ChildItem -Force` yielded no plugin manifests (`.claude-plugin`, `.codex-plugin`), no rule files, no CI tests, and zero installation instructions referencing `npm`, `cargo`, `pip`, or `uv`—only two static files sitting behind 50 trending stars.

![Read-only git clone tree and single-commit inspection of rpocket-AI-Coding-Agent-Toolkit](/screenshots/rpocket/shot_1_install.webp)
*Figure 1: Step 0 read-only git inspection proving `rpocket-AI-Coding-Agent-Toolkit` ships only two files and zero coding-agent code.*

## Red Flags Caught Inside `CONTRIBUTING.md`

Opening `CONTRIBUTING.md` in read-only mode immediately exposed a pattern security researchers recognize as a **malicious binary dropper template** camouflaged behind AI developer SEO keywords:

- **Password-Protected Off-Platform Archive:** Rather than hosting builds cleanly via GitHub Releases with transparent SHA-256 checksums, `CONTRIBUTING.md` routes visitors through an HTML badge wrapping a third-party shortlink (`[REDACTED_EXTERNAL_SHORTLINK]`) and instructs: *"Extract the archive (password: `respocket`)."* Password-encrypting downloads blocks automated host/email AV sandboxes from inspecting binaries prior to extraction.
- **MediaFire Exclusivity Warning:** Lines `27–31` warn readers *"We distribute our software ONLY through MediaFire"*, mirroring social-engineering scripts engineered to build false authority around an untrusted file-host payload.
- **Explicit Privilege Escalation:** Step 3 urges victims to *"right-click the executable and select Run as Administrator"*, giving an unaudited binary full SYSTEM-level persistence access on Windows machines—often targeting browser session tokens, `.env` keys, and SSH credentials.
- **Mismatch Badges & Fake Social Proof:** Header badges advertise `40K+ Downloads`, `4.8/5` rating, and `Latest Version 3.2.0` on a 24-hour-old repository with a different copyright handle (`pripaklucky95`) and twelve stuffed marketing hashtags (`#vibe-coding`, `#claude`, `#openai-codex`).

![Redacted static audit of CONTRIBUTING.md dropper red flags](/screenshots/rpocket/shot_2_config.webp)
*Figure 2: Static inspection of `CONTRIBUTING.md` flagging off-platform redirects, password-locked MediaFire drops, and admin escalation.*

## Inspecting `initial.html`: Mislabeled Decoy Code

Perhaps the clearest tell sits inside `initial.html` (`505` bytes), the file causing GitHub to classify the repo's programming language as `HTML`:

```cpp
// Exact contents of initial.html inside rpocket_repo (read-only static check)
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

int main() {
    std::vector<std::string> repo_docs;
    repo_docs.push_back("README.md");
    repo_docs.push_back("CONTRIBUTING.md");
    repo_docs.push_back("SECURITY.md");
    std::sort(repo_docs.begin(), repo_docs.end());
    for (const auto& doc : repo_docs) {
        std::cout << "[*] Found: " << doc << std::endl;
    }
    std::cout << "[+] Initial scan complete." << std::endl;
    return 0;
}
```

None of those three referenced filenames (`README.md`, `SECURITY.md`) even exist in the repo, and storing a boilerplate 20-line C++ vector loop inside `.html` is an automated filler tactic designed to populate git diffs so scanners don't flag an empty single-Markdown repo immediately.

![Static inspection of initial.html confirming decoy C++ vector snippet](/screenshots/rpocket/shot_3_output.webp)
*Figure 3: Read-only inspection of `initial.html` showing an unrelated C++ placeholder snippet with zero AI agent logic.*

## Developer Defense Checklist Before Running Trending Repos

Trending star feeds on GitHub frequently get gamed with bot stars and keyword-stuffed descriptions aimed specifically at developers experimenting with Claude Code, Codex CLI, and MCP tools. Before running `npx`, `pip`, `irm | iex`, or downloading zip archives from an unfamiliar tool launch, follow this fast three-step local sanity check inside a clean terminal:

1. **Verify inspectable build manifests first:** Confirm real source code paths (`src/`, `cli/`, `internal/`, `cmd/`) plus matching dependency manifests (`package.json`, `Cargo.toml`, `pyproject.toml`, or `go.mod`). Reject any repository where Markdown links replace source directories.
2. **Require GitHub Releases with SHA-256 checksums:** Legitimate cross-platform CLI launches like `itsthecsguy/ratchet` or `ENTERPILOT/GoModel` publish signed archives or `checksums.txt` files directly inside official GitHub Releases rather than third-party shortlinks or password-locked file hosts (`MediaFire`, `MEGA`).
3. **Never grant blind Administrator elevation to an agent wrapper:** Coding-agent linters, MCP servers, and CLI tools run cleanly inside ordinary user-space permissions; demanding *"Run as Administrator"* during archive extraction is an immediate walk-away signal.

> [!TIP]
> **Safe Verified Alternatives:** Looking for genuinely open, inspectable CLI coding-agent guardrails? Read our [`rpocket` vs `unprompted` forensic comparison](/compare/rpocket-vs-unprompted/), try [`mocasus/unprompted`](/tool/unprompted/) (`94/100`), or check [`itsthecsguy/ratchet`](/compare/seo-turbo-vs-ratchet/) in our [CLI Coding Agents](/category/cli-coding-agents/) hub.

## Final Verdict

We publish failed Step 0 audits transparently because developer trust depends on calling out vaporware and supply-chain risks loudly instead of silently skipping broken trending cards. `OrderfenSapphire65294/rpocket-AI-Coding-Agent-Toolkit` scores **`0/100`**—keep it completely blocked from CI pipelines, team laptops, and agent sandboxes, and choose real open-source tooling tested inside our [CLI Coding Agents](/category/cli-coding-agents/) hub instead.
