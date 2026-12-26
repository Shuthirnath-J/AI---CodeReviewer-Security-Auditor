# CodeSentinel - AI Code Reviewer & Security Auditor

Runnable MVP for freelancers, developers, and small software teams. It reviews pasted source code or a ZIP project with Gemini and returns prioritized findings across security, bugs, performance, dependency versions, and maintainability. Reports can be downloaded as PDF.

## Project structure

```text
codesentinel/
├── backend/
│   ├── server.js
│   ├── package.json
│   └── .env.example
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── main.jsx
│       └── styles.css
├── package.json
└── README.md
```

## Run locally

1. Install Node.js 20+.
2. Run `npm install` from the project root.
3. Copy `backend/.env.example` to `backend/.env` and add your Gemini API key.
4. Run `npm run dev` from the project root.
5. Open `http://localhost:5173`.

The React frontend runs on port 5173. Vite proxies `/api` requests to the backend on port 3000. For the backend only, use `npm run backend`.

ZIP reviews are limited by `MAX_ZIP_BYTES` (50 MB by default) and ignore dependency/build folders and binary/compiled files. Included source/config files are placed into a file tree plus per-file content context before being sent to Gemini. `MAX_PROJECT_CHARS` limits the total context sent to the model.

Each PDF groups findings in this order: Critical, High, Medium, Low, and Informational. Version/dependency findings are labeled separately in the category field. Every report includes an AI-review disclaimer.

The API key stays on the server and is never sent to the browser. The browser/server also performs a small local scan for obvious credential patterns. This is an AI-assisted review, not a replacement for SAST, dependency scanners, penetration testing, or human security review.

## Product roadmap

- MVP: pasted-file review, JSON findings, risk score, report UI.
- V1: ZIP/GitHub upload, multi-file context, dependency manifests, PDF/Markdown export, saved projects, auth, billing, rate limits, and audit history.
- V2: deterministic SAST rules, Semgrep/OSV integration, pull-request comments, team workspaces, baseline/diff reviews, and policy packs (OWASP ASVS, SOC 2, PCI DSS).

## Production safeguards

Add authentication, tenant isolation, encrypted storage, request quotas, abuse protection, secret redaction, malware-safe archive extraction, structured logging without source-code leakage, retention controls, and human verification for critical findings before making compliance claims.
