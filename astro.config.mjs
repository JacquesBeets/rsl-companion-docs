// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// Project site on GitHub Pages: https://jacquesbeets.github.io/rsl-companion-docs
// `base` must match the repo name. Internal links in Markdown are written
// relative (../help/troubleshooting/) so they survive a change of base.
export default defineConfig({
	site: 'https://jacquesbeets.github.io',
	base: '/rsl-companion-docs',
	integrations: [
		starlight({
			title: 'RSL Companion',
			description:
				'Guides, setup help and troubleshooting for RSL Companion — the gear optimizer and automation companion for Raid: Shadow Legends.',
			logo: { src: './src/assets/logo.svg', replacesTitle: false },
			customCss: ['./src/styles/brand.css'],
			social: [
				{
					icon: 'github',
					label: 'Releases',
					href: 'https://github.com/JacquesBeets/rsl-companion-releases',
				},
			],
			editLink: {
				baseUrl: 'https://github.com/JacquesBeets/rsl-companion-docs/edit/main/',
			},
			lastUpdated: true,
			sidebar: [
				{
					label: 'Getting started',
					items: [
						{ label: 'Install RSL Companion', slug: 'start/install' },
						{ label: 'Your first run', slug: 'start/first-run' },
						{ label: 'Filling your inventory', slug: 'start/first-sync' },
					],
				},
				{
					label: 'Guides',
					items: [
						{ label: 'Heroes', slug: 'guides/heroes' },
						{ label: 'Gear optimizer', slug: 'guides/optimizer' },
						{ label: 'Artifacts', slug: 'guides/artifacts' },
						{ label: 'Team Builder', slug: 'guides/teams' },
						{ label: 'Manual Farm', slug: 'guides/farm' },
						{ label: 'Daily Routine', slug: 'guides/daily' },
						{ label: 'Shard Tracker', slug: 'guides/shards' },
						{ label: 'Sell Files', slug: 'guides/sellfiles' },
						{ label: 'PVE Records', slug: 'guides/pve-records' },
					],
				},
				{
					label: 'Help',
					items: [
						{ label: 'Troubleshooting', slug: 'help/troubleshooting' },
						{ label: 'FAQ', slug: 'help/faq' },
						{ label: 'Updating & uninstalling', slug: 'help/updating' },
					],
				},
			],
		}),
	],
});
