# Changelog

<!-- towncrier release notes start -->
## 2.5.0 (2026-12-23)

### Backend


#### Bugfix

- Fix the server error of the `translations` expander in a Subsite and its content when the site is not multilingual. Volto 19.9.0 requests it on every site. @sneridagh 


#### Internal

- - Update to kitconcept.voltolighttheme 8.3.2. @sneridagh 



### Frontend

#### Feature

- - Update to volto-light-theme 8.3.2. Add the `@kitconcept/volto-infobox-block` add-on (1.0.0-alpha.1). Fixes the header, navigation, footer and logo briefly falling back to their default look, and the page shifting while logged in, when going from non-content routes to content routes. @sneridagh 
- Update to Volto 19.9.0. Move the frontend to pnpm 12 and `@plone/pnpm-plugin-volto`, and the unit tests to Vitest 4. @sneridagh 

#### Bugfix

- Fix the menu of a select in a modal closing right after opening it, if the select was partly outside of the visible part of the modal. @sneridagh 

#### Internal

- - Update add-ons to match volto-light-theme 8.3.2: volto-heading-block 2.6.1, volto-highlight-block 5.4.0 and `@eeacms/volto-accordion-block` 14.1.0. @sneridagh 



### Project

No significant changes.




## 2.4.0 (2026-12-15)

### Backend


#### Feature

- Add `@jsonld` endpoint and expander serving schema.org JSON-LD for News Items (`NewsArticle`) and Events (`Event`). @jnptk 


#### Bugfix

- Update to kitconcept.core 2.2.2 and Plone 6.2.4. Includes security fixes. @davisagli 


#### Internal

- Add `make acceptance-a11y-backend-start`, which starts the acceptance backend with the example content for the Playwright accessibility tests. @sneridagh 



### Frontend

#### Feature

- Add API expander & app extra to render script element with JSON-LD representation of the item. @jnptk 

#### Test

- Replace the Cypress acceptance tests with Playwright: run volto-light-theme's Playwright suite (its shared `common/` tests included) as the `vlt` project, port the website-only specs, and check the example content for accessibility in a new `a11y` project. Update volto-light-theme to 8.2.1. @sneridagh 



### Project


#### Internal

- Run the acceptance tests on Playwright only in CI: the website, its example content (a11y) and volto-light-theme's suite (in four shards). Remove the Cypress workflow. @sneridagh 


#### Documentation

- Added how-to guide for adding a schema.org mapper for a custom content type. @jnptk 



## 2.3.0 (2026-11-27)

### Backend


#### Internal

- Update to kitconcept.core 2.2.1, with pas.plugins.authomatic 3.1.0, pas.plugins.oidc 2.1.0 and collective.person 1.0.0b7. Existing sites need to run the distribution upgrade steps. @jnptk 
- Update to kitconcept.voltolighttheme 8.2.0. No significant changes.
  @jnptk 



### Frontend

#### Feature

- Update to volto-light-theme 8.2.0. Pasting a table into a Text block now creates a Table block. Fixes for breadcrumb overflow on mobile, untranslated Anontools aria-labels, Table block width in view mode, footer logo fallback sizing, and language selector accessible names.
  @jnptk 

#### Bugfix

- Update to @kitconcept/core 2.2.1. The blocks configuration of a site or subsite no longer stays active after navigating away from it, and the Highlight and Slider block colors can now be changed through the web. @jnptk 

#### Internal

- Update add-ons to match volto-light-theme 8.2.0: volto-banner-block 1.3.0, volto-button-block 5.1.0, volto-calendar-block 1.1.0, volto-carousel-block 3.1.0, volto-heading-block 2.6.0, volto-highlight-block 5.3.0, volto-introduction-block 1.5.0, volto-logos-block 4.1.0, volto-separator-block 5.1.0, volto-slider-block 7.2.0 and volto-social-media 3.1.0. Also update volto-iframe-block to 2.5.0.
  @jnptk 



### Project

No significant changes.




## 2.2.1 (2026-11-24)

### Backend


#### Internal

- Update to kitconcept.core 2.2.1. @jnptk 



### Frontend

#### Internal

- Update to @kitconcept/core 2.2.1. @jnptk 



