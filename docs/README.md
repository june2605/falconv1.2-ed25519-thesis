# Thesis documentation

The submission branch keeps a short, navigable documentation set. Full phase records and generated evidence remain available in the immutable [validation snapshot](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation), commit `6d781ffe154cec2b0352c16a07eede6752686843`.

| Document | Scope |
| --- | --- |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Design, byte coverage, trust boundaries |
| [RESEARCH.md](RESEARCH.md) | Experimental protocol, results and reproducibility |
| [VALIDATION.md](VALIDATION.md) | Test results, release checksums and remaining checks |
| [PROJECT_PROVENANCE.md](PROJECT_PROVENANCE.md) | Inherited work and project origin |

Editable diagrams: [SVG source](thesis-validation/diagrams/editable/). The detailed benchmark table is retained at [tables/phase5-5d-pdf-vi.md](tables/phase5-5d-pdf-vi.md). Machine-readable RC1 results and reproduction probes remain in [thesis-validation/testing](thesis-validation/testing/).

## Archived evidence

- [All historical phase reports](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/docs)
- [Historical frontend QA captures](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/frontend/qa)
- [RC1 screenshots](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/testing/screenshots)
- [Rendered benchmark figures](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/docs/figures)
- [Thesis integration drafts](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/thesis-integration)

Historical paths inside pinned reports refer to the original snapshot. Hashes in results.json identify original evidence files, which are read from that snapshot when absent from this lean checkout. Generated screenshots, local logs, binaries, personal vaults and local experimental output are not tracked on this branch. The legacy packaging approval manifest is intentionally retained at its original path because build-installer.py reads it.

The raw benchmark archives and approved RC1 distributions were maintained separately from Git; this branch does not assert that they have been uploaded to GitHub Releases. Preserve those artifacts and their manifests outside the repository. No history rewrite is required to retrieve archived material.
