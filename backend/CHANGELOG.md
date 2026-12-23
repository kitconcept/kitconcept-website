# Changelog

<!-- towncrier release notes start -->

## 2.5.0 (2026-12-23)


### Bugfix

- Fix the server error of the `translations` expander in a Subsite and its content when the site is not multilingual. Volto 19.9.0 requests it on every site. @sneridagh 


### Internal

- - Update to kitconcept.voltolighttheme 8.3.2. @sneridagh 

## 2.4.0 (2026-12-15)


### Feature

- Add `@jsonld` endpoint and expander serving schema.org JSON-LD for News Items (`NewsArticle`) and Events (`Event`). @jnptk 


### Bugfix

- Update to kitconcept.core 2.2.2 and Plone 6.2.4. Includes security fixes. @davisagli 


### Internal

- Add `make acceptance-a11y-backend-start`, which starts the acceptance backend with the example content for the Playwright accessibility tests. @sneridagh 

## 2.3.0 (2026-11-27)


### Internal

- Update to kitconcept.core 2.2.1, with pas.plugins.authomatic 3.1.0, pas.plugins.oidc 2.1.0 and collective.person 1.0.0b7. Existing sites need to run the distribution upgrade steps. @jnptk 
- Update to kitconcept.voltolighttheme 8.2.0. No significant changes.
  @jnptk 

## 2.2.1 (2026-11-24)


### Internal

- Update to kitconcept.core 2.2.1. @jnptk 

## 2.2.0 (2026-11-12)


### Bugfix

- Update to kitconcept.core 2.1.2 and Plone 6.2.3. @davisagli 

## 2.1.0 (2026-11-05)


### Feature

- Add kitconcept.maintenancebanner. Note: There is an upgrade step to run. @Tishasoumya-02 


### Internal

- Add Timeline block pages to the blocks catalogue and QA example content. @Tishasoumya-02 
- Update to kitconcept.voltolighttheme 8.1.3. No significant changes.
  @davisagli 

## 2.0.3 (2026-10-26)


### Bugfix

- Update to Plone 6.2.2.1. This includes security fixes for certifi, pip, plone.app.content, and Pillow. @davisagli 

## 2.0.2 (2026-10-14)

No significant changes.


## 2.0.1 (2026-10-14)


### Internal

- Update to kitconcept.voltolighttheme 8.1.1. @sneridagh 

## 2.0.0 (2026-09-18)


### Feature

