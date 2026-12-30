# talboom.eu

Personal website and blog of Thijs Talboom, built as a static site with
[Astro](https://astro.build). The look is described in the
[design system](docs/design-system.md).

## Development

Requires Node.js 26 (26.15.1 or newer). With nvm, run `nvm use`.

| Command           | Action                                      |
| :---------------- | :------------------------------------------ |
| `npm install`     | Install dependencies                        |
| `npm run dev`     | Start the dev server at `localhost:4321`    |
| `npm run check`   | Type-check the project                      |
| `npm run build`   | Build the production site to `./dist/`      |
| `npm run preview` | Preview the build locally                   |

## Structure

- `src/pages/`: routes
- `src/components/`, `src/layouts/`: shared markup
- `src/content/blog/`: blog posts in Markdown
- `src/content.config.ts`: blog frontmatter schema
- `src/data/projects.ts`: projects on the homepage and projects page
- `src/styles/system.css`: design tokens and base styles
- `src/styles/global.css`: Tailwind CSS 4 setup (its reset is what the site uses)
- `scripts/illustrations.py`: draws the illustrations
- `scripts/mathijs-font.py`: builds the font of the Mathijs logo
- `public/`: files copied as-is, including the analytics script

## Blog posts

Add a Markdown file to `src/content/blog/`. `title`, `description` and `date`
are required. An optional `slug` sets the URL (default: the filename).
Posts with `published: false` are not built.

## Hosting

`Dockerfile` and `nginx.conf` build the site as Scaleway serves it. See
[deploying](docs/DEPLOYMENT.md) and [the infrastructure](infra/CLAUDE.md).

## Analytics

`public/analytics.js` posts page views and outbound clicks to `analytics.php`,
which needs PHP with PDO MySQL and an `analytics` table (`counter_name`,
`count_value`, `date`). It reads `DB_HOST`, `DB_NAME`, `DB_USER` and `DB_PASS`
from a `.env` file next to `analytics.php`. Make sure the web server refuses
requests for `.env`, since that file sits in the web root.

The Scaleway container has no PHP, so visits are not counted there.
