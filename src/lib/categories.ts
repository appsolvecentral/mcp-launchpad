export const CATEGORY_ENUM = [
  'mcp-servers',
  'cli-coding-agents',
  'ui-linters',
  'local-llm-tools',
  'dev-workflows',
] as const;

export type CategorySlug = (typeof CATEGORY_ENUM)[number];

export interface CategoryMeta {
  slug: CategorySlug;
  name: string;
  shortLabel: string;
  tagline: string;
  description: string;
  overview: string[];
}

export const CATEGORIES: Record<CategorySlug, CategoryMeta> = {
  'mcp-servers': {
    slug: 'mcp-servers',
    name: 'MCP Servers',
    shortLabel: 'MCP Servers',
    tagline: 'Verified Model Context Protocol servers for Stdio & SSE tool use.',
    description:
      'Hands-on benchmarks, copy-paste mcp_config.json snippets, and live Windows/Linux verification for Model Context Protocol (MCP) servers.',
    overview: [
      'Model Context Protocol (MCP) servers have quickly become the universal adapter layer for AI coding agents. Instead of writing bespoke glue code for every IDE or terminal assistant, a single Stdio or Streamable HTTP server exposes deterministic tools, resources, and prompts to Antigravity, Claude Code, Cursor, Gemini CLI, Codex, and OpenCode simultaneously.',
      'However, most MCP directories only scrape GitHub READMEs without ever running the server. In practice, broken npx paths, undocumented environment variables, silent Windows path-escaping bugs, and bloated tool schemas that consume 15,000 context tokens before you even ask a question are everywhere.',
      'Every MCP server listed in this hub is executed live on real hardware—either a standard Windows 11 developer laptop (Node.js / Python uvx) or a Kaggle T4 x2 GPU instance for inference-backed servers. We inspect the JSON-RPC handshake, measure startup latency, count exposed tools, and verify that the published configuration works without leaking local secrets or absolute user paths.',
      'When evaluating an MCP server for daily production use, prioritize three signals: zero-config npx or uvx launchability, tight schema discipline (clear parameter descriptions and compact return payloads), and graceful error messages when an external binary or API key is missing. Below you will find every verified MCP server ranked by our live Verdict Score.',
    ],
  },
  'cli-coding-agents': {
    slug: 'cli-coding-agents',
    name: 'CLI Coding Agents',
    shortLabel: 'CLI Coding Agents',
    tagline: 'Terminal-native AI coding agents tested on real repositories.',
    description:
      'Live terminal benchmarks of CLI coding agents, autonomous patch runners, and multi-agent harnesses on Windows and Linux.',
    overview: [
      'Terminal-native coding agents have changed how senior engineers ship software. Rather than copying snippets out of a browser chat window, CLI agents operate directly inside your repository: reading git diffs, running test suites, inspecting compiler errors, and iterating until checks pass.',
      'Yet CLI agents vary wildly in reliability, token efficiency, and Windows PowerShell compatibility. Some tools choke on CRLF line endings or interactive TUI rendering; others burn through API quotas with redundant file reads or hallucinate shell flags.',
      'Our CLI Coding Agents hub tests each tool end-to-end against real repositories and reproducible fixtures. We record exact install commands, cold-start times, supported model providers (local Ollama/vLLM vs. cloud APIs), sandboxing posture, and exit-code behavior in CI pipelines.',
      'Whether you want a lightweight single-binary patcher for quick refactors or a full autonomous harness that orchestrates subagents and MCP tools, compare the verified launches below to pick a tool that fits your terminal workflow without unexpected friction.',
    ],
  },
  'ui-linters': {
    slug: 'ui-linters',
    name: 'UI Linters',
    shortLabel: 'UI Linters',
    tagline: 'Deterministic design-system gates and anti-slop linters for AI UIs.',
    description:
      'Verified CLI linters, WCAG contrast solvers, and visual regression gates that prevent AI-generated UI slop.',
    overview: [
      'AI coding agents are remarkably good at wiring up React, Astro, or Tailwind components—and remarkably predictable at producing generic "AI slop" when left without deterministic guardrails. Purple-pink gradients, low-contrast muted text, stripped focus rings, and non-responsive 100vh shells slip into pull requests whenever visual quality is judged by vibes alone.',
      'UI Linters solve this by turning taste, accessibility, and layout hygiene into machine-checkable rules. The best tools in this category run offline in milliseconds, emit exact file:line diagnostics, enforce WCAG 2.2 AA/AAA contrast ratios, and expose MCP tools so your coding agent can self-correct before finishing a turn.',
      'In this hub, we benchmark each linter against intentionally broken TSX/CSS fixtures as well as clean production components. We verify false-positive rates, auto-fixer safety (--dry-run diffs), Tailwind v4 / shadcn token compatibility, and CI exit codes.',
      'Use the ranked list below to add deterministic design gates to your pre-commit hooks or agent delivery pipelines.',
    ],
  },
  'local-llm-tools': {
    slug: 'local-llm-tools',
    name: 'Local LLM Tools',
    shortLabel: 'Local LLM Tools',
    tagline: 'Quantized runners, gateways, and GPU benchmarks tested on T4 & laptops.',
    description:
      'Real tokens-per-second benchmarks, VRAM footprints, and OpenAI-compatible gateways tested on local laptops and Kaggle T4 x2 GPUs.',
    overview: [
      'Running open-weight models locally or on free/low-cost cloud GPUs gives developers privacy, predictable costs, and offline resilience. Between GGUF quantizations, vLLM, Ollama, and lightweight OpenAI-compatible gateways, the local LLM ecosystem moves faster than almost any other layer of the stack.',
      'Unfortunately, benchmark charts in announcement blog posts rarely reflect what happens on a developer laptop or a 16 GB T4 GPU. Context-window KV-cache overhead, tool-calling template bugs, and slow cold starts can turn a promising model runner into an unusable bottleneck.',
      'Every tool in our Local LLM Tools hub is benchmarked on real hardware—either CPU/iGPU on a Windows laptop for lightweight utilities or Kaggle Free GPU (T4 x2, 32 GB combined VRAM) for heavier inference stacks. We report real tokens/sec, peak RAM/VRAM usage, and whether structured JSON / MCP tool calling works reliably.',
      'Browse the verified tools below to build a fast, private inference layer for your coding agents and automated pipelines.',
    ],
  },
  'dev-workflows': {
    slug: 'dev-workflows',
    name: 'Dev Workflows',
    shortLabel: 'Dev Workflows',
    tagline: 'Automation harnesses, benchmark suites, and developer productivity CLIs.',
    description:
      'Verified developer workflow tools, evaluation harnesses, and repo automation utilities tested live on Windows and Linux.',
    overview: [
      'Individual models and MCP servers are only half the story; the real leverage comes from the surrounding developer workflows—evaluation harnesses, automated screenshot/QA pipelines, repo indexers, and CI/CD verification scripts that tie everything together.',
      'Tools in the Dev Workflows category focus on repeatable engineering hygiene: benchmarking screen/UI understanding, automating browser or terminal recordings, validating structured outputs, and keeping multi-agent repositories deterministic.',
      'We test every workflow utility from a fresh clone or npx/uvx invocation, checking for hidden OS assumptions, undocumented dependencies, and actual runtime speed. Tools that require fragile manual setup or fail on standard Windows/Linux paths are penalized transparently in our Verdict Score.',
      'Explore the ranked launches below to upgrade your local engineering stack with battle-tested, zero-fluff utilities.',
    ],
  },
};

export const CATEGORY_LIST: CategoryMeta[] = Object.values(CATEGORIES);
