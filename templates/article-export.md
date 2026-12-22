# Article export checklist

Use the [knowledge article template](knowledge-article.md) for the article itself. Review each language edition before opting it into export.

- Check the title and localized description. Keep the stable article ID across translations. For a lesson article, record the corresponding lesson ID in `derived_from`, for example `derived_from: ["lesson:01.03"]`.
- Use portable Markdown and review attribution in the prose. Keep language switch and local lab links in the repository navigation block. Review links and assets against the [publishing conventions](../docs/conventions.md#review-and-publishing).
- Add authors, publication dates, and a canonical URL when applicable. Use `publication.slug` for a custom URL slug and `publication.subtitle` for context. If an edition has a cover, set both `publication.cover` and `publication.cover_alt`.
- Set `status: ready` and `publish: true` for the approved edition. Run `uv run --locked python -m scripts.export_articles` to inspect the export plan.
