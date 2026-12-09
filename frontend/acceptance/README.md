# Playwright acceptance tests

End-to-end tests driven by Playwright. `../playwright.config.ts` has three
projects:

- `chromium`: the website's own tests, in `tests/`.
- `vlt`: volto-light-theme's suite, from the VLT checkout in
  `../packages/volto-light-theme/frontend/acceptance/tests`. Its `common/`
  tests are shared by every VLT-based distribution: a failure there is fixed
  in VLT, not skipped here. `VLT_ONLY` in the config lists the VLT tests of
  VLT's own design choices that the website overrides, each with the reason.
- `a11y`: accessibility checks of the website's example content, in `a11y/`.

`chromium` and `vlt` run against the acceptance backend
(`kitconcept.website.testing.ROBOT_TESTING`, with `RobotRemote`), which is
reset around every test. `a11y` needs the backend with the example content
(`kitconcept.website.testing.A11Y_TESTING`) and changes nothing.

## Run the tests

Install Chromium for Playwright once:

```bash
make -C frontend install-playwright
```

Website and VLT tests, from the repository root, each in its own terminal:

```bash
make acceptance-backend-dev-start
```

```bash
make acceptance-frontend-dev-start
```

```bash
make acceptance-test
```

Accessibility tests:

```bash
make acceptance-a11y-backend-dev-start
```

```bash
make acceptance-a11y-frontend-dev-start
```

```bash
make acceptance-a11y-test
```

The `ci-` variants of the test targets (`make -C frontend ci-acceptance-test`,
`make -C frontend ci-acceptance-a11y-test`) run headless.

## Environment variables

- `FRONTEND_URL` (default `http://localhost:3000`): the frontend the tests open.
- `API_PATH` (default `http://127.0.0.1:55001/plone`): the backend the helpers
  use. `BACKEND_HOST` and `SITE_ID` build the default.

The frontend needs both `RAZZLE_INTERNAL_API_PATH` (the backend) and
`RAZZLE_API_PATH` (the public URL, the same as `FRONTEND_URL`). Without
`RAZZLE_API_PATH`, Volto guesses the public URL from each request's Host
header, and links can render as external links. The make targets set both.

## Cookie consent

The config gives every test the consent cookies of volto-dsgvo-banner, so the
banner stays closed. A test of the banner itself can opt out:

```ts
test.use({ storageState: { cookies: [], origins: [] } });
```
