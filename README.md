# talboom.eu

Personal website and blog of Thijs Talboom, built as a static site with
[Astro](https://astro.build), React (navigation bar only) and Tailwind CSS 4.

## Development

Requires Node.js 22.23.4 or newer.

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
- `src/styles/global.css`: Tailwind setup and theme
- `public/`: files copied as-is, including the analytics script

## Blog posts

Add a Markdown file to `src/content/blog/`. `title`, `description` and `date`
are required. An optional `slug` sets the URL (default: the filename).
Posts with `published: false` are not built.

## Analytics

`public/analytics.js` posts page views and outbound clicks to `analytics.php`,
which needs PHP with PDO MySQL and an `analytics` table (`counter_name`,
`count_value`, `date`). It reads `DB_HOST`, `DB_NAME`, `DB_USER` and `DB_PASS`
from a `.env` file next to `analytics.php`. Make sure the web server refuses
requests for `.env`, since that file sits in the web root.
