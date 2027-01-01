# GitHub Actions workflow definitions

[Pages deployment](deploy-pages.yml) publishes the static root page and docs; it runs the isolated static `PagesReaderTests` class on relevant pull requests and before main packaging, verifying the five evidence-axis projections against the unchanged schema, native disclosures, labels, anchors and linked documentation. PRs skip Pages configuration, packaging, upload and deployment. It is not a Foundation scientific or runtime validation workflow.

The YAML files own actual triggers, action pins, permissions, and steps. Update only when confirmed delivery requirements change. [Maintenance](../../FOUNDATION/MAINTENANCE.md) distinguishes configured jobs, actual runs and acceptance; no run is created here.
