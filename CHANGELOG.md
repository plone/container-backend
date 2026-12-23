## 6.0.17.1 (2026-12-23)

### Bugfix

- Upgrade to Plone 6.0.17.1 security release. @mauritsvanrees 

## 6.0.17 (2026-12-15)

### Feature

- Update from bullseye to bookworm (`python3.11-slim-bookworm`) for the base image.
  The builder image based on bullseye no longer works.
  Take over this and many other changes from the 6.1.x branch.
  @mauritsvanrees 

### Bugfix

- Remove nightly image.  We don't even create this for the current main 6.2 branch anymore.
  @mauritsvanrees 
- Upgrade to Plone 6.0.17 security release. @ericof 

### Internal

- Stop the image releases of this branch from publishing the `latest` and `6` tags, which belong to the newest release line only. @ericof [#242](https://github.com/plone/volto/issues/242)
- Changed the image test workflow to build and test the images locally instead of pushing them to Docker Hub, so it no longer needs registry credentials and also runs on Dependabot and fork pull requests. @ericof 

## 6.0.15 (2025-03-27)

### Feature

- Upgrade to Plone 6.0.15
