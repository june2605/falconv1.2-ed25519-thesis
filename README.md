# HybridSign

**Undergraduate thesis — hybrid Falcon-512 / Ed25519 digital signatures for PDF documents**

HybridSign is a Windows research prototype developed from the [FALCON/eSign research project](https://github.com/luluon-cyper/FALCON). It implements sequential hybrid signing, encrypted local key management, and verification of PDF documents. The two algorithms, original nesting model and custom signature format are inherited; this thesis develops structural validation, transactional PDF output, key vault management, a desktop interface, and comparative experimental evaluation.

## Signing model

1. Ed25519 signs the concatenated byte ranges of the first PDF state.
2. Falcon-512 signs a 64-byte SHAKE256 prehash of the second state, including the completed Ed25519 container.
3. Verification accepts only if the signature-pair structure and **both** cryptographic verifications pass.

See [architecture and security boundaries](docs/ARCHITECTURE.md).

## Run on Windows

The validated release candidate is **0.1.0-rc1** (the window displays 0.1.0). Obtain the portable ZIP or Setup from the author through a trusted channel; these binaries are distributed separately. See [release and test evidence](docs/VALIDATION.md) for checksums and limitations.

Requirements: Windows x64, Microsoft Edge WebView2 Evergreen Runtime 111+, .NET Framework 4.6.2+. Install missing runtimes from [Microsoft WebView2](https://developer.microsoft.com/en-us/microsoft-edge/webview2/) or [.NET Framework](https://dotnet.microsoft.com/en-us/download/dotnet-framework). The portable package includes Python; extract the entire ZIP before launching HybridSign.exe.

### Run from source

Use Python 3.11 x64 on Windows and Node.js 22.12+ in the 22 series or 24+.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-portable.txt
Push-Location frontend
npm ci
npm run build
Pop-Location
.\.venv\Scripts\python.exe -m desktop.launcher
```

The browser preview is simulated; it does not perform real signatures. See [frontend development](frontend/README.md).

### Basic usage

- Create a new encrypted vault (password of at least 15 characters); unlock it to sign.
- Select an unsigned PDF up to 50 MiB, review the unlocked vault, and save to a different output file.
- Verify the signed PDF using the matching public keys. **HYBRID VALID** is not proof of signer identity or trusted signing time.
- Lock the vault when finished. Keep the vault and password safely; in-app password reset and backup/restore are not available.

Use the [public sample PDF](demo_assets/sample-unsigned.pdf). Store vaults, personal documents and outputs outside the repository.

## Repository layout

| Path | Purpose |
| --- | --- |
| `sign.py`, `verify.py`, `utils.py`, `keygen.py` | Signature operations and container parsing |
| `hybrid_keys.py`, `vault*.py`, `signing_io.py` | Key management, vault and transactional output |
| `desktop/`, `frontend/` | Windows application and React interface |
| `packaging/` | Portable and installer build tooling |
| `tests/`, `frontend/tests/` | Automated regression tests |
| `research/` | Benchmark and analysis code |
| `docs/` | Architecture, research, validation and selected evidence |
| `demo_assets/` | Non-sensitive demonstration fixture |

The inherited Streamlit implementation (`app.py`, `run_esign.py`) remains for compatibility and provenance, not the RC1 desktop workflow.

## Test and reproduce

Install the development test dependencies in the source environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider
Push-Location frontend
npm run typecheck
npm run build
npm run test:e2e
Pop-Location
```

Windows native tests require an interactive desktop, Edge and WebView2; some tests require additional OS privileges for symlinks. These commands describe the test workflow, not a claim that this submission checkout has been rerun.

## Research results

The main campaign used nine sessions across Windows Server 2022, Ubuntu 24.04 and macOS Intel (4,050 measured trials, 2,430 PDF outputs). On the 10 MiB input, the Windows median paired signing-and-save ratios were 1.559× Ed25519 and 2.049× Falcon-512. The custom hybrid format adds 4,626 bytes in the measured profile.

- [Experimental methods, datasets and results](docs/RESEARCH.md)
- [Functional validation, checksums and scope](docs/VALIDATION.md)
- [Original research and provenance](docs/PROJECT_PROVENANCE.md)

## Limitations and provenance

This is a research prototype, not a production signing or certification service. The format is project-specific; CMS/PAdES, FIPS 206 conformance, signer identity, trusted timestamping and a formal hybrid-security proof are not established. RC1 binaries are Authenticode unsigned. Clean-machine acceptance and a manual defense rehearsal have not been run.

The complete original validation record, phase reports, screenshots and historical QA evidence are preserved in the [immutable evidence snapshot](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/docs) at commit `6d781ffe154cec2b0352c16a07eede6752686843` (branch `thesis/ui-demo` at cleanup time). Source paths, test fixtures and historical measurement inputs remain unchanged. See [documentation index](docs/README.md).

The existing `CITATION.cff` preserves attribution to the inherited research; see the provenance record for its relationship to this thesis.
