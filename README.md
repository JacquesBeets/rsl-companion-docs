# RSL Companion — Documentation

User-facing documentation for **RSL Companion**, built with
[Astro Starlight](https://starlight.astro.build) and published to GitHub Pages:

**https://jacquesbeets.github.io/rsl-companion-docs**

This repo holds documentation only. The application source lives in a separate private
repository; release assets are published to
[rsl-companion-releases](https://github.com/JacquesBeets/rsl-companion-releases).

## Working on the docs

```sh
npm install
npm run dev      # http://localhost:4321/rsl-companion-docs
npm run build    # production build into ./dist
npm run preview  # serve the built site
```

## Layout

| Path | Contents |
| --- | --- |
| `src/content/docs/start/` | Install and first-run pages |
| `src/content/docs/guides/` | One guide per dashboard tab |
| `src/content/docs/help/` | Troubleshooting, FAQ, updating |
| `src/styles/brand.css` | Palette, matched to the dashboard's gold-on-violet chrome |
| `astro.config.mjs` | Sidebar order lives here — new pages must be added to it |
| `public/` | Images and other static assets |

## Adding a page

1. Create the Markdown file under `src/content/docs/…` with `title` and `description`
   frontmatter.
2. Add it to the `sidebar` in `astro.config.mjs` — the sidebar is explicit, not generated.
3. Link between pages **relatively** (`../help/troubleshooting/`). The site is served from
   a `/rsl-companion-docs` base, so root-absolute links break.

## Screenshots

Keep them in `public/`. Free Windows tools that work well here: **ShareX** for annotated
stills, **ScreenToGif** for short recordings.

## Deployment

Pushing to `main` triggers `.github/workflows/deploy.yml`, which builds the site and
deploys it to GitHub Pages. No manual step.
