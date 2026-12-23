## 6.1.7.1 (2026-12-23)

### Bugfix

- Upgrade to Plone 6.1.7.1. @mauritsvanrees 

## 6.1.7 (2026-12-15)

### Feature

- Added support for zodb-pgjsonb storage, configured with `ZODB_PGJSONB_DSN`, with optional blob storage in S3 enabled by `ZODB_PGJSONB_S3BLOBS_ENABLED`. @erral [#209](https://github.com/plone/volto/issues/209)

### Bugfix

- Upgrade to Plone 6.1.7 security release. @ericof 

### Internal

- Stop the image releases of this branch from publishing the `latest` and `6` tags, which belong to the newest release line only. @ericof [#242](https://github.com/plone/volto/issues/242)
- Changed the image test workflow to build and test the images locally instead of pushing them to Docker Hub, so it no longer needs registry credentials and also runs on Dependabot and fork pull requests. @ericof 

## 6.1.5 (2026-06-25)

### Feature

- Upgrade to Plone 6.1.5.

### Internal

- Added a scheduled workflow that dispatches the UV image build weekly to keep images in sync with upstream changes. @ericof [#203](https://github.com/plone/volto/issues/203)

## 6.1.4 (2026-01-16)

### Bugfix

- Upgrade to Plone 6.1.4.

## 6.1.3 (2025-10-02)

### Bugfix

- Upgrade to Plone 6.1.3.

## 6.1.2 (2025-06-20)


- Upgrade to Plone 6.1.2.

- Compile po files in the sources folder, where by default the packages from mx.ini are downloaded @erral


## 6.1.1 (2025-03-25)


- Upgrade to Plone 6.1.1 final.


## 6.1.1rc2 (2025-03-21)


- Upgrade to Plone 6.1.1rc2


## 6.1.1rc1 (2025-03-17)

### Features (also collected from previous changes

- Provide command to pack ZODB. @erral [#104](https://github.com/plone/volto/issues/104)

### Bugfixes

- Ensure that zope.conf customizations can never happen twice [Rudd-O] [#93](https://github.com/plone/volto/issues/93)
