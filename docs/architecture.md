# Cairn repository tooling

The repository keeps authored Markdown and structured input in Git. The commands under `scripts/` use the parsers and validators in `tools/`. Run them as modules from the repository root.

| Input | Tool | Output |
| --- | --- | --- |
| [Configuration](../configs/cairn.config.yaml), roadmap, and overview | `scripts.sync_roadmap` | Checks domain coverage and generates [master-domains.md](../roadmap/master-domains.md). The prose roadmap remains human-authored. |
| Markdown frontmatter, domain tree, links, and schemas | `scripts.validate_repo` | Checks required fields, identities, references, bilingual lineage, prerequisite cycles, minimum depths, linked files, and folder names. |
| [Progress entries](../progress/ledger.yaml) and lesson index | `scripts.build_ledger` | Generates [ledger.md](../progress/ledger.md) from actual evidence entries. |
| Opted-in editions and [export field mapping](../configs/export.articles.yaml) | `scripts.export_articles` | Previews a portable Markdown bundle. The explicit `--write` command builds it under `temp/articles/` with linked assets and a commit manifest. |

The [schemas](../schemas/doc-metadata.schema.json) use JSON Schema Draft 2020-12. Python checks relationships that span documents and files. ruamel.yaml supports the round-trip helper for metadata edits, while Markdown validation uses parsed links and ignores fenced examples. [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12) · [ruamel.yaml round-trip support](https://yaml.dev/doc/ruamel.yaml/overview/)

The `uv.lock` file pins tooling dependencies. The root `.python-version` selects Python 3.15, and CI tests 3.12 and 3.15. The `testpaths` setting in [pyproject.toml](../pyproject.toml) makes the root pytest command, `make test`, and CI collect tests from both `tests/` and `domains/`. Keep lesson test filenames unique across the suite and include a runnable command in each lab README. [pytest test discovery](https://docs.pytest.org/en/latest/explanation/goodpractices.html#conventions-for-python-test-discovery)

Choose Python and dependencies for each lab at the lab or project boundary. GitHub Actions uses read-only repository permissions and commit-pinned actions. [uv Python versions](https://docs.astral.sh/uv/concepts/python-versions/) · [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)

Repository skills live in `.agents/skills/`. They integrate with the existing path, templates, validators, and ledger. Site deployment, platform routing, and rendering belong to a future publishing integration. [OpenAI skill authoring guide](https://learn.chatgpt.com/docs/build-skills) · [Agent Skills specification](https://agentskills.io/specification)
