# Experimental evaluation

The comparison distinguishes primitive library calls from full PDF signing/export and independent verification. The PDF baselines use the same inputs and verify candidate files before publication. Results are scoped to the tested hardware, runtime, versions and inputs, not attributed solely to the OS.

## Main campaign

- Nine measured sessions, three per environment (Windows Server 2022, Ubuntu 24.04, macOS Intel); 30 measured blocks per session.
- 4,050 measured trials, 7,560 timing records and 2,430 output PDFs.
- Input PDFs: 742 bytes, 1 MiB and 10 MiB; primitive messages: 64 and 1,024 bytes.
- Cross-environment verification: 9/9 accepted in the pilot compatibility matrix.
- The supplemental local Windows experiment includes the 40 MiB input and stage-level analysis.

Median signing and export for 10 MiB PDF (ms; n=90 per cell):

| Environment | Ed25519 | Falcon-512 | Hybrid |
| --- | ---: | ---: | ---: |
| Windows Server 2022 | 161.742 | 123.137 | 253.525 |
| Ubuntu | 177.479 | 139.317 | 253.174 |
| macOS Intel | 616.014 | 122.419 | 727.286 |

Median paired ratios on Windows: hybrid / Ed25519 1.559, hybrid / Falcon 2.049. These are medians of paired ratios, not ratios of pooled medians. PDF overhead: 394 B (Ed25519), 4,232 B (Falcon), 4,626 B (hybrid).

## Trade-offs and scope

On the tested Windows Server 2022 configuration, the hybrid median signing/export and independent verification times for a 10 MiB PDF were 253.525 ms and 80.014 ms. Relative to Falcon-512 alone, the hybrid container adds 394 bytes. Keeping the classical Ed25519 component alongside Falcon-512 is motivated by diversification during the post-quantum transition, not by speed or a claim that security levels add. The potential benefit depends on the security of the actual composition, its encoding and key binding. Both checks must pass, two key pairs must be protected, and failure of either component prevents acceptance. The prototype demonstrates feasibility for local PDF signing under the tested conditions; throughput under concurrent or bulk workloads, formal hybrid security, and CMS/PAdES interoperability are not established.

## Reproduction and evidence

- [Detailed numerical tables](tables/phase5-5d-pdf-vi.md)
- [Protocol](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/phase5-5a-research-protocol.md)
- [Main campaign report and data locations](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/phase5-5c-cross-platform-main.md)
- [Pilot and compatibility evidence](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/phase5-5b-cloud-pilot.md)
- [Local Windows measurements](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-chapter-experiments-vi.md)
- [Algorithm comparison](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/research/algorithm-comparison-vi.md)
- [GitHub Actions main run](https://github.com/june2605/falconv1.2-ed25519-thesis/actions/runs/44705704103)

Measurement source: `613a46d06930ffd9224afa557fa90992e3a56a2a`. Benchmark code is under `research/benchmarks/`, with orchestration in `research/orchestration/` and workflows under `.github/workflows/`. The pinned original reports record hashes, dependencies, seeds, artifact IDs and the pre-measurement HTTP 503 retry. The complete data was maintained outside Git; Actions artifacts may expire, so retain the verified local archives. Historical and supplemental measurements are not pooled with the main campaign.
