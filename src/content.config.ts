import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const universityPosts = defineCollection({
  loader: glob({ base: './src/content/university-posts', pattern: '**/*.md' }),
  schema: z.object({
    title: z.string(),
    date: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, 'Use YYYY-MM-DD for dates.'),
    slug: z.string().regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/, 'Use a lowercase, hyphenated slug.'),
    module: z.string(),
    excerpt: z.string().optional(),
    tags: z.array(z.string()).default([]),
  }),
});

export const collections = { universityPosts };