### Project

No significant changes.




## 2.2.0 (2026-11-12)

### Backend


#### Bugfix

- Update to kitconcept.core 2.1.2 and Plone 6.2.3. @davisagli 



### Frontend

#### Bugfix

- Update to Volto 19.7.0 and rebuild the frontend image with Node 24.22.3. @davisagli 



### Project

No significant changes.




## 2.1.0 (2026-11-05)

### Backend


#### Feature

- Add kitconcept.maintenancebanner. Note: There is an upgrade step to run. @Tishasoumya-02 


#### Internal

- Add Timeline block pages to the blocks catalogue and QA example content. @Tishasoumya-02 
- Update to kitconcept.voltolighttheme 8.1.3. No significant changes.
  @davisagli 



### Frontend

#### Feature

- Add @kitconcept/volto-maintenance-banner. @Tishasoumya-02 
- Add `@kitconcept/volto-timeline-block` add-on. @Tishasoumya-02 

#### Bugfix

- Update to volto-light-theme 8.1.3. Fixes for sharing view width, event calendar block variations, accordion block width in edit mode, and mobile navigation overflow.
  @davisagli 



### Project

No significant changes.




## 2.0.3 (2026-10-26)

### Backend


#### Bugfix

- Update to Plone 6.2.2.1. This includes security fixes for certifi, pip, plone.app.content, and Pillow. @davisagli 



### Frontend

#### Bugfix

- Update to Volto 19.5.1 and rebuild the frontend image with Node 24.22.1. @davisagli 



### Project

No significant changes.




## 2.0.2 (2026-10-14)

### Backend

No significant changes.




### Frontend

#### Internal

- Update to Volto 19.5.0. @sneridagh 



### Project

No significant changes.




## 2.0.1 (2026-10-14)

### Backend


#### Internal

- Update to kitconcept.voltolighttheme 8.1.1. @sneridagh 



### Frontend

#### Internal

- Update to @kitconcept/volto-light-theme 8.1.1 and @kitconcept/core 2.1.0, and bump @kitconcept/volto-introduction-block to 1.4.2 and @kitconcept/volto-logos-block to 4.0.1 to match the VLT recommended add-ons. @sneridagh 



### Project

No significant changes.




## 2.0.0 (2026-09-18)

### Backend


#### Feature

