# HybridSign contributor notes

## Scope

This undergraduate thesis extends the inherited FALCON/eSign prototype. The current application is a local Windows desktop research prototype: Python 3.11, React/TypeScript, Vite, pywebview and WebView2. No server, database, account registry or remote signing service is implemented.

## Development rules

- Preserve the two-layer signature model: Ed25519 signs the first PDF state directly; Falcon-512 signs the 64-byte SHAKE256 prehash of the second state.
- Verification requires a valid pair structure and both cryptographic checks. Do not imply signer identity, trusted time, formal hybrid security or standards compliance from this result.
- Keep private keys and passwords local; never commit them, real vaults or personal documents.
- Do not change the cryptographic implementation, signature format, measurement protocol or validated dependencies without a specific justification and regression evidence.
- Keep source, test fixtures and packaging inputs at their existing paths. Generated QA captures, logs, build outputs and release binaries belong outside the source tree.
- The original evidence snapshot is commit 6d781ffe154cec2b0352c16a07eede6752686843. Preserve its provenance, hashes and reported results.
- Use a separate branch and a pull request for changes to the default branch. Do not rewrite history. Run the appropriate tests and report any skips, failures and unrun acceptance checks.

See README.md and docs/README.md for setup, architecture and validation.
