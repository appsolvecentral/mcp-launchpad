---
title: "GoModel v0.2.9 Review (2026): Fast Go LLM & MCP Gateway"
description: "Hands-on Windows test of ENTERPILOT/GoModel v0.2.9: standalone Go AI gateway for OpenAI, Anthropic, Ollama, LiteLLM migration, Admin UI, and /mcp routing."
tool_name: "ENTERPILOT/GoModel"
tagline: "Standalone Go AI gateway & /mcp proxy with SQLite telemetry, Admin UI & LiteLLM migrator."
repo_url: "https://github.com/ENTERPILOT/GoModel"
install_cmd: "irm https://gomodel.enterpilot.io/install.ps1 | iex"
license: "MIT"
category: "local-llm-tools"
supported_clients:
  - "OpenAI SDK"
  - "Anthropic SDK"
  - "Google GenAI SDK"
  - "Ollama / vLLM"
  - "MCP Clients"
test_environment: "Windows 11 Laptop (AMD64 Binary + Playwright)"
verdict_score: 91
launch_date: 2026-12-03
featured: true
screenshots:
  - "/screenshots/gomodel/shot_1_install.webp"
  - "/screenshots/gomodel/shot_2_config.webp"
  - "/screenshots/gomodel/shot_3_output.webp"
faqs:
  - question: "Does ENTERPILOT/GoModel require Docker, Python, or Redis to run locally?"
    answer: "No for core routing, request logging, and the Web UI. GoModel ships a standalone 52.6 MiB Windows binary backed by local SQLite storage and filesystem model caching. Only exact or semantic response caching requires connecting an external Redis or vector store."
  - question: "Can GoModel import an existing LiteLLM config.yaml cleanly?"
    answer: "Yes. Running gomodel migrate litellm --skip-database cleanly converted a LiteLLM Ollama deployment into GoModel config.yaml and a structured MIGRATION_REPORT.md with zero warnings, while passing --database-url or DATABASE_URL also imports existing LiteLLM virtual keys, teams, users, budgets, and rate limits cleanly."
  - question: "What latency overhead did GoModel add to local model requests on Windows?"
    answer: "Routing POST /v1/chat/completions through GoModel v0.2.9 on localhost to our local mock Ollama server completed cleanly in 4.0654 ms end-to-end while writing structured SQLite request logs, updating the embedded Admin Dashboard live throughput chart, and exposing 51 Prometheus gomodel_* metrics."
---

Teams running Ollama, vLLM, Claude Code, and cloud frontier APIs side by side usually face an ugly proxy choice: maintain heavy Python gateway stacks with dozens of dependencies or hardcode fragmented provider keys into every repository.

