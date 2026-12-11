// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import { readFileSync } from 'node:fs';

// Written by scripts/build.py from data/meta.yaml
const meta = JSON.parse(readFileSync(new URL('./src/generated/meta.json', import.meta.url), 'utf-8'));
const repoUrl = `https://github.com/${meta.owner}/${meta.repo}`;

export default defineConfig({
  site: `https://${meta.owner}.github.io`,
  base: `/${meta.repo}`,
  integrations: [
    starlight({
      title: meta.title,
      description: meta.description,
      social: [{ icon: 'github', label: 'GitHub', href: repoUrl }],
      editLink: { baseUrl: `${repoUrl}/edit/main/data/` },
      lastUpdated: false,
      customCss: ['./src/styles/custom.css'],
      sidebar: [
        {
          label: 'Start here',
          items: [
            { label: 'Overview', link: '/' },
            { label: 'Explore & filter', link: '/explore/' },
            { label: 'How to read this list', link: '/legend/' },
          ],
        },
        { label: 'The stack', items: [{ autogenerate: { directory: 'stack' } }] },
        { label: '🇧🇷 Português', link: '/portugues/' },
        { label: 'Contributing', link: '/contributing/' },
      ],
    }),
  ],
});
