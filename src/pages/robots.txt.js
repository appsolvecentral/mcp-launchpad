export function GET({ site }) {
  const baseUrl = (site?.toString() || 'https://mcp-launchpad.appsolvecentral.workers.dev').replace(/\/$/, '');
  const body = `User-agent: *
Allow: /

Sitemap: ${baseUrl}/sitemap-index.xml
`;
  return new Response(body, {
    headers: {
      'Content-Type': 'text/plain; charset=utf-8',
    },
  });
}
