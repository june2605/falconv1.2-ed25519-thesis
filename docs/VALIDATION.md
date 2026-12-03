# Validation and release candidate

The following records describe testing performed on the original RC1 source and portable package on 3 December 2026, not a new test run of the cleaned submission tree.

| Suite | Result |
| --- | --- |
| Full pytest confirmation | 1,759 passed, 0 failed, 8 skipped; 246.24 s |
| Playwright | 266 passed, 0 failed, 0 skipped; 313.25 s |
| TypeScript | passed; 7.109 s |
| Vite production build | passed; 11.203 s |
| Functional KT01–KT12 | 12/12 passed (10 on RC1 EXE, 2 at cryptographic layer) |
| PDF readability | 3/3 signed and verified, 5/5 rendered page pairs identical in Windows reader |

Initial pytest collection failed because PyYAML was absent. One later full run hit a Windows file-dialog focus timeout. The subsequent full run passed; the focus cause remains undetermined. The eight skips concern symlink privileges.

The tests cover vault creation/unlock/reopen, wrong passwords, signing without overwriting the source, verification, wrong keys, tampering, unsigned inputs and three PDF structures. KT10 and KT11 establish rejection when only one algorithm verifies; malformed pair structure stops before cryptographic calls.

## Windows RC1 distribution

| File | SHA-256 |
| --- | --- |
| HybridSign-0.1.0-rc1-win-x64-portable.zip | `313a7ad56fbb1ef61ce43631df1becad7abf32c764b2191e367f889e36d0cdfb` |
| HybridSign-Setup-0.1.0-rc1-win-x64.exe | `6c7094d2ef9432674368df5f13552d96e4099e9f97343ee0a25f2fd46d888090` |
| HybridSign.exe | `3df62547f4645283038ea49763a9324674bcbbba77a4f5594a5da11b1d8cce0a` |

Both executable and Setup are Authenticode **NotSigned**. Checksums identify bytes against the trusted record; they do not authenticate the publisher. Portable and installer checks were performed on the development Windows machine. Clean-machine acceptance and manual rehearsal on the defense machine remain **NOT RUN**. Use a trusted copy of the original candidate, not a historical Phase 4 installer.

## Source evidence and reproducibility

- [Full original validation index](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/README.md)
- [Automated runs](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/testing/automated-results.md)
- [Functional test matrix](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/testing/test-cases.md)
- [Native test procedure](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/testing/desktop-results.md)
- [Component verification](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/testing/component-verification.md)
- [PDF compatibility](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/testing/pdf-compatibility.md)
- [All 11 RC1 screenshots](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/testing/screenshots)
- [Machine-readable results](thesis-validation/testing/results.json)
- [Release acceptance](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/phase5-6b-release-acceptance.md)

The RC1 payload and inherited benchmark data were verified against their original records. The raw local logs, full payloads and benchmark archives are not newly uploaded here; preserve them with the checksums. The cleanup does not alter those artifacts or claim additional acceptance.
