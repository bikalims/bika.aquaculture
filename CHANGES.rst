Changelog
=========


1.0.2 (2026-12-15)
------------------

This release introduces Bika Aquaculture for Ingwe 4.3 on SENAITE 2.7.
It includes a Docker Compose configuration with pinned dependencies.

- Start two clients against ZEO. The first creates the bikalims site and
  activates the default add-ons before the second starts.
- Pin Bika Reports 1.0.2 for the corrective workflow and catalog upgrade.
- Require all samples on a multi-sample COA to share a case. Keep the
  COA number available to the preview when it shows a validation warning.
- Use the accreditation logo URL supplied by SENAITE Impress.
- Add Docker Compose support for building Bika Aquaculture from the
  local checkout with dependency revisions pinned in release.cfg.
- Support Dexterity Protocol and Pond forms on SENAITE 2.7.
- Restore the laboratory COA disclaimer from retained Archetypes data.
- Declare the COA, Extras and Sample Point Locations dependencies.


1.0a1 (unreleased)
------------------

- Initial release.
  [lunga001]
