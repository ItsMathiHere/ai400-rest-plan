# RestPlan — frontend

React + Vite + TypeScript + Tailwind coach dashboard.
See `../docs/RestPlan_Solution_Blueprint.md`.

> RestPlan supports the coach's decision. It does not diagnose injuries or
> autonomously prescribe training. The coach and medical staff retain final authority.

## Requirements

Node **>= 18.18** (Vite 5). Check with `node -v`.

## Setup

```bash
npm install
cp .env.example .env.local
npm run dev          # http://localhost:5173
```

`/api` is proxied to `http://localhost:8000`, so run the backend alongside it.

## Layout

```
src/
  api/          one module per backend resource; no fetch calls in components
  hooks/        data fetching and UI state (filters, sorting, mutations)
  components/
    layout/     app shell and navigation
    common/     status badges, suggestion pills, data-quality notes, states
    squad/      screen 1 — squad overview
    player/     screen 2 — player detail
    decision/   screen 3 — session decision
  pages/        route-level composition only
  data/         static copy, labels and demo fixtures
  types/        the API contract — mirrors backend/app/models/schemas.py
  styles/       Tailwind entry and design tokens
```

### Conventions

- **Components render, hooks decide.** Business logic and event handlers live in
  `src/hooks/`, not inside components.
- **No hardcoded content.** Copy, labels and demo rows come from `src/data/`.
- **Every component exports a `Readonly<[Name]Props>` interface**, pages included.
- **Theme tokens only** — no arbitrary hex values; colours come from
  `tailwind.config.js`, with a `dark:` variant on every colour class.
- **Never render unknown as zero.** A missing wellness score is an explicit
  unknown state (blueprint §4).
- **Colour is never the only signal** for a flag — pair it with text.

## Screens (blueprint §7)

1. **Squad overview** — sortable squad table with load, deviation from the
   individual baseline, match exposure, recovery availability, flag, suggestion
   and a visible reason.
2. **Player detail** — daily load against the player's own baseline, match
   minutes, recent wellness, injury/return-to-play context, the rules that
   triggered the flag and any data-quality warnings.
3. **Session decision** — the suggested option, the coach's final choice and a
   short note, saved and kept visually distinct from the suggestion.

## Design source

Layout comes from the Stitch project
`https://stitch.google.com/projects/5756887597804853866`.

To pull it down, run the `stitch-react-components` skill once the Stitch MCP
server is available in the session. It writes the screens to
`.stitch/designs/{page}.html` + `.png` and the project metadata to
`.stitch/metadata.json`; the Tailwind tokens in each file's `<head>` then
replace the empty `theme.extend` block in `tailwind.config.js`.

Stitch screens use `href="#"` placeholders throughout — every one must become a
react-router `<Link>`, including the app title in the top bar.

## Checks

```bash
npm run typecheck
npm run lint
```