- Enable the `kitconcept.seo` behavior (SEO metadata fields) on all content types shipped by the distribution. @sneridagh [#91](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/91)


### Internal

- Update core and VLT. @sneridagh 
- Update example content. @danalvrz 

## 2.0.0b10 (2026-09-10)


### Feature

- Add `Subsite` content type to the Website distribution. A Subsite is a navigation root with its own navigation, breadcrumbs, header/footer logo and theme customizations. @sneridagh [#86](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/86)


### Bugfix

- Repoint the leftover ``/features/block`` listing queries at the retained ``/qa`` block fixtures so the demo listings resolve again. @sneridagh 


### Internal

- Adjust QA example content: rename QA section to "Quality Assurance", add missing block descriptions (banner, carousel, form, logos), fix broken logo image references, add banner variations, add grey background variants (carousel, form, event calendar, maps) and an OpenStreetMap example to the maps block. 
- Upgrade kitconcept.voltolighttheme to 8.0.0a32. @sneridagh 
- Wrap two long strings in the DSGVO control panel schema to satisfy ruff E501 (line length) under `make lint`. No behavior change. @sneridagh 

## 2.0.0b9 (2026-09-04)


### Bugfix

- Synchronize the website example and QA fixtures with ``kitconcept.intranet``, including missing image and person dependencies. @sneridagh [#52](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/52)
- Remove the obsolete ``/features/block`` example branch while retaining the QA block fixtures. @sneridagh 


### Internal

- Adjust example content. @sneridagh 

## 2.0.0b8 (2026-07-28)


### Feature

- Add control panel for GDPR / DSGVO settings. @davisagli 
- Add tracker, tracker options and privacy URL fields to the DSGVO control panel. @iFlameing 


### Internal

- Upgrade kitconcept.core to version 2.0.0b7 @ericof [#81](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/81)


### Test

- Parametrize content type `test_behaviors` with `enumerate`, so a wrong or misordered behavior is reported by index instead of a whole-tuple diff. @ericof 

## 2.0.0b7 (2026-07-14)


### Internal

- Upgrade `pytest-plone` to version 1.1.0 and adopt its new `create_site` / `app_class` fixtures in the test suite. @ericof [#74](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/74)

## 2.0.0b6 (2026-07-10)


### Bugfix

- Fix python version conflict in docker builds. [@jnptk] 


### Internal

- Upgrade kitconcept.core to version 2.0.0b4 and plone.formblock to 1.0.0a3 @ericof [#73](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/73)

## 2.0.0b5 (2026-07-06)


### Feature

- Upgrade kitconcept.core to version 2.0.0b3 @ericof [#72](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/72)


### Internal

- Update utils/scripts.py and scripts/create_site.py to accept additional_profiles to be used @ericof [#72](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/72)

## 2.0.0b4 (2026-07-02)


### Feature

- Upgraded kitconcept.core to version 2.0.0b2. @ericof [#70](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/70)


### Internal

- Refactored the create_site script to use helper functions from kitconcept.core. @ericof [#70](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/70)

## 2.0.0b3 (2026-06-30)


### Internal

- Fixed missing deps in `pyproject.toml`. @sneridagh 

## 2.0.0b2 (2026-06-25)


### Bugfix

- Upgrade plone.volto in lock to 6.0.0 @sneridagh @jnptk [#43](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/43)

## 2.0.0b1 (2026-06-23)


### Feature

- Upgrade kitconcept.core to version 2.0.0b1. @ericof [#66](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/66)


### Internal

- Delegate distribution handlers and site creation to kitconcept.core, and read site-creation answers from environment variables. @ericof 
- Remove dependencies pas.plugins.authomatic, pas.plugins.keycloakgroups. and pas.plugins.oidc, that are now provided by kitconcept.core @ericof 

## 2.0.0a27 (2026-06-12)


### Feature

- Automatically activate working copy support (plone.app.iterate). @jnptk 


### Bugfix

- See https://github.com/plone/volto/releases/tag/19.1.4
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a29 @sneridagh 
- Update to VLT and Volto 19.1.2. @sneridagh

  See https://github.com/plone/volto/releases/tag/19.1.2
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a29 

## 2.0.0a26 (2026-06-08)


### Internal

- Added acceptance tests infrastructure. @sneridagh [#30](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/30)

## 2.0.0a25 (2026-05-26)


### Feature

- Added multilingual support to the distribution: a new `available_languages` answer drives `plone.available_languages` and `plone.default_language`, and `plone.app.multilingual` is installed automatically when more than one language is selected. @ericof [#52](https://gitlab.kitconcept.io/kitconcept/distribution-kitconcept-website/-/work_items/52)


### Internal

- Pointed towncrier `issue_format` at the GitLab project where issues are now tracked. @ericof 
- Promoted creation test fixtures to class/session scope so site setup is shared across assertions. @ericof 
- Refactored registry writes during site creation into a new `kitconcept.website.utils.creation` module. @ericof 

## 2.0.0a24 (2026-05-15)


### Bugfix

- Update to core 2a18 and VLT 2a28. @sneridagh 

## 2.0.0a23 (2026-05-06)


### Bugfix

- Update to kitconcept-core 2.0.0a18 (includes fixes in plone.app.querystring). @davisagli 

## 2.0.0a22 (2026-05-06)


### Bugfix

- Update to k.core 2a16.
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a15
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a16 @sneridagh 

## 2.0.0a21 (2026-05-04)


### Bugfix

- Honor the configured language during site creation. @ericof [#41](https://github.com/kitconcept/kitconcept-website/issue/41)


### Internal

- Added `plone-stubs` to development dependencies for improved type checking. @ericof 

## 2.0.0a20 (2026-04-30)

No significant changes.


## 2.0.0a19 (2026-04-30)


### Bugfix

- Upgrade Volto 19a31 and VLT 8a24.
  https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a24 @sneridagh 

## 2.0.0a18 (2026-04-22)

No significant changes.


## 2.0.0a17 (2026-04-22)


### Internal

- Rerelease of 2a16. @sneridagh 

## 2.0.0a16 (2026-04-21)

No significant changes.


## 2.0.0a15 (2026-04-21)


### Internal

- Update to kitconcept.voltolighttheme 8.0.0a20 (no changes). @davisagli 

## 2.0.0a14 (2026-04-17)


### Bugfix

- Update VLT 8a19. @sneridagh 

## 2.0.0a13 (2026-03-31)


### Feature

- Add kitconcept.contactblock. @iFlameing 
- See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a14 @sneridagh 

## 2.0.0a12 (2026-03-09)

No significant changes.


## 2.0.0a11 (2026-03-04)


### Feature

- Update to VLT 8a17.
  See https://github.com/kitconcept/volto-light-theme/releases/tag/8.0.0a17 @sneridagh [#vlt8a17](https://github.com/kitconcept/kitconcept-website/issue/vlt8a17)


### Internal

- Added command for upgrading dependencies. @davisagli @sneridagh 

## 2.0.0a10 (2026-02-16)


### Bugfix

- Update to core 2a10.
  See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a10 @sneridagh 

## 2.0.0a9 (2026-02-09)

No significant changes.


## 2.0.0a8 (2026-02-06)


### Bugfix

- Volto 19a23, core 2a9, VLT8a15 @sneridagh 

## 2.0.0a7 (2026-01-22)


### Internal

- Update to core 2a8.
  See https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a8 @sneridagh [#core2a8](https://github.com/kitconcept/kitconcept-website/issue/core2a8)

## 2.0.0a6 (2025-12-08)


### Feature

- Update to core 2a5:
  https://github.com/kitconcept/kitconcept-core/releases/tag/2.0.0a5 @sneridagh 

## 2.0.0a5 (2025-12-01)


### Internal

- Several fixes. Update core 2a4. @sneridagh 

## 2.0.0a4 (2025-11-29)


### Internal

- Update to core 2a3. @sneridagh 

## 2.0.0a3 (2025-11-14)

No significant changes.


## 2.0.0a2 (2025-11-14)

No significant changes.


## 2.0.0a1 (2025-11-14)


### Feature

- Upgrade kitconcept.core to version 2.0.0a1. @ericof 


### Internal

- Update to core 2a2. @sneridagh 
- Use `plone/server-builder` and `plone/server-prod-config` as base images. @ericof 

## 2.0.0a0 (2025-11-05)


### Breaking

- Use core 2.0.0a0. @sneridagh [#2](https://github.com/kitconcept/kitconcept-website/issue/2)


### Internal

- Convert kitconcept.website to native namespace. @ericof 

## 1.0.0a1 (2025-09-04)


### Feature

- Initial release of kitconcept.website. @ericof 


### Internal

- Rename the package to kitconcept.website. @sneridagh
