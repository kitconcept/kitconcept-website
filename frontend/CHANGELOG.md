## 2.5.0 (2026-12-23)

### Feature

- - Update to volto-light-theme 8.3.2. Add the `@kitconcept/volto-infobox-block` add-on (1.0.0-alpha.1). Fixes the header, navigation, footer and logo briefly falling back to their default look, and the page shifting while logged in, when going from non-content routes to content routes. @sneridagh 
- Update to Volto 19.9.0. Move the frontend to pnpm 12 and `@plone/pnpm-plugin-volto`, and the unit tests to Vitest 4. @sneridagh 

### Bugfix

- Fix the menu of a select in a modal closing right after opening it, if the select was partly outside of the visible part of the modal. @sneridagh 

### Internal

- - Update add-ons to match volto-light-theme 8.3.2: volto-heading-block 2.6.1, volto-highlight-block 5.4.0 and `@eeacms/volto-accordion-block` 14.1.0. @sneridagh 

## 2.4.0 (2026-12-15)

### Feature

- Add API expander & app extra to render script element with JSON-LD representation of the item. @jnptk 

### Test

- Replace the Cypress acceptance tests with Playwright: run volto-light-theme's Playwright suite (its shared `common/` tests included) as the `vlt` project, port the website-only specs, and check the example content for accessibility in a new `a11y` project. Update volto-light-theme to 8.2.1. @sneridagh 

## 2.3.0 (2026-11-27)

### Feature

- Update to volto-light-theme 8.2.0. Pasting a table into a Text block now creates a Table block. Fixes for breadcrumb overflow on mobile, untranslated Anontools aria-labels, Table block width in view mode, footer logo fallback sizing, and language selector accessible names.
  @jnptk 

### Bugfix

- Update to @kitconcept/core 2.2.1. The blocks configuration of a site or subsite no longer stays active after navigating away from it, and the Highlight and Slider block colors can now be changed through the web. @jnptk 

### Internal

- Update add-ons to match volto-light-theme 8.2.0: volto-banner-block 1.3.0, volto-button-block 5.1.0, volto-calendar-block 1.1.0, volto-carousel-block 3.1.0, volto-heading-block 2.6.0, volto-highlight-block 5.3.0, volto-introduction-block 1.5.0, volto-logos-block 4.1.0, volto-separator-block 5.1.0, volto-slider-block 7.2.0 and volto-social-media 3.1.0. Also update volto-iframe-block to 2.5.0.
  @jnptk 

## 2.2.1 (2026-11-24)

### Internal

- Update to @kitconcept/core 2.2.1. @jnptk 

## 2.2.0 (2026-11-12)

### Bugfix

- Update to Volto 19.7.0 and rebuild the frontend image with Node 24.22.3. @davisagli 

## 2.1.0 (2026-11-05)

### Feature

- Add @kitconcept/volto-maintenance-banner. @Tishasoumya-02 
- Add `@kitconcept/volto-timeline-block` add-on. @Tishasoumya-02 

### Bugfix

- Update to volto-light-theme 8.1.3. Fixes for sharing view width, event calendar block variations, accordion block width in edit mode, and mobile navigation overflow.
  @davisagli 

## 2.0.3 (2026-10-26)

### Bugfix

- Update to Volto 19.5.1 and rebuild the frontend image with Node 24.22.1. @davisagli 

## 2.0.2 (2026-10-14)

### Internal

- Update to Volto 19.5.0. @sneridagh 

## 2.0.1 (2026-10-14)

### Internal

- Update to @kitconcept/volto-light-theme 8.1.1 and @kitconcept/core 2.1.0, and bump @kitconcept/volto-introduction-block to 1.4.2 and @kitconcept/volto-logos-block to 4.0.1 to match the VLT recommended add-ons. @sneridagh 

## 2.0.0 (2026-09-18)

### Internal

- Stamp the distribution's `volto_version` during release with `uvx repoplone deps stamp-volto-version` instead of an inline Node one-liner in `.release-it.json`. @sneridagh 
- Update core and VLT. @sneridagh 

## 2.0.0-beta.10 (2026-09-10)

### Internal

