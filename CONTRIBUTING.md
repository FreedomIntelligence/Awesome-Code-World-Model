# Contributing literature

The canonical bibliography is `data/papers.json`. README paper lists, navigation and statistics badges, the annotated catalogue, and `papers.bib` are generated from this file. Edit the prose outside the README generation markers directly; update generated material through the JSON records and builder.

`README.md` and `README.zh-CN.md` are the only maintained README editions. Both use the Sec 2–7 reading organization in `data/reading-view.json`, generated through `scripts/build_catalog.py`. Manuscript-key exports and read-only TeX alignment are described in [maintenance](docs/literature/maintenance.md).

## Adding or updating a paper

1. Open the primary source and verify the exact title, author list, identifier, and first-public date.
2. Read the abstract and the sections needed for the proposed summary. Set `review_depth` to the material actually checked.
3. Search the existing catalogue for its arXiv ID, DOI, title, and aliases. Update an existing record when it is the same source; link related sources with symmetric `related_ids` when their relationship is unresolved.
4. Choose an editorial `section`, a `scope` label, semantic `code_roles`, and lifecycle `tags` using [the taxonomy](docs/taxonomy.md).
5. Write a concise mechanism or relevance summary. Record evaluation conditions that materially affect comparisons in `evidence_notes`.
6. Place the source in the relevant `repo_assignments` in `data/reading-view.json`, or retain it as further reading. Label comparisons explicitly. Maintain its auxiliary coarse-family record in `data/classification.json` for the master list; this field does not determine README placement.
7. Update `updated_on` and the literature cutoff when appropriate, then regenerate and validate:

```bash
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
git diff --check
```

The same command validates reading-part assignments, auxiliary classification coverage and review evidence, and generates both READMEs, reading guides, CSVs and master lists. The README is the primary presentation of the survey organization.

The builder requires Python 3.9 or later and has no third-party dependencies. Its checks are offline: they validate record structure and generated content. Source verification remains part of the literature review.

## Presentation and survey releases

The README is the browsing entry point. Detailed review labels and evidence notes appear in [docs/catalogue.md](docs/catalogue.md), while the [survey hub](docs/survey.md) collects manuscript resources. When the manuscript is released, add its verified paper link, citation, and accompanying materials to the hub and update `data/survey-links.json`.

The builder generates README header badges, tables, and local SVG assets so source counts and literature metadata stay synchronized with the data. Presentation-only edits keep the corpus cutoff unchanged.

`README.md` and `README.zh-CN.md` share the same source records and section order. Add or update Chinese section text and paper summaries in `data/readme.zh-CN.json`; the builder checks that every source has a translation. Preserve the original English paper titles and method names in both languages.

Survey publication links live in `data/survey-links.json`. Leave unavailable URLs as `null`: the arXiv and Semantic Scholar citation badges then display a neutral dash without a link or invented citation count. After publication, verified paper URLs and a live citation-badge URL can be supplied through this file.

## Record fields

| Field | Convention |
|---|---|
| `id` | Versionless arXiv identifier, or a stable descriptive ID. Preserve an existing project ID when it later acquires an arXiv paper (e.g. `mundo`). |
| `citation_key` | Stable BibTeX key; preserve it when the record is updated |
| `title`, `authors` | Exact primary-source title; complete author list in source order |
| `alias` | Optional method or benchmark name, separate from the title |
| `year`, `first_public_date` | Source-publication year/date; precision may be year, month, or day. Use `null` for a project whose first release cannot be verified. |
| `available_by`, `date_basis`, `evidence_urls` | For undated project resources, record a documented availability bound and its primary evidence; never present it as the first release. |
| `source_type` | Optional `project` or `preprint`; projects receive a Project badge and an explanatory BibTeX note. |
| `source_url`, `arxiv_id`, `doi` | HTTPS primary link and identifiers where available |
| `section` | One reading section from the collection's `sections` list |
| `scope` | `core`, `historical`, `enabling`, `benchmark`, `resource`, `comparator`, `adjacent`, or `survey` |
| `code_roles` | Array containing `transition`, `observation`, both, or neither |
| `tags` | Nonempty list of lowercase lifecycle or use descriptors with hyphens |
| `summary` | A supported mechanism or bibliographic relevance statement |
| `review_depth`, `reviewed_on` | `targeted_fulltext`, `abstract`, or `metadata`; citation-review date |
| `metadata_checked_on` | Optional date of a separate bibliographic metadata refresh |
| `reviewed_version` | Optional arXiv version used for the mechanism review, such as `v1` |
| `evidence_notes` | Optional conditions affecting the interpretation of reported capabilities |
| `related_ids` | Optional links to related catalogue records, mirrored in both records |

## Citation discipline

Use primary sources. Separate first-public dates from conference years and workshop status. Put an exact venue assignment into manuscript citations only after checking its official source. Keep the summary within the checked source's scope: structured-state dynamics, oracle-state conditions, static reconstruction, rendered observations, and real-environment interaction have distinct evidence requirements.

Use `FT`, `A`, and `M` review depth honestly. Preserve method-level counter-evidence relevant to the survey question and compare like-for-like experimental conditions. Counts in this repository describe source records; linked preprints and benchmark components require additional reconciliation before counting independent methods.
