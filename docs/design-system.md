# Talboom design system

The look of talboom.eu: calm dusk colours, sweeping bands, heavy and thin
lettering, and illustrations made of folded facets.

Tokens and base styles live in `src/styles/system.css`. Use the tokens; do not
write a new colour or font size in a page.

## Colour

Large flat bands lead. Alternate them down the page, and end on indigo.

| Band      | Token       | Text on it       | Use                               |
| :-------- | :---------- | :--------------- | :-------------------------------- |
| Plum      | `--plum`    | white, `--gold`  | Page headers, one feature per page |
| Apricot   | `--apricot` | `--indigo`       | The most important band           |
| Blush     | `--blush`   | `--indigo`, `--muted` | Long text, lists, cards      |
| Indigo    | `--indigo`  | white, `--gold`  | Footer                            |

`--mauve`, `--rose`, `--coral` and `--indigo-light` are for backdrops and
drawings only, never for text or a band.

## Type

Open Sans, served from `public/fonts`. Headings are 800, body is 400. The
heavy and thin pairing (800 and 300) belongs to the name THIJS.TALBOOM and
nothing else. Write everything else in sentence case.

Classes: `.title`, `.heading`, `.lead`, `.small`, `.link`.

## Mathijs

The Mathijs logo has its own font, used only for that name and its headlines.
Give text the class `mathijs`, and add `on-dark` on plum and indigo bands.
Writing "Mathijs" gives the logo with its coloured M; the M in any other word
takes the text colour. `font-feature-settings: 'ss01'` colours every M.

`scripts/mathijs-font.py` builds the font. The images are in
`public/images/mathijs`, and the page `/mathijs` shows and offers everything.

## Components

| Component     | Use                                                              |
| :------------ | :--------------------------------------------------------------- |
| `Hero`        | Homepage opening                                                 |
| `PageHeader`  | Opening of every other page, with an optional drawing            |
| `SiteNav`     | Main navigation, included in both headers                        |
| `Band`        | Every section: `tone`, plus `reading` for a narrow column        |
| `Product`     | A product band with a drawing, story, status and link            |
| `ProjectCard` | A smaller project, inside `.cards`                               |
| `BlogList`    | Posts, optionally only featured ones                             |
| `Button`      | One main action per band: `light` on dark bands, `dark` on light |
| `Wordmark`    | The name                                                         |

Projects are listed in `src/data/projects.ts` and appear on both the homepage
and the projects page. Set `status` for something without a link yet.

## Illustrations

All drawings are faceted and lit from the upper right. They come from
`scripts/illustrations.py`, so new ones match. Do not mix in photos of objects,
icons or emoji. Photos of people are
cut out, printed in two colours (indigo to cream) and stand on the bottom edge
of a plum `Band` with `flush`. Small ones sit in a plum circle.
Leave the face as it is. The original portrait is `public/images/profile_pic.JPG`.

## Accessibility

Text contrast is at least 4.5:1 on its band. Links in text are underlined, and
focus is always visible. Decorative drawings have an empty `alt`.
