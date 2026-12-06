import data from './data/content.json';
import moduleNames from './data/modules.json';
import { getCollection } from 'astro:content';

export const entries = data.entries;
export const pages = entries.filter((entry) => entry.type === 'page');
export const posts = entries.filter((entry) => entry.type === 'post');
export const categories = [...new Set(posts.flatMap((post) => post.categories))].sort();
export const categorySlug = (name) => name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
export const routeFor = (entry) => entry.type === 'post' ? `/${entry.date.slice(0,4)}/${entry.date.slice(5,7)}/${entry.date.slice(8,10)}/${entry.slug}/` : `/${entry.slug}/`;
const legacyRoutes = new Map(entries.map((entry) => {
  try { return [new URL(entry.link).pathname, routeFor(entry)]; } catch { return ['', routeFor(entry)]; }
}));
export const renderContent = (entry) => (entry.content || '').replace(/\b(href)=(['"])(https?:\/\/[^'"]+)\2/gi, (match, attr, quote, raw) => {
  try {
    const url = new URL(raw);
    const direct = legacyRoutes.get(url.pathname);
    if (direct) return `${attr}=${quote}${href(direct)}${url.hash}${quote}`;
    const source = new URL(data.site.url);
    if (url.origin === source.origin && url.pathname.startsWith(source.pathname)) {
      const local = `/${url.pathname.slice(source.pathname.length)}`;
      return `${attr}=${quote}${href(local)}${url.hash}${quote}`;
    }
  } catch {}
  return match;
}).replace(/<img\b(?![^>]*\balt=)/gi, `<img alt="${entry.title.replace(/["&<>]/g,' ')}"`).replace(/<img\b(?![^>]*\bloading=)/gi, '<img loading="lazy" decoding="async"');
export const basePath = import.meta.env.BASE_URL.replace(/\/$/, '');
export const href = (path) => `${basePath}${path.startsWith('/') ? path : `/${path}`}`;
export const formatDate = (date) => new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(`${date.slice(0, 10)}T12:00:00`));

const plainExcerpt = (markdown) => markdown
  .replace(/```[\s\S]*?```/g, ' ')
  .replace(/!\[([^\]]*)\]\([^)]*\)/g, '$1')
  .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
  .replace(/^\s{0,3}#{1,6}\s+/gm, '')
  .replace(/[>*_~`#]/g, ' ')
  .replace(/<[^>]*>/g, ' ')
  .replace(/\s+/g, ' ')
  .trim()
  .slice(0, 240);

export async function getSiteContent() {
  const authoredPosts = await getCollection('universityPosts');
  const allowedModules = new Set(moduleNames);
  const unknownModules = [...new Set(authoredPosts.map((post) => post.data.module).filter((name) => !allowedModules.has(name)))];
  if (unknownModules.length) {
    throw new Error(`Add these module names to src/data/modules.json before building: ${unknownModules.join(', ')}`);
  }

  const markdownPosts = authoredPosts.map((post) => ({
    id: `markdown:${post.id}`,
    source: 'markdown',
    sourceId: post.id,
    type: 'post',
    status: 'publish',
    title: post.data.title,
    slug: post.data.slug,
    date: post.data.date,
    modified: post.data.date,
    link: '',
    excerpt: post.data.excerpt || plainExcerpt(post.body || ''),
    content: post.body || '',
    categories: [post.data.module],
    tags: post.data.tags,
    images: [],
    wordCount: (post.body || '').trim().split(/\s+/).filter(Boolean).length,
  }));

  const entries = [...data.entries, ...markdownPosts];
  const posts = entries.filter((entry) => entry.type === 'post');
  const categories = [...new Set([...moduleNames, ...posts.flatMap((post) => post.categories)])].sort();
  const routes = new Map();
  for (const entry of entries) {
    const route = routeFor(entry);
    if (routes.has(route)) throw new Error(`Two content entries use the same route: ${route}`);
    routes.set(route, entry.title);
  }

  return { entries, posts, categories };
}
