# HybridSign frontend

React and TypeScript UI, built by Vite and loaded in the Windows desktop app through pywebview/WebView2. A regular browser uses simulated preview results; real cryptography runs in Python on Windows.

## Development

Use Node.js 22.12+ (22 series) or 24+.

```powershell
npm ci
npm run dev
```

Open http://127.0.0.1:5173 for the browser preview. Build with `npm run build`; see the [desktop source setup](../README.md#run-from-source) to launch the real application.

## Validation

```powershell
npm run typecheck
npm run build
npm run test:e2e
```

Playwright uses Microsoft Edge; native Windows dialog tests run through pytest at the repository root. Some tests generate captures under `qa/`. Generated captures are ignored in the submission branch. The legacy packaging manifest is retained at its existing path because the installer build needs it.

See [architecture](../docs/ARCHITECTURE.md), [validation](../docs/VALIDATION.md) and [historical QA evidence](https://github.com/june2605/falconv1.2-ed25519-thesis/tree/6d781ffe154cec2b0352c16a07eede6752686843/frontend/qa).
