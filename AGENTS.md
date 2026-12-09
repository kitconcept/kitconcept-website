# AGENTS.md

This file applies to the repository root and all subdirectories unless a deeper `AGENTS.md` overrides it.
When working inside `frontend/core`, always read the closer Volto `AGENTS.md` files there first.

## Repository Overview

This repository is the `kitconcept-website` monorepo: a Plone distribution with backend, frontend, docs, and deployment support.
It is split into three main working areas plus project-wide tooling:

- `backend/` - Plone backend, policy/distribution package, Python toolchain, site creation/export helpers
- `frontend/` - Volto-based frontend workspace, including the `@kitconcept/website` package and acceptance tests
- `docs/` - project documentation
- `devops/`, `docker-compose*.yml`, root `Makefile` - deployment, local stack, CI, and orchestration

## Monorepo Rules

- Treat the repo as a coordinated backend/frontend distribution, not as a standalone Volto package.
- Prefer the root `Makefile` for cross-stack tasks and the local `backend/` or `frontend/` Makefiles for area-specific work.
- Use `pnpm`; do not introduce `npm` or top-level `yarn` workflows.
- Keep changes scoped to the relevant area. Do not touch both backend and frontend unless the feature or bug actually spans both.
- Preserve existing generated/example content workflows in `backend/`; exported content can be intentional product data, not disposable fixtures.

## Frontend Model

- `frontend/` is a pnpm workspace with a local Volto development setup.
- The main project package is `frontend/packages/kitconcept-website` (`@kitconcept/website`).
- Most project-specific frontend work lives under `frontend/packages/kitconcept-website/src`.
- `frontend/core` is a vendored Volto core workspace. Do not touch it for normal repo work; treat it as upstream core Volto code that is out of scope unless the user explicitly asks for a core Volto change.
- Customizations, block configuration, theme styles, slots, and acceptance coverage are all part of the frontend package surface and often need coordinated updates.

## Default Validation Commands

Run the narrowest command set that matches the area you changed.

Whole repo:

```sh
make format
make lint
make test
```

Frontend only:

```sh
make -C frontend format
make -C frontend lint
make -C frontend test
```

Backend only:

```sh
make -C backend format
make -C backend lint
make -C backend test
```

## Post-Edit Rule

- After any code edit, run the linting and formatting pass for the affected area before finishing.
- For frontend changes, that means at minimum:

```sh
make -C frontend format
make -C frontend lint
```

- For backend changes, run the backend equivalents.
- If a change spans both stacks, run the root `make format` and `make lint`.

## Acceptance Tests

Acceptance tests are Playwright tests. The repository has no Cypress tests anymore; do not add any.

`frontend/playwright.config.ts` has three projects. They run serially (`workers: 1`) because tests can conflict while creating and deleting content.

- `chromium`: the website's own tests, under `frontend/acceptance/tests`. Backend: `kitconcept.website.testing.ROBOT_TESTING` (`make acceptance-backend-dev-start`).
- `vlt`: volto-light-theme's Playwright suite, from the VLT checkout that mrs-developer makes in `frontend/packages/volto-light-theme`. Same backend as `chromium`. Every VLT test runs except the ones that check VLT's own design choices, which the website makes differently (`VLT_ONLY` in `frontend/playwright.config.ts`, each with the reason). VLT's `common/` tests are the contract every VLT distribution passes: fix a failure there in VLT, don't skip it here, and do not copy VLT tests into this repository.
- `a11y`: accessibility of the website's example content (`frontend/acceptance/a11y`), for the blocks and content types that VLT's own accessibility tests do not cover. Backend: `kitconcept.website.testing.A11Y_TESTING` (`make acceptance-a11y-backend-dev-start`).

Commands (start the backend and `make acceptance-frontend-dev-start` first):

```sh
make acceptance-test                       # chromium + vlt, Playwright UI mode
make -C frontend ci-acceptance-test        # chromium + vlt, headless
make acceptance-a11y-test                  # a11y, UI mode
make -C frontend ci-acceptance-a11y-test   # a11y, headless
pnpm --dir frontend exec playwright test --project vlt
```

`FRONTEND_URL` sets the frontend URL (default `http://localhost:3000`), and `API_PATH` the backend URL the helpers use (default `http://127.0.0.1:55001/plone`).
A test frontend needs both `RAZZLE_INTERNAL_API_PATH` (the backend) and `RAZZLE_API_PATH` (the public URL the tests open): without the latter, Volto guesses the public URL from each request's Host header, and links can render as external.

The backend is reset around every `chromium` and `vlt` test, so each test creates the content it needs through the REST API.
Shared helpers: `content.ts` (`createContent`), `login.ts`, `backend.ts` (setup through the REST API), `editor.ts` (steps in the edit form: block chooser, object browser, `save`) and `accessibility.ts` (`expectNoAccessibilityViolations`).
Wait for the expected state (`expect.poll`, locator assertions) instead of fixed waits; tests must not be flaky.

CI (`.github/workflows/main.yml`, `playwright.yml`) runs each project in its own jobs: Website, A11y (on the `a11y` compose profile) and VLT in three shards.

## Editing Rules

- Read the nearest `AGENTS.md` before editing.
- Preserve the existing `Makefile`-driven workflows; do not replace them with ad hoc commands in docs or automation without a reason.
- Be careful with `mrs.developer.json`, local workspace overrides, and the vendored/frontend core relationship.
- When changing frontend behavior, consider whether the change belongs in `frontend/packages/kitconcept-website` or in the vendored Volto core area.
- When changing exported backend content or distribution setup, verify whether the change affects demo data, installation defaults, or test fixtures.

## Component Shadowing

Every shadowed Volto/add-on component committed under `frontend/packages/*/src/customizations/` MUST start with the mandatory OVERRIDE documentation header. This is enforced in CI by the `shadow-headers` job in `.github/workflows/frontend.yml` (script: `.github/scripts/check-shadow-headers.mjs`), which fails the build if the header or any required label is missing.

Required labels in the leading block comment: `OVERRIDE`, `REASON`, `FILE`, `FILE VERSION`, `DATE`. Optional: `PULL REQUEST`, `TICKET`, `CHANGELOG`, `DEVELOPER`.

Template:

```jsx
/**
 * OVERRIDE ComponentName.jsx
 * REASON: Short explanation of why this component is shadowed.
 * FILE: https://github.com/plone/volto/blob/<version>/packages/volto/src/.../ComponentName.jsx
 * FILE VERSION: Volto 19.3.1
 * DATE: 2026-09-10
 * DEVELOPER: @your-handle
 */
```

Run the check locally from `frontend/`: `pnpm check:shadow` (or `node ../.github/scripts/check-shadow-headers.mjs packages`). Asset files (`.svg`, images) cannot carry the header and are skipped automatically.

## Changelog Fragments

This repo checks for towncrier fragments in CI.

- Backend changes need a fragment under `backend/news/`
- Frontend add-on changes need a fragment under `frontend/packages/kitconcept-website/news/`
- Repo-level changes unrelated to `backend` or `frontend` may need a fragment under the root `news/`

## PR Guidance

- Create a PR only when you are told to.
- After creating a PR, make sure that a Towncrier fragment is present for the change and in the correct location. Create it if needed, following the Changelog Fragments guidance above.
