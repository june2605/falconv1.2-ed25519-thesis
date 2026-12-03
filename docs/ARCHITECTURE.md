# HybridSign architecture

## Sequential hybrid signature

For a source PDF byte string P, the completed first state E is P plus its Ed25519 container. The final state F is E plus its Falcon container. Each ByteRange has two byte segments, omitting its own signature storage interval. If a and b delimit the omitted interval:

- Ed25519 receives E[0:a_E] || E[b_E:len(E)] directly (SHA-512 is internal to Ed25519).
- Falcon-512 receives SHAKE256(F[0:a_F] || F[b_F:len(F)], 64 bytes).
- Acceptance = StructureOK AND Ed25519OK AND Falcon512OK.

The outer layer covers the entire completed Ed25519 container. It does not cover its own signature slot; that slot is structurally validated and decoded for native verification. The app rejects missing/duplicate/misordered containers, invalid range metadata and unexpected trailing data. This is a custom format, not a claim of standardized PDF signatures.

[Byte coverage and component control](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/testing/component-verification.md) · [Integrity audit](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/phase5-1a-signature-integrity-audit.md) · [Falcon implementation provenance](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/falcon-implementation-provenance.md)

## Windows desktop

React/TypeScript runs in WebView2 through pywebview. A narrow native bridge exposes opaque document/vault/session/operation identifiers. Windows dialogs handle file and password selection; Python owns the local cryptographic worker and signing state. A signing candidate is written, synchronized, verified before atomic publication and independently checked after saving. Locking revokes the managed session, not all memory copies.

The vault v1 stores a 1,069-byte authenticated public header and encrypts the secret data with AES-256-GCM (12-byte nonce, 16-byte tag). Argon2id derives the 32-byte key from the password and a random 16-byte salt using 65,536 KiB, three iterations and four lanes. The current vault format is 2,416 bytes. The hybrid key identifier is not a certificate or proof of identity.

[Vault format](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/phase3-2-vault-format.md) · [Desktop design](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/thesis-integration/chapter-3-signature-model-vi.md) · [Editable diagrams](thesis-validation/diagrams/editable/)

## Boundaries

The model retains the original nested design and two algorithms. This thesis adds stricter structure validation, key lifecycle handling, transactional output, desktop integration and comparative evaluation. Formal security of the specific composition, unique encoding of all accepted Falcon signatures, identity and trusted timestamps, cross-reader signature recognition, and resistance to a compromised signing process are not established. The original and new contributions are distinguished in the [evidence comparison](https://github.com/june2605/falconv1.2-ed25519-thesis/blob/6d781ffe154cec2b0352c16a07eede6752686843/docs/thesis-validation/research/inherited-vs-new-contributions.md).
