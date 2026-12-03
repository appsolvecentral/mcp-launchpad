import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const faqSchema = z.object({
  question: z.string(),
  answer: z.string(),
});

const tools = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/tools' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    tool_name: z.string(),
    tagline: z.string().max(95),
    repo_url: z.string().url(),
    install_cmd: z.string(),
    license: z.string(),
    category: z.enum([
      'mcp-servers',
      'cli-coding-agents',
      'ui-linters',
      'local-llm-tools',
      'dev-workflows',
    ]),
    supported_clients: z.array(z.string()),
    test_environment: z.string(),
    verdict_score: z.number().min(0).max(100),
    launch_date: z.coerce.date(),
    featured: z.boolean().default(false),
    youtube_id: z.string().optional(),
    screenshots: z.array(z.string()),
    faqs: z.array(faqSchema),
  }),
});

const compare = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/compare' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    tool_a_slug: z.string(),
    tool_b_slug: z.string(),
    winner_summary: z.string(),
    publish_date: z.coerce.date(),
    faqs: z.array(faqSchema),
  }),
});

export const collections = { tools, compare };
