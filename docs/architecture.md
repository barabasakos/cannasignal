# Initial architecture decisions
- NC only; medical cannabis, adult-use, hemp and related regulatory bills. Scope expansion is a later decision.
- Source authority: official NCGA text/actions/session laws; LegiScan is discovery and structured indexing. Do not infer law from news or proposed bill text.
- Planned pipeline: LegiScan/NCGA → normalize/version → PostgreSQL + Qdrant → read-only MCP → Hermes → FastAPI → Next.js. Langfuse traces across the AI path.
- Start with deterministic offline fixture and Python standard library. Add PostgreSQL/Qdrant only when needed. Local embeddings; paid inference off by default. Use a separate local Hermes profile.
- Prefer single-agent retrieval; delegate for version analysis/verification only. A deterministic citation check and status check precede publication.
- Public first release is a dated static demo or recording. No public Hermes gateway; no public app using personal subscription credentials.