- Enable the `kitconcept.seo` behavior (SEO metadata fields) on all content types shipped by the distribution. @sneridagh [#91](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/91)


#### Internal

- Update core and VLT. @sneridagh 
- Update example content. @danalvrz 



### Frontend

#### Internal

- Stamp the distribution's `volto_version` during release with `uvx repoplone deps stamp-volto-version` instead of an inline Node one-liner in `.release-it.json`. @sneridagh 
- Update core and VLT. @sneridagh 



### Project

No significant changes.




## 2.0.0b10 (2026-09-10)

### Backend


#### Feature

- Add `Subsite` content type to the Website distribution. A Subsite is a navigation root with its own navigation, breadcrumbs, header/footer logo and theme customizations. @sneridagh [#86](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/86)


#### Bugfix

- Repoint the leftover ``/features/block`` listing queries at the retained ``/qa`` block fixtures so the demo listings resolve again. @sneridagh 


#### Internal

- Adjust QA example content: rename QA section to "Quality Assurance", add missing block descriptions (banner, carousel, form, logos), fix broken logo image references, add banner variations, add grey background variants (carousel, form, event calendar, maps) and an OpenStreetMap example to the maps block. 
- Upgrade kitconcept.voltolighttheme to 8.0.0a32. @sneridagh 
- Wrap two long strings in the DSGVO control panel schema to satisfy ruff E501 (line length) under `make lint`. No behavior change. @sneridagh 



### Frontend

#### Internal

- Enforce the mandatory OVERRIDE header on shadowed components in CI (shadow-headers check). 
- Upgrade Volto to 19.4.1 and Volto Light Theme to 8.0.0a32. @sneridagh 

#### Test

- Add a Playwright acceptance test for the Subsite content type: it verifies a Subsite renders its own header logo (distinct from the site root) and that a descendant page inherits it, confirming the logo resolves from the nearest navigation root. @sneridagh [#86](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/86)



### Project


#### Internal

- Enforce the mandatory OVERRIDE header on shadowed components in CI (shadow-headers check). 



## 2.0.0b9 (2026-09-04)

### Backend


#### Bugfix

- Synchronize the website example and QA fixtures with ``kitconcept.intranet``, including missing image and person dependencies. @sneridagh [#52](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/52)
- Remove the obsolete ``/features/block`` example branch while retaining the QA block fixtures. @sneridagh 


#### Internal

- Adjust example content. @sneridagh 



### Frontend

#### Feature

- Add a Playwright-based acceptance test setup with backend reset, cookie consent, login, content, and accessibility helpers, smoke tests, Makefile targets, and CI integration. @sneridagh 

#### Internal

- Upgrade @plone/volto to version 19.3.1. @ericof [#87](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/87)
- Upgrade @kitconcept/volto-contact-block to version 1.0.0-alpha.6. @ericof 
- Upgrade @kitconcept/volto-iframe-block to version 2.4.1. @ericof 

#### Test

- Run block accessibility checks against the retained ``/qa/block`` fixtures and remove checks for fixtures that no longer exist. @sneridagh 



### Project


#### Feature

- Add Playwright acceptance orchestration and CI coverage, stabilize Cypress search-ordering coverage, document repository conventions, and update GitHub Actions to their latest major versions. @sneridagh 



## 2.0.0b8 (2026-07-28)

### Backend


#### Feature

- Add control panel for GDPR / DSGVO settings. @davisagli 
- Add tracker, tracker options and privacy URL fields to the DSGVO control panel. @iFlameing 


#### Internal

- Upgrade kitconcept.core to version 2.0.0b7 @ericof [#81](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/81)


#### Test

- Parametrize content type `test_behaviors` with `enumerate`, so a wrong or misordered behavior is reported by index instead of a whole-tuple diff. @ericof 



### Frontend

#### Feature

- Add control panel for GDPR / DSGVO settings. @davisagli 
- Add tracker, tracker options and privacy URL fields to the DSGVO control panel. @iFlameing 

#### Internal

- Upgrade to @kitconcept/core 2.0.0-beta.7 @ericof [#81](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/81)



### Project


#### Internal

- Add docs for GDPR controlpanel. @iFlameing 
- Point towncrier `issue_format` at the GitLab issue tracker, where this project's issues are tracked. @ericof 



## 2.0.0b7 (2026-07-14)

### Backend


#### Internal

- Upgrade `pytest-plone` to version 1.1.0 and adopt its new `create_site` / `app_class` fixtures in the test suite. @ericof [#74](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/74)



### Frontend

No significant changes.


### Project

No significant changes.




## 2.0.0b6 (2026-07-10)

### Backend


#### Bugfix

- Fix python version conflict in docker builds. [@jnptk] 


#### Internal

- Upgrade kitconcept.core to version 2.0.0b4 and plone.formblock to 1.0.0a3 @ericof [#73](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/73)



### Frontend

#### Feature

- Upgrade @plone/volto-form-block to version 1.0.0-alpha.3 @ericof [#73](https://github.com/kitconcept/kitconcept-website/issue/73)

#### Internal

- Upgrade to @kitconcept/core 2.0.0-beta.4 @ericof [#73](https://github.com/kitconcept/kitconcept-website/issue/73)



### Project

No significant changes.




## 2.0.0b5 (2026-07-06)

### Backend


#### Feature

- Upgrade kitconcept.core to version 2.0.0b3 @ericof [#72](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/72)


#### Internal

- Update utils/scripts.py and scripts/create_site.py to accept additional_profiles to be used @ericof [#72](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/72)



### Frontend

#### Feature

- Upgrade to @kitconcept/core 2.0.0-beta.3 @ericof [#72](https://github.com/kitconcept/kitconcept-website/issue/72)

#### Internal

- Volto 19.1.5. @sneridagh 



### Project

No significant changes.




## 2.0.0b4 (2026-07-02)

### Backend


#### Feature

- Upgraded kitconcept.core to version 2.0.0b2. @ericof [#70](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/70)


#### Internal

- Refactored the create_site script to use helper functions from kitconcept.core. @ericof [#70](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/70)



### Frontend

#### Feature

- Upgraded @kitconcept/core to version 2.0.0-beta.2. @ericof [#70](https://github.com/kitconcept/kitconcept-website/issue/70)



### Project


#### Internal

- Updated Python version to 3.14. @ericof [#70](https://github.com/kitconcept/kitconcept-website/pull/70)



## 2.0.0b3 (2026-06-30)

### Backend


#### Internal

- Fixed missing deps in `pyproject.toml`. @sneridagh 



### Frontend

No significant changes.


### Project

No significant changes.




## 2.0.0b2 (2026-06-25)

### Backend


#### Bugfix

- Upgrade plone.volto in lock to 6.0.0 @sneridagh @jnptk [#43](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/43)



### Frontend

#### Internal

- Fix tests for Plone 6.2.0 @sneridagh [#43](https://github.com/kitconcept/kitconcept-website/issue/43)



### Project

No significant changes.




## 2.0.0b1 (2026-06-23)

### Backend


#### Feature

- Upgrade kitconcept.core to version 2.0.0b1. @ericof [#66](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/66)


#### Internal

- Delegate distribution handlers and site creation to kitconcept.core, and read site-creation answers from environment variables. @ericof 
- Remove dependencies pas.plugins.authomatic, pas.plugins.keycloakgroups. and pas.plugins.oidc, that are now provided by kitconcept.core @ericof 



### Frontend

#### Feature

- Add Person content type styled @iRohitSingh [#41](https://github.com/kitconcept/kitconcept-website/issue/41)
- Upgrade kitconcept-core to version 2.0.0-beta.1. @ericof [#66](https://github.com/kitconcept/kitconcept-website/issue/66)



### Project


#### Internal

- Updated .vscode settings to handle the new `python-envs` extension. @ericof 



## 2.0.0a27 (2026-06-12)

### Backend


#### Feature

- Automatically activate working copy support (plone.app.iterate). @jnptk 


#### Bugfix

- See https://github.com/plone/volto/releases/tag/19.1.4
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a29 @sneridagh 
- Update to VLT and Volto 19.1.2. @sneridagh

  See https://github.com/plone/volto/releases/tag/19.1.2
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a29 



### Frontend

#### Bugfix

- Removes the "View" select from the "More" menu in the Toolbar.
  Upgrade to Volto 19.1.4.
  See https://github.com/plone/volto/releases/tag/19.1.4
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a30 @sneridagh 
- Update to VLT and Volto 19.1.2. @sneridagh

  See https://github.com/plone/volto/releases/tag/19.1.2
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a29 



### Project

No significant changes.




## 2.0.0a26 (2026-06-08)

### Backend


#### Internal

- Added acceptance tests infrastructure. @sneridagh [#30](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/30)



### Frontend

#### Bugfix

- Fixed accordion does not work with the "Order" tab. Use `@eea/volto-accordion-block` 12.0.0. @Tishasoumya-02 
- Upgrade Volto 19.1.0 @sneridagh 

#### Internal

- Added acceptance tests infrastructure. @sneridagh [#30](https://github.com/kitconcept/kitconcept-website/issue/30)



### Project


#### Internal

- Added acceptance tests infrastructure. @sneridagh [#30](https://github.com/kitconcept/kitconcept-website/pull/30)



## 2.0.0a25 (2026-05-26)

### Backend


#### Feature

- Added multilingual support to the distribution: a new `available_languages` answer drives `plone.available_languages` and `plone.default_language`, and `plone.app.multilingual` is installed automatically when more than one language is selected. @ericof [#52](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/52)


#### Internal

- Pointed towncrier `issue_format` at the GitLab project where issues are now tracked. @ericof 
- Promoted creation test fixtures to class/session scope so site setup is shared across assertions. @ericof 
- Refactored registry writes during site creation into a new `kitconcept.website.utils.creation` module. @ericof 



### Frontend

No significant changes.


### Project

No significant changes.




## 2.0.0a24 (2026-05-15)

### Backend


#### Bugfix

- Update to core 2a18 and VLT 2a28. @sneridagh 



### Frontend

#### Bugfix

- Update to core 2a18 and VLT 2a28. @sneridagh 



### Project

No significant changes.




## 2.0.0a23 (2026-05-06)

### Backend


#### Bugfix

- Update to kitconcept-core 2.0.0a18 (includes fixes in plone.app.querystring). @davisagli 



### Frontend

#### Internal

- Update to @kitconcept/core 2.0.0a18 (no significant frontend changes). @davisagli 



### Project

No significant changes.




## 2.0.0a22 (2026-05-06)

### Backend


#### Bugfix

- Update to k.core 2a16.
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a15
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a16 @sneridagh 



### Frontend

#### Bugfix

- Update to k.core 2a16.
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a15
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a16 @sneridagh 



### Project

No significant changes.




## 2.0.0a21 (2026-05-04)

### Backend


#### Bugfix

- Honor the configured language during site creation. @ericof [#41](https://github.com/kitconcept/kitconcept-website/issue/41)


#### Internal

- Added `plone-stubs` to development dependencies for improved type checking. @ericof 



### Frontend

#### Bugfix

- Upgrade to Volto 19a33.
  Language fix. @sneridagh 



### Project

No significant changes.




## 2.0.0a20 (2026-04-30)

### Backend

No significant changes.




### Frontend

#### Bugfix

- Update to Volto 19a32.
  https://github.com/plone/volto/releases/tag/19.0.0-alpha.32 @sneridagh 



### Project

No significant changes.




## 2.0.0a19 (2026-04-30)

### Backend


#### Bugfix

- Upgrade Volto 19a31 and VLT 8a24.
  https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a24 @sneridagh 



### Frontend

#### Bugfix

- Upgrade Volto 19a31 and VLT 8a24.
  https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a24 @sneridagh 



### Project

No significant changes.




## 2.0.0a18 (2026-04-22)

### Backend

No significant changes.




### Frontend

No significant changes.


### Project

No significant changes.




## 2.0.0a17 (2026-04-22)

### Backend


#### Internal

- Rerelease of 2a16. @sneridagh 



### Frontend

#### Internal

- Rerelease of 2a16. @sneridagh 



### Project

No significant changes.




## 2.0.0a16 (2026-04-21)

### Backend

No significant changes.




### Frontend

No significant changes.


### Project

No significant changes.




## 2.0.0a15 (2026-04-21)

### Backend


#### Internal

- Update to kitconcept.voltolighttheme 8.0.0a20 (no changes). @davisagli 



### Frontend

#### Bugfix

- Update to volto-light-theme 8.0.0a20 (footer improvements). @davisagli 



### Project

No significant changes.




## 2.0.0a14 (2026-04-17)

### Backend


#### Bugfix

- Update VLT 8a19. @sneridagh 



### Frontend

#### Bugfix

- Update VLT 8a19 and Volto 19a29. @sneridagh 



### Project

No significant changes.




## 2.0.0a13 (2026-03-31)

### Backend


#### Feature

- Add kitconcept.contactblock. @iFlameing 
- See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a14 @sneridagh 



### Frontend

#### Feature

- Add ContactList block. @iFlameing 
- See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a14 @sneridagh 



### Project

No significant changes.




## 2.0.0a12 (2026-03-09)

### Backend

No significant changes.




### Frontend

#### Feature

- Added add-on @plone-collective/volto-image-editor. @sneridagh 



### Project

No significant changes.




## 2.0.0a11 (2026-03-04)

### Backend


#### Feature

- Update to VLT 8a17.
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a17 @sneridagh [#vlt8a17](https://github.com/kitconcept/kitconcept-website/issue/vlt8a17)


#### Internal

- Added command for upgrading dependencies. @davisagli @sneridagh 



### Frontend

#### Feature

- Update to VLT 8a17.
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a17 @sneridagh [#vlt8a17](https://github.com/kitconcept/kitconcept-website/issue/vlt8a17)

#### Internal

- Added command for upgrading dependencies. @davisagli @sneridagh 



### Project

No significant changes.




## 2.0.0a10 (2026-02-16)

### Backend


#### Bugfix

- Update to core 2a10.
  See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a10 @sneridagh 



### Frontend

#### Bugfix

- Update to core 2a10.
  See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a10 @sneridagh 



### Project

No significant changes.




## 2.0.0a9 (2026-02-09)

### Backend

No significant changes.




### Frontend

No significant changes.


### Project

No significant changes.




## 2.0.0a8 (2026-02-06)

### Backend


#### Bugfix

- Volto 19a23, core 2a9, VLT8a15 @sneridagh 



### Frontend

#### Bugfix

- Volto 19a23, core 2a9, VLT8a15 @sneridagh 



### Project

No significant changes.




## 2.0.0a7 (2026-01-22)

### Backend


#### Internal

- Update to core 2a8.
  See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a8 @sneridagh [#core2a8](https://github.com/kitconcept/kitconcept-website/issue/core2a8)



### Frontend

#### Internal

- Update to core 2a8.
  See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a8 @sneridagh [#core2a8](https://github.com/kitconcept/kitconcept-website/issue/core2a8)



### Project


#### Internal

- Move CI versions check to (already existing) unit test. @sneridagh 



## 2.0.0a6 (2025-12-08)

### Backend


#### Feature

- Update to core 2a5:
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a5 @sneridagh 



### Frontend

#### Feature

- Update to core 2a5:
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a5 @sneridagh 



### Project

No significant changes.




## 2.0.0a5 (2025-12-01)

### Backend


#### Internal

- Several fixes. Update core 2a4. @sneridagh 



### Frontend

#### Internal

- Several fixes. Update core 2a4. @sneridagh 



### Project

No significant changes.




## 2.0.0a4 (2025-11-29)

### Backend


#### Internal

- Update to core 2a3. @sneridagh 



### Frontend

#### Internal

- Update to core 2a3. @sneridagh 



### Project

No significant changes.




## 2.0.0a3 (2025-11-14)

### Backend

No significant changes.




### Frontend

#### Internal

- Added `@plone/volto-form-block` to the party. @sneridagh 



### Project

No significant changes.




## 2.0.0a2 (2025-11-14)

### Backend

No significant changes.




### Frontend

No significant changes.


### Project

No significant changes.




## 2.0.0a1 (2025-11-14)

### Backend


#### Feature

- Upgrade kitconcept.core to version 2.0.0a1. @ericof 


#### Internal

- Update to core 2a2. @sneridagh 
- Use `plone/server-builder` and `plone/server-prod-config` as base images. @ericof 



### Frontend

#### Feature

- Upgrade @kitconcept/core to version 2.0.0-alpha.1. @ericof 
- Upgrade @plone/volto to version 19.0.0-alpha.12. @ericof 

#### Internal

- Added missing volto-logos-block. @sneridagh 
- Update to core 2a2. @sneridagh 
- Upgrade @plonegovbr/volto-social-media to version 3.0.0-alpha.0. @ericof 



### Project


#### Internal

- Deploy to plone-website.kitconcept.com, plone-website.kitconcept.io, plone-website.kitconcept.dev. @ericof 
- Fix GHA workflow for tag and deploy. @ericof 
- Refactor GHA for manual deployment. @ericof 
- Update to core 2a2. Rename add-on internal folder. @sneridagh 



## 2.0.0a0 (2025-11-05)

### Backend


#### Breaking

- Use core 2.0.0a0. @sneridagh [#2](https://github.com/kitconcept/kitconcept-website/issue/2)


#### Internal

- Convert kitconcept.website to native namespace. @ericof 



### Frontend

#### Breaking

- Modernized setup, use VLT 8.
  Removed local CSS TTW override, since now it lives in core. @sneridagh [#2](https://github.com/kitconcept/kitconcept-website/issue/2)



### Project

No significant changes.




## 1.0.0a1 (2025-09-04)

### Backend


#### Feature

- Initial release of kitconcept.website. @ericof 


#### Internal

- Rename the package to kitconcept.website. @sneridagh 



### Frontend

#### Feature

- Initial release of @kitconcept/website. @ericof 

#### Internal

- Rename the package to @kitconcept/website. @ericof 



### Project


#### Internal

- Rename the repository to kitconcept-website. @ericof 



