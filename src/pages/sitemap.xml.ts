import type { APIRoute } from 'astro';
import { getSiteContent, categorySlug, routeFor, href } from '../lib.js';
export const GET: APIRoute = async ({ site }) => {
  const { posts, categories } = await getSiteContent();
  const paths = ['/', '/about/', '/journal/', '/projects/', '/university-work/', '/year-3/', ...posts.map(routeFor), ...categories.map((c) => `/category/${categorySlug(c)}/`)];
  const urls = [...new Set(paths)].map((path) => `<url><loc>${new URL(href(path), site)}</loc></url>`).join('');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls}</urlset>`, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