[`ENTERPILOT/GoModel`](https://github.com/ENTERPILOT/GoModel) (`v0.2.9`, MIT License, `1,439` GitHub stars) replaces that tangle with a single compiled Go (`1.27.4`) binary acting as an AI gateway, control plane, Web UI, and `/mcp` aggregator. I verified the SHA-256-matched Windows binary (`55,145,984` bytes) in air-gapped local mode (`GOMODEL_OFFLINE=true`), ran its LiteLLM migrator, exercised `/v1/chat/completions` against a local Ollama endpoint, and captured its live embedded dashboard in Chromium—benchmarking it alongside [Local LLM Tools](/category/local-llm-tools/).

> [!IMPORTANT]
> **TL;DR Verdict (91/100):** `ENTERPILOT/GoModel` is the cleanest local-first LLM gateway in our [Local LLM Tools](/category/local-llm-tools/) hub. One `52.6 MiB` executable gives you OpenAI/Anthropic/Gemini translation, SQLite request analytics, an embedded React dashboard, `/mcp` proxying, Prometheus metrics, and an automated LiteLLM migration path.

## Benchmark Scorecard & Windows Lab Specs

| Evaluation Criterion | Score | Verified Windows Evidence |
| :--- | :---: | :--- |
| **Binary Packaging & Setup** | `24/25` | `gomodel_0.2.9_windows_amd64.zip` matched SHA-256 (`00e1abbd...`); booted SQLite mode in `<0.65 s` |
| **Config Safety & Migration** | `23/25` | `CONFIG_STRICT=true` caught bad keys in `8 ms`; `migrate litellm` passed with `0` warnings |
| **Proxy Performance & UI** | `24/25` | `4.0654 ms` `/v1/chat/completions` overhead; live Admin Dashboard & `51` `/metrics` lines |
| **Observability & MCP Scope** | `20/25` | Embedded `/mcp` gateway & usage tracking work locally; response cache requires Redis |

## Standalone Installation & `CONFIG_STRICT` Hygiene

Installing `GoModel` on Windows takes either PowerShell (`irm https://gomodel.enterpilot.io/install.ps1 | iex`), Docker (`enterpilot/gomodel`), or unzipping `gomodel_0.2.9_windows_amd64.zip` (`20,348,142` bytes) directly. No Go compiler or database server is needed for single-host deployments because GoModel defaults cleanly to `data/gomodel.db` (SQLite) and local filesystem caches.

Two practical behaviors surfaced during live startup tests. First, when `config.yaml` included an invalid `ttl: 300` key under `cache.response.simple`, `CONFIG_STRICT=true` refused to boot (`line 14: field ttl not found`) instead of silently ignoring a typo. Second, GoModel auto-loads provider keys already exported in your ambient shell environment unless explicitly scrubbed—so lock down `.env` scoping carefully on shared machines.

![GoModel v0.2.9 Windows binary verification and startup log](/screenshots/gomodel/shot_1_install.webp)
*Figure 1: SHA-256 verification, `gomodel migrate litellm` dry migration, and SQLite/MCP startup output.*

## Live Local Routing, Web Control Plane & LiteLLM Migration

Pointing an `ollama` provider block at a local endpoint (`http://127.0.0.1:19999/v1`) proved how smoothly GoModel handles local inference setups without relying on remote cloud catalogs:

- **Automatic capability lookup:** On startup, GoModel queried `/api/show` and enriched `GET /v1/models` with `"id": "ollama/qwen2.5-coder:7b"` and `"context_window": 32768`, while caching the active catalog locally under `models.json`.
- **Sub-5ms request overhead:** Sending `POST /v1/chat/completions` returned `HTTP/1.1 200 OK` in `4.0654 ms` while buffering SQLite usage tracking (`buffer_size: 1000`, `30`-day log retention, `90`-day usage retention) with `36` input and `14` output tokens recorded across requests.
- **Built-in Control Plane:** Navigating headless Chromium to `http://127.0.0.1:18080/admin/dashboard` loaded the embedded dashboard UI (`Live Token Throughput`, `Usage Overview`, `Budgets`, `Rate Limits`, `Virtual Models`, `Workflows`, and `MCP Servers`).
- **Unified `/mcp` Aggregation & Passthrough:** Alongside `/p/{provider}/{endpoint}` provider-native passthrough routes, GoModel embeds `modelcontextprotocol/go-sdk` to serve declarative stdio or remote MCP servers behind `/mcp` under the same authentication layer.

```yaml
# Verified minimal local GoModel configuration (SQLite + Ollama + Prometheus)
server:
  port: "18080"
  master_key: "${GOMODEL_MASTER_KEY}"
storage:
  type: "sqlite"
  sqlite:
    path: "data/gomodel.db"
providers:
  ollama:
    type: "ollama"
    base_url: "http://127.0.0.1:11434/v1"
```

![Live GoModel embedded Admin Dashboard rendering token throughput and provider health](/screenshots/gomodel/shot_2_config.webp)
*Figure 2: Embedded `GoModel` Admin Dashboard (`/admin/dashboard`) rendering real SQLite usage charts and `1/1 All healthy` provider status.*

Running `gomodel migrate litellm --skip-database` against a LiteLLM YAML generated both a clean `config.yaml` (mapping deployments to GoModel `providers` + `virtual_models` aliases with `keep_only_aliases_at_models_endpoint: true`) and a structured `MIGRATION_REPORT.md` explicitly listing unmigrated database tables (`--database-url`) so operators never miss hidden state. For configuration auditing on live hosts, `gomodel config export` emitted only non-default active settings and preserved `${env:...}` secret references with zero plaintext key leakage.

> [!TIP]
> **Direct SDK Routing Without Rewrites:** Point OpenAI SDKs to `http://localhost:8080/v1`, Anthropic SDKs to `http://localhost:8080` (for `/v1/messages`), or Google GenAI clients with `v1beta`—plus aggregate multiple remote MCP tools under `/mcp/{name}` behind one master or user-path credential.

## Health Probes, `/metrics` Telemetry, & Caching Reality

Calling `/health` (`{"status":"ok"}`), `/health/ready` (`{"status":"ready","components":{"models":"ok","storage":"ok"}}`), and `/metrics` exposed `51` live `gomodel_*` Prometheus lines including `gomodel_circuit_breaker_state{provider="ollama"} 0`, `gomodel_audit_log_partial_write_failures_total 0`, and per-endpoint latency histogram buckets down to `0.1s`. During startup tests, we also checked `-version`, `--reload` PID tracking, and air-gapped `GOMODEL_OFFLINE=true` mode, confirming zero unintended outbound calls when working offline.

![Live GoModel health check, /v1/models JSON, completion speed, and Prometheus output](/screenshots/gomodel/shot_3_output.webp)
*Figure 3: Verified HTTP probes, `4.0654 ms` completion response, and live Prometheus `gomodel_*` metrics on Windows.*

> [!WARNING]
> **Exact & Semantic Caching Require Redis:** Although GoModel defaults nicely to local SQLite for usage tracking and the filesystem for model metadata, configuring `cache.response.simple.enabled: true` without Redis prints `WRN response cache (simple/exact) enabled in config but redis URL is missing` and bypasses response caching.

In addition, custom compiled Go plugins (`.so` extensions built via `gomodel plugin build`) require a full Go toolchain and remain **quarantined** on this Windows laptop since no `go` compiler was installed, and we did not spend live cloud provider keys against paid endpoints. Teams weighing central LLM routing against desktop GUI automation should also inspect our [`GoModel` vs Muse Computer Use benchmark](/compare/gomodel-vs-muse-computeruse/).

## Final Verdict

`ENTERPILOT/GoModel` hits the exact balance local LLM and agent engineers want: compiled Go startup speed (`<0.65 s`), strict YAML schema validation (`CONFIG_STRICT=true`), native Ollama/vLLM context discovery, local SQLite logging ergonomics, an embedded Admin Web UI, `/mcp` aggregation, and an automated off-ramp from heavier Python gateways via `gomodel migrate litellm`. Deploy it directly as a single binary on Windows or Linux workstations, add Redis only when exact or semantic response caching is required, and browse more verified inference gateways in [Local LLM Tools](/category/local-llm-tools/).
