#!/usr/bin/env python3
"""Unified pipeline ingestion script for MCP Launchpad.

Supports both single-tool review directories (`scripts_<slug>/`) and
head-to-head comparison directories (`vs_<a>_vs_<b>/`).
Parses `blog_review_draft.md` or `blog_vs_review.md` alongside
`verified_ui_manifest.md`, normalizes frontmatter to match `src/content.config.ts`,
extracts FAQ Q&A pairs into structured frontmatter, strips trailing
`<script type="application/ld+json">` blocks from Markdown bodies, converts
`verified_ui/*.png` into `.webp` inside `public/screenshots/<slug>/` (with PNG
copy fallback if Pillow is absent), and writes the resulting file to
`src/content/tools/<slug>.md` or `src/content/compare/<slug>.md`.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None

VALID_CATEGORIES = {
    "mcp-servers",
    "cli-coding-agents",
    "ui-linters",
    "local-llm-tools",
    "dev-workflows",
}


def map_category(raw: str) -> str:
    val = raw.strip().lower()
    if val in VALID_CATEGORIES:
        return val
    if "linter" in val or "ui" in val or "design" in val:
        return "ui-linters"
    if "mcp" in val:
        return "mcp-servers"
    if "cli" in val or "agent" in val:
        return "cli-coding-agents"
    if "llm" in val or "gpu" in val or "model" in val:
        return "local-llm-tools"
    return "dev-workflows"


def parse_frontmatter(text: str) -> tuple[dict[str, str], list[dict[str, str]], list[str], str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not match:
        return {}, [], [], text
    raw_fm, body = match.group(1), match.group(2)
    data: dict[str, str] = {}
    fm_faqs: list[dict[str, str]] = []
    fm_clients: list[str] = []
    section: str | None = None
    cur_q: str | None = None

    for line in raw_fm.splitlines():
        if re.match(r"^faqs:\s*$", line):
            section = "faqs"
            continue
        if re.match(r"^supported_clients:\s*$", line):
            section = "clients"
            continue
        if section == "faqs":
            if line.startswith((" ", "\t", "-")):
                q_m = re.match(r"^\s*-\s*question:\s*(.+)$", line)
                a_m = re.match(r"^\s*answer:\s*(.+)$", line)
                if q_m:
                    cur_q = q_m.group(1).strip().strip('"').strip("'")
                elif a_m and cur_q is not None:
                    fm_faqs.append({"question": cur_q, "answer": a_m.group(1).strip().strip('"').strip("'")})
                    cur_q = None
                continue
            section = None
        elif section == "clients":
            if line.startswith((" ", "\t", "-")):
                c_m = re.match(r"^\s*-\s*(.+)$", line)
                if c_m:
                    fm_clients.append(c_m.group(1).strip().strip('"').strip("'"))
                continue
            section = None

        if ":" not in line or line.lstrip().startswith("-"):
            continue
        key, val = line.split(":", 1)
        data[key.strip()] = val.strip().strip('"').strip("'")
    return data, fm_faqs, fm_clients, body


def parse_manifest(manifest_path: Path) -> dict[str, str]:
    if not manifest_path.is_file():
        return {}
    text = manifest_path.read_text(encoding="utf-8")
    info: dict[str, str] = {}
    env_m = re.search(r"\*\*Environment:\*\*\s*(.+)", text)
    if env_m:
        info["environment"] = env_m.group(1).strip()
    date_m = re.search(r"\*\*Verification Date:\*\*\s*(\d{4}-\d{2}-\d{2})", text)
    if date_m:
        info["date"] = date_m.group(1).strip()
    repo_m = re.search(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", text)
    if repo_m:
        info["repo_url"] = repo_m.group(0).removesuffix(".git")
    return info


def extract_faqs_and_clean_body(body: str) -> tuple[list[dict[str, str]], str]:
    # Strip trailing raw <script type="application/ld+json">...</script>
    cleaned = re.sub(
        r"<script\s+type=[\"']application/ld\+json[\"'][^>]*>.*?</script>\s*",
        "",
        body,
        flags=re.DOTALL | re.IGNORECASE,
    ).strip()

    faqs: list[dict[str, str]] = []
    faq_section = re.search(
        r"^##\s+(?:Frequently Asked Questions|Comparison FAQs|FAQs)\s*\n(.*)$",
        cleaned,
        flags=re.MULTILINE | re.DOTALL | re.IGNORECASE,
    )
    if faq_section:
        section_text = faq_section.group(1)
        qa_matches = re.findall(
            r"\*\*([^*?\n]+\?)\*\*\s*\n+([^\n#]+(?:\n(?!\*\*|##)[^\n#]+)*)",
            section_text,
        )
        for q, a in qa_matches:
            faqs.append({"question": q.strip(), "answer": " ".join(a.split())})
        cleaned = cleaned[: faq_section.start()].strip()

    # Remove leading H1 if duplicated (Astro template renders H1 from frontmatter)
    cleaned = re.sub(r"^#\s+[^\n]+\n+", "", cleaned, count=1).strip()
    return faqs, cleaned


def extract_install_cmd(body: str, fm: dict[str, str], tool_name: str) -> str:
    if fm.get("install_cmd"):
        return fm["install_cmd"]
    for match in re.finditer(r"```json\s*\n(.*?)\n```", body, flags=re.DOTALL):
        try:
            obj = json.loads(match.group(1))
            servers = obj.get("mcpServers", {})
            if isinstance(servers, dict) and servers:
                first_cfg = next(iter(servers.values()))
                cmd = first_cfg.get("command", "")
                args = first_cfg.get("args", [])
                if cmd:
                    return f"{cmd} {' '.join(str(a) for a in args)}".strip()
        except Exception:
            pass
    npx_m = re.search(r"`((?:npx|uvx)\s+[^`]+)`", body)
    if npx_m:
        return npx_m.group(1).strip()
    return f"npx --yes {tool_name}"


def extract_repo_url(body: str, fm: dict[str, str], manifest: dict[str, str]) -> str:
    if fm.get("repo_url", "").startswith("http"):
        return fm["repo_url"].removesuffix(".git")
    if manifest.get("repo_url"):
        return manifest["repo_url"]
    m = re.search(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", body)
    return m.group(0).removesuffix(".git") if m else "https://github.com/example/repo"


def extract_license(body: str, fm: dict[str, str]) -> str:
    if fm.get("license"):
        return fm["license"]
    m = re.search(r"\b(MIT|Apache-2\.0|Apache 2\.0|GPL-3\.0|BSD-3-Clause|ISC)\b", body)
    return m.group(1) if m else "MIT"


def parse_score(raw: str) -> int:
    m = re.search(r"(\d{1,3})", str(raw))
    if not m:
        return 85
    return max(0, min(100, int(m.group(1))))


def process_screenshots(source_dir: Path, slug: str, repo_root: Path) -> list[str]:
    verified_dir = source_dir / "verified_ui"
    if not verified_dir.is_dir():
        return []
    out_dir = repo_root / "public" / "screenshots" / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    paths: list[str] = []
    for img_path in sorted(verified_dir.glob("*.png")):
        if Image is not None:
            dest = out_dir / f"{img_path.stem}.webp"
            with Image.open(img_path) as im:
                im.save(dest, "WEBP", quality=85, method=6)
        else:
            dest = out_dir / img_path.name
            shutil.copy2(img_path, dest)
        paths.append(f"/screenshots/{slug}/{dest.name}")
    return paths


def yaml_quote(val: str) -> str:
    escaped = val.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def build_tool_markdown(
    fm: dict[str, str],
    manifest: dict[str, str],
    slug: str,
    body: str,
    screenshots: list[str],
    faqs: list[dict[str, str]],
    clients: list[str] | None = None,
) -> str:
    for shot in screenshots:
        stem = Path(shot).stem
        body = re.sub(rf"verified_ui/{re.escape(stem)}\.(?:png|webp)", shot, body)

    title = fm.get("title") or f"{slug} Review & Benchmarks"
    description = fm.get("description") or f"Hands-on hardware verification and setup guide for {slug}."
    tool_name = fm.get("tool_name") or slug
    tagline_raw = fm.get("tagline") or description
    tagline = (tagline_raw[:92] + "...") if len(tagline_raw) > 95 else tagline_raw
    repo_url = extract_repo_url(body, fm, manifest)
    install_cmd = extract_install_cmd(body, fm, tool_name)
    license_name = extract_license(body, fm)
    category = map_category(fm.get("category", "mcp-servers"))
    test_env = fm.get("test_environment") or manifest.get("environment") or "Windows Laptop (CLI/MCP)"
    verdict_score = parse_score(fm.get("verdict_score", "90"))
    launch_date = fm.get("date") or fm.get("launch_date") or manifest.get("date") or date.today().isoformat()
    client_list = clients if clients else ["Antigravity", "Claude Code", "Cursor", "Gemini CLI"]

    lines = [
        "---",
        f"title: {yaml_quote(title)}",
        f"description: {yaml_quote(description)}",
        f"tool_name: {yaml_quote(tool_name)}",
        f"tagline: {yaml_quote(tagline)}",
        f"repo_url: {yaml_quote(repo_url)}",
        f"install_cmd: {yaml_quote(install_cmd)}",
        f"license: {yaml_quote(license_name)}",
        f"category: {yaml_quote(category)}",
        "supported_clients:",
        *[f"  - {yaml_quote(c)}" for c in client_list],
        f"test_environment: {yaml_quote(test_env)}",
        f"verdict_score: {verdict_score}",
        f"launch_date: {launch_date}",
        f"featured: {'true' if fm.get('featured', '').lower() == 'true' else 'false'}",
    ]
    if fm.get("youtube_id"):
        lines.append(f"youtube_id: {yaml_quote(fm['youtube_id'])}")

    if screenshots:
        lines.append("screenshots:")
        for s in screenshots:
            lines.append(f"  - {yaml_quote(s)}")
    else:
        lines.append("screenshots: []")

    if faqs:
        lines.append("faqs:")
        for item in faqs:
            lines.append(f"  - question: {yaml_quote(item['question'])}")
            lines.append(f"    answer: {yaml_quote(item['answer'])}")
    else:
        lines.append("faqs: []")

    lines.extend(["---", "", body, ""])
    return "\n".join(lines)


def process_compare_screenshots(source_dir: Path, fallback_slug: str, repo_root: Path) -> dict[str, str]:
    verified_dir = source_dir / "verified_ui"
    if not verified_dir.is_dir():
        return {}
    mapping: dict[str, str] = {}
    for img_path in sorted(verified_dir.rglob("*.png")):
        rel = img_path.relative_to(verified_dir)
        target_slug = rel.parts[0] if len(rel.parts) > 1 else fallback_slug
        out_dir = repo_root / "public" / "screenshots" / target_slug
        out_dir.mkdir(parents=True, exist_ok=True)
        if Image is not None:
            dest = out_dir / f"{img_path.stem}.webp"
            with Image.open(img_path) as im:
                im.save(dest, "WEBP", quality=85, method=6)
        else:
            dest = out_dir / img_path.name
            shutil.copy2(img_path, dest)
        old_rel = f"verified_ui/{rel.as_posix()}"
        mapping[old_rel] = f"/screenshots/{target_slug}/{dest.name}"
    return mapping


def build_compare_markdown(
    fm: dict[str, str],
    manifest: dict[str, str],
    tool_a: str,
    tool_b: str,
    body: str,
    faqs: list[dict[str, str]],
    shot_map: dict[str, str] | None = None,
) -> str:
    if shot_map:
        for old_rel, new_url in shot_map.items():
            body = body.replace(old_rel, new_url)
    title = fm.get("title") or f"{tool_a} vs {tool_b}: Benchmark Comparison"
    description = fm.get("description") or f"Head-to-head comparison between {tool_a} and {tool_b}."
    winner_summary = fm.get("winner_summary") or description
    pub_date = fm.get("date") or fm.get("publish_date") or manifest.get("date") or date.today().isoformat()

    lines = [
        "---",
        f"title: {yaml_quote(title)}",
        f"description: {yaml_quote(description)}",
        f"tool_a_slug: {yaml_quote(fm.get('tool_a_slug') or tool_a)}",
        f"tool_b_slug: {yaml_quote(fm.get('tool_b_slug') or tool_b)}",
        f"winner_summary: {yaml_quote(winner_summary)}",
        f"publish_date: {pub_date}",
    ]
    if faqs:
        lines.append("faqs:")
        for item in faqs:
            lines.append(f"  - question: {yaml_quote(item['question'])}")
            lines.append(f"    answer: {yaml_quote(item['answer'])}")
    else:
        lines.append("faqs: []")

    lines.extend(["---", "", body, ""])
    return "\n".join(lines)


def find_draft(source_dir: Path, is_compare: bool) -> Path | None:
    preferred = ["blog_vs_review.md", "blog_review_draft.md"] if is_compare else ["blog_review_draft.md", "blog_vs_review.md"]
    for name in preferred:
        candidate = source_dir / name
        if candidate.is_file():
            return candidate
    fallback = sorted(source_dir.glob("blog_*.md"))
    return fallback[0] if fallback else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Ingest pipeline output into Astro content collections.")
    parser.add_argument("--source-dir", required=True, help="Path to scripts_<slug>/ or vs_<a>_vs_<b>/")
    args = parser.parse_args()

    source_dir = Path(args.source_dir).resolve()
    if not source_dir.is_dir():
        print(f"ERROR: Source directory not found: {source_dir}", file=sys.stderr)
        return 1

    repo_root = Path(__file__).resolve().parent.parent
    dir_name = source_dir.name
    is_compare = dir_name.startswith("vs_") and "_vs_" in dir_name

    draft_path = find_draft(source_dir, is_compare)
    if draft_path is None:
        print(f"ERROR: No blog_review_draft.md or blog_vs_review.md found in {source_dir}", file=sys.stderr)
        return 1

    manifest = parse_manifest(source_dir / "verified_ui_manifest.md")
    raw_text = draft_path.read_text(encoding="utf-8")
    fm, fm_faqs, fm_clients, raw_body = parse_frontmatter(raw_text)
    body_faqs, cleaned_body = extract_faqs_and_clean_body(raw_body)
    faqs = fm_faqs if fm_faqs else body_faqs

    if is_compare:
        parts = dir_name[3:].split("_vs_", 1)
        tool_a, tool_b = parts[0], parts[1]
        slug = fm.get("slug") or f"{tool_a}-vs-{tool_b}"
        shot_map = process_compare_screenshots(source_dir, slug, repo_root)
        out_path = repo_root / "src" / "content" / "compare" / f"{slug}.md"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            build_compare_markdown(fm, manifest, tool_a, tool_b, cleaned_body, faqs, shot_map),
            encoding="utf-8",
        )
        print(f"Ingested comparison -> {out_path} ({len(shot_map)} screenshots, {len(faqs)} FAQs)")
        return 0

    slug = fm.get("slug") or re.sub(r"^scripts_", "", dir_name)
    screenshots = process_screenshots(source_dir, slug, repo_root)
    out_path = repo_root / "src" / "content" / "tools" / f"{slug}.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        build_tool_markdown(fm, manifest, slug, cleaned_body, screenshots, faqs, fm_clients),
        encoding="utf-8",
    )
    print(f"Ingested tool review -> {out_path} ({len(screenshots)} screenshots, {len(faqs)} FAQs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