- Enforce the mandatory OVERRIDE header on shadowed components in CI (shadow-headers check). 
- Upgrade Volto to 19.4.1 and Volto Light Theme to 8.0.0a32. @sneridagh 

### Test

- Add a Playwright acceptance test for the Subsite content type: it verifies a Subsite renders its own header logo (distinct from the site root) and that a descendant page inherits it, confirming the logo resolves from the nearest navigation root. @sneridagh [#86](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/86)

## 2.0.0-beta.9 (2026-09-04)

### Feature

- Add a Playwright-based acceptance test setup with backend reset, cookie consent, login, content, and accessibility helpers, smoke tests, Makefile targets, and CI integration. @sneridagh 

### Internal

- Upgrade @plone/volto to version 19.3.1. @ericof [#87](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/87)
- Upgrade @kitconcept/volto-contact-block to version 1.0.0-alpha.6. @ericof 
- Upgrade @kitconcept/volto-iframe-block to version 2.4.1. @ericof 

### Test

- Run block accessibility checks against the retained ``/qa/block`` fixtures and remove checks for fixtures that no longer exist. @sneridagh 

# Changelog

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/volto/developer-guidelines/contributing.html#create-a-pull-request
-->

<!-- towncrier release notes start --> 

## 2.0.0-beta.8 (2026-07-28)

### Feature

- Add control panel for GDPR / DSGVO settings. @davisagli 
- Add tracker, tracker options and privacy URL fields to the DSGVO control panel. @iFlameing 

### Internal

- Upgrade to @kitconcept/core 2.0.0-beta.7 @ericof [#81](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/81)

## 2.0.0-beta.7 (2026-07-14)

## 2.0.0-beta.6 (2026-07-10)

### Feature

- Upgrade @plone/volto-form-block to version 1.0.0-alpha.3 @ericof [#73](https://github.com/kitconcept/kitconcept-website/issue/73)

### Internal

- Upgrade to @kitconcept/core 2.0.0-beta.4 @ericof [#73](https://github.com/kitconcept/kitconcept-website/issue/73)

## 2.0.0-beta.5 (2026-07-06)

### Feature

- Upgrade to @kitconcept/core 2.0.0-beta.3 @ericof [#72](https://github.com/kitconcept/kitconcept-website/issue/72)

### Internal

- Volto 19.1.5. @sneridagh 

## 2.0.0-beta.4 (2026-07-02)

### Feature

- Upgraded @kitconcept/core to version 2.0.0-beta.2. @ericof [#70](https://github.com/kitconcept/kitconcept-website/issue/70)

## 2.0.0-beta.3 (2026-06-30)

## 2.0.0-beta.2 (2026-06-25)

### Internal

- Fix tests for Plone 6.2.0 @sneridagh [#43](https://github.com/kitconcept/kitconcept-website/issue/43)

## 2.0.0-beta.1 (2026-06-23)

### Feature

- Add Person content type styled @iRohitSingh [#41](https://github.com/kitconcept/kitconcept-website/issue/41)
- Upgrade kitconcept-core to version 2.0.0-beta.1. @ericof [#66](https://github.com/kitconcept/kitconcept-website/issue/66)

## 2.0.0-alpha.27 (2026-06-12)

### Bugfix

- Removes the "View" select from the "More" menu in the Toolbar.
  Upgrade to Volto 19.1.4.
  See https://github.com/plone/volto/releases/tag/19.1.4
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a30 @sneridagh 
- Update to VLT and Volto 19.1.2. @sneridagh

  See https://github.com/plone/volto/releases/tag/19.1.2
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a29 

## 2.0.0-alpha.26 (2026-06-08)

### Bugfix

- Fixed accordion does not work with the "Order" tab. Use `@eea/volto-accordion-block` 12.0.0. @Tishasoumya-02 
- Upgrade Volto 19.1.0 @sneridagh 

### Internal

- Added acceptance tests infrastructure. @sneridagh [#30](https://github.com/kitconcept/kitconcept-website/issue/30)

## 2.0.0-alpha.25 (2026-05-26)

## 2.0.0-alpha.24 (2026-05-15)

### Bugfix

- Update to core 2a18 and VLT 2a28. @sneridagh 

## 2.0.0-alpha.23 (2026-05-06)

### Internal

- Update to @kitconcept/core 2.0.0a18 (no significant frontend changes). @davisagli 

## 2.0.0-alpha.22 (2026-05-06)

### Bugfix

- Update to k.core 2a16.
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a15
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a16 @sneridagh 

## 2.0.0-alpha.21 (2026-05-04)

### Bugfix

- Upgrade to Volto 19a33.
  Language fix. @sneridagh 

## 2.0.0-alpha.20 (2026-04-30)

### Bugfix

- Update to Volto 19a32.
  https://github.com/plone/volto/releases/tag/19.0.0-alpha.32 @sneridagh 

## 2.0.0-alpha.19 (2026-04-30)

### Bugfix

- Upgrade Volto 19a31 and VLT 8a24.
  https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a24 @sneridagh 

## 2.0.0-alpha.18 (2026-04-22)

## 2.0.0-alpha.17 (2026-04-22)

### Internal

- Rerelease of 2a16. @sneridagh 

## 2.0.0-alpha.16 (2026-04-21)

## 2.0.0-alpha.15 (2026-04-21)

### Bugfix

- Update to volto-light-theme 8.0.0a20 (footer improvements). @davisagli 

## 2.0.0-alpha.14 (2026-04-17)

### Bugfix

- Update VLT 8a19 and Volto 19a29. @sneridagh 

## 2.0.0-alpha.13 (2026-03-31)

### Feature

- Add ContactList block. @iFlameing 
- See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a14 @sneridagh 

## 2.0.0-alpha.12 (2026-03-09)

### Feature

- Added add-on @plone-collective/volto-image-editor. @sneridagh 

## 2.0.0-alpha.11 (2026-03-04)

### Feature

- Update to VLT 8a17.
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a17 @sneridagh [#vlt8a17](https://github.com/kitconcept/kitconcept-website/issue/vlt8a17)

### Internal

- Added command for upgrading dependencies. @davisagli @sneridagh 

## 2.0.0-alpha.10 (2026-02-16)

### Bugfix

- Update to core 2a10.
  See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a10 @sneridagh 

## 2.0.0-alpha.9 (2026-02-09)

## 2.0.0-alpha.8 (2026-02-06)

### Bugfix

- Volto 19a23, core 2a9, VLT8a15 @sneridagh 

## 2.0.0-alpha.7 (2026-01-22)

### Internal

- Update to core 2a8.
  See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a8 @sneridagh [#core2a8](https://github.com/kitconcept/kitconcept-website/issue/core2a8)

## 2.0.0-alpha.6 (2025-12-08)

### Feature

- Update to core 2a5:
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a5 @sneridagh 

## 2.0.0-alpha.5 (2025-12-01)

### Internal

- Several fixes. Update core 2a4. @sneridagh 

## 2.0.0-alpha.4 (2025-11-29)

### Internal

- Update to core 2a3. @sneridagh 

## 2.0.0-alpha.3 (2025-11-14)

### Internal

- Added `@plone/volto-form-block` to the party. @sneridagh 

## 2.0.0-alpha.2 (2025-11-14)

## 2.0.0-alpha.1 (2025-11-14)

### Feature

- Upgrade @kitconcept/core to version 2.0.0-alpha.1. @ericof 
- Upgrade @plone/volto to version 19.0.0-alpha.12. @ericof 

### Internal

- Added missing volto-logos-block. @sneridagh 
- Update to core 2a2. @sneridagh 
- Upgrade @plonegovbr/volto-social-media to version 3.0.0-alpha.0. @ericof 

## 2.0.0-alpha.0 (2025-11-05)

### Breaking

- Modernized setup, use VLT 8.
  Removed local CSS TTW override, since now it lives in core. @sneridagh [#2](https://github.com/kitconcept/kitconcept-website/issue/2)

## 1.0.0-alpha.1 (2025-09-04)

### Feature

- Initial release of @kitconcept/website. @ericof 

### Internal

- Rename the package to @kitconcept/website. @ericof
