# Repository conventions

## Content and identity

- Use a quoted, stable ID. Domain `"01"` and lesson `"01.01"` keep their IDs when a title or recommended order changes. The tuple `(kind, id, lang)` identifies one language edition.
- Use ASCII kebab-case names in `domains/NN-slug/NN-lesson-slug/`. Register new domain directories in [cairn.config.yaml](../configs/cairn.config.yaml). Historical lesson prefixes remain stable; the domain index and Learning Path express recommended order.
- Maintain English and Vietnamese editions of core learning material. Project rules, tooling design, and operational records default to English. Place both links near the title of paired pages.
- The [metadata schema](../schemas/doc-metadata.schema.json) defines indexed records. Use `kind`, `id`, `title`, `lang`, and `status` on indexed editions. Use `draft`, `ready`, and `archived` for editorial readiness. Keep shared teaching fields on the English lesson README and put achieved depth in the [progress ledger input](../progress/ledger.yaml).
- Prerequisites use lesson IDs and minimum depths. Keep citations with the text they support, external study mappings in local `refs/`, and internal editorial lineage in `derived_from`.
- Every Markdown document under a lesson's `docs/` or `outputs/` needs YAML frontmatter. Along with the schema's core fields, include a localized `description`, the source lesson in `derived_from`, and an explicit `publish` flag. Use `kind: article` for a lesson explanation and `kind: reference` for a reusable output. Keep the ID and lesson lineage aligned across language editions. Shared article tags can live on the English edition.
- Put learning outcomes in the lesson README as capabilities the learner should demonstrate. Use `outputs/` for durable reference artifacts, such as a worked result, annotated figure, or a reusable checklist. Create the folder when there is an artifact worth keeping and link it from both lesson READMEs. Include inputs, a reproduction command or method, and a short interpretation for numerical results. Put raw runs in `temp/` and link reviewed learner work through the [progress guide](../progress/README.md).
- Use the [lesson coverage guide](lesson-coverage.md) to set the scope, match practice and checks to the target depth, and choose a document template. Define unfamiliar symbols at first use and add a short notation key when several recur.

## Review and publishing

- Branch from `develop` for substantive changes, review the diff and checks, and promote reviewed work to `main`.
- An edition can enter a public export plan when it declares `publish: true`, has `status: ready`, and provides a description. Publication settings are per language. Use quoted ISO dates for real publication events.
- Write `description` as a short, localized summary of the question and takeaway. For an article, add `publication.subtitle` when it gives useful context. Supply `publication.cover_alt` with `publication.cover`. Use `published_on` for first publication and `updated_on` for a later substantial revision. Leave those dates unset until the events occur. [Google Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article) · [Open Graph image properties](https://ogp.me/#structured)
- Use repository-relative Markdown links for bundled assets and articles. Each linked local article must be eligible for the same bundle and assets must be tracked. A bundle preserves the repository-relative file layout; the target site can use the slug and manifest to establish routes.
- The export manifest groups language editions by `translation_key` from `kind:id`. Each edition keeps its own language and slug, alongside the source path and Git commit for traceability.
- Put repository navigation or local lab links between standalone `<!-- cairn:repo-only -->` and `<!-- /cairn:repo-only -->` lines. The exporter removes that block before calculating reading time and bundling links. Keep the article's explanations and citations in its public body.
- Update the English lesson entry, its Vietnamese edition when applicable, and the input that owns progress or ordering. Regenerate any derived views before review.
