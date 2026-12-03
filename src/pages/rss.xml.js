import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';

export async function GET(context) {
  const tools = await getCollection('tools');
  const comparisons = await getCollection('compare');

  const toolItems = tools.map((tool) => ({
    title: `${tool.data.tool_name} (${tool.data.verdict_score}/100) — ${tool.data.tagline}`,
    pubDate: tool.data.launch_date,
    description: tool.data.description,
    link: `/tool/${tool.id}/`,
  }));

  const compareItems = comparisons.map((cmp) => ({
    title: cmp.data.title,
    pubDate: cmp.data.publish_date,
    description: cmp.data.description,
    link: `/compare/${cmp.id}/`,
  }));

  const items = [...toolItems, ...compareItems].sort(
    (a, b) => new Date(b.pubDate).getTime() - new Date(a.pubDate).getTime()
  );

  return rss({
    title: 'MCP Launchpad — Verified MCP Servers & CLI Coding Agents',
    description:
      'Hardware-verified benchmarks, copy-paste mcp_config.json configs, and hands-on developer tool reviews.',
    site: context.site || 'https://mcp-launchpad.appsolvecentral.workers.dev',
    items,
    customData: '<language>en-us</language>',
  });
}
