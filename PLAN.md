# DocMind implementation plan

## What is being built
DocMind is a workspace-scoped document knowledge base: users upload text documents, see ingestion readiness, ask grounded questions in a streaming chat, inspect cited source excerpts, and manage workspace members and usage. The browser communicates only with Next.js BFF route handlers, which proxy FastAPI endpoints.

## Upstream and scope
Read: `/hld_architect/hld.md` and `/lld_architect/DocMind_LLD.md` (source of truth). No existing app, acceptance artefacts, or credentials were provided.

**Inferred local runtime:** because MongoDB/Redis/S3/LLM credentials were not supplied, the application will use an in-memory repository and deterministic embedding/LLM implementations for runnable development and tests. The FastAPI contracts, provider interfaces, environment settings, SSE protocol, BFF structure, tenant checks, and production-facing environment variables follow the HLD/LLD. Conventional Pydantic schemas for the LLD-described workspace and conversation list/detail endpoints are inferred from the stated collections.

## UI design decision
- Mode: `new`
- Product shape: focused knowledge-work dashboard
- Inherited system: none
- House style: `design-minimalist`
- Rationale: DocMind is a content-first, data-bearing internal knowledge workflow. The interface will use a warm neutral canvas, compact navigation, readable document/chat surfaces, clear semantic status colors, and responsive panels rather than a marketing hero.

## Ordered feature slices
1. **Workspace foundation** — workspace creation/listing, member role management, auth-compatible request identity, BFF workspace route, and dashboard workspace selector.
2. **Document ingestion** — file upload, deterministic extraction/chunk/index pipeline, status list/delete/reindex, BFF document routes, upload and status UI.
3. **Grounded chat** — workspace-isolated retrieval, prompt containment, token/citation/done SSE stream, persisted conversations and feedback, BFF streaming proxy, conversation/chat/source viewer UI.
4. **Workspace insights** — aggregated usage endpoint and dashboard usage panel, then cross-feature integration and browser E2E journeys.

## File inventory

### Shared platform and workspace foundation
- `.gitignore` — excludes secrets, dependencies, caches, and build output.
- `README.md` — local run and architecture documentation.
- `docker-compose.yml` — frontend and backend services connected by service hostname.
- `backend/requirements.txt` — pinned Python runtime and test dependencies.
- `backend/.env.example` — documented backend environment variables.
- `backend/app/__init__.py` — backend package.
- `backend/app/main.py` — FastAPI factory, route registration, CORS, error envelope.
- `backend/app/core/config.py` — Pydantic environment settings.
- `backend/app/core/security.py` — bearer identity resolution for local/JWT-compatible requests.
- `backend/app/core/deps.py` — workspace membership and role dependencies.
- `backend/app/core/repository.py` — async in-memory persistence, tenant-scoped records.
- `backend/app/modules/workspace/models.py` — workspace/member models and DTOs.
- `backend/app/modules/workspace/service.py` — workspace and membership policy.
- `backend/app/modules/workspace/router.py` — workspace HTTP routes.
- `backend/tests/test_workspace.py` — workspace unit and HTTP API tests.
- `frontend/package.json` — pinned Next.js, test, and Playwright dependencies.
- `frontend/tsconfig.json` — TypeScript configuration.
- `frontend/next.config.mjs` — Next.js configuration.
- `frontend/.env.example` — BFF FastAPI URL configuration.
- `frontend/app/globals.css` — design tokens and responsive application styling.
- `frontend/app/layout.tsx` — global metadata and typeface shell.
- `frontend/app/page.tsx` — entry redirect to workspaces.
- `frontend/app/workspaces/page.tsx` — workspace list/create screen.
- `frontend/app/api/workspaces/route.ts` — BFF workspace proxy.
- `frontend/lib/apiClient.ts` — server-side BFF proxy helper.
- `frontend/lib/clientApi.ts` — browser calls to Next.js BFF.
- `frontend/components/common/Button.tsx` — reusable accessible button.
- `frontend/components/common/AppShell.tsx` — dashboard shell/navigation.
- `frontend/components/workspaces/WorkspaceManager.tsx` — create/select workspace client workflow.
- `frontend/types/workspace.ts` — workspace TypeScript contracts.
- `frontend/tests/workspace-manager.test.tsx` — workspace component test.
- `e2e/workspace.spec.ts` — browser workspace workflow (written after slices).

### Document ingestion
- `backend/app/modules/document/models.py` — document API models and statuses.
- `backend/app/modules/document/storage.py` — raw-file storage abstraction/local implementation.
- `backend/app/modules/document/service.py` — upload/list/delete/reindex orchestration.
- `backend/app/modules/document/router.py` — document HTTP routes.
- `backend/app/modules/ingestion/extractors.py` — supported text extraction.
- `backend/app/modules/ingestion/chunker.py` — overlap chunking implementation.
- `backend/app/modules/ingestion/embedder.py` — embedding batch service.
- `backend/app/modules/ingestion/tasks.py` — ingestion processing entrypoint.
- `backend/app/providers/embedding_provider.py` — embedding provider interface and deterministic provider.
- `backend/tests/test_document.py` — document unit and HTTP API tests.
- `frontend/app/workspaces/[workspaceId]/documents/page.tsx` — document workspace page.
- `frontend/app/api/documents/route.ts` — BFF upload/list proxy.
- `frontend/app/api/documents/[id]/route.ts` — BFF deletion/reindex proxy.
- `frontend/components/documents/UploadDropzone.tsx` — accessible document upload control.
- `frontend/components/documents/DocumentStatusRow.tsx` — document status/list control.
- `frontend/types/document.ts` — document contracts.
- `frontend/tests/document-status-row.test.tsx` — document UI test.
- `e2e/documents.spec.ts` — upload and ready-state browser workflow (written after slices).

### Grounded chat and feedback
- `backend/app/modules/conversation/models.py` — conversation, message, citation and feedback models.
- `backend/app/modules/conversation/service.py` — conversation persistence/list/detail/delete.
- `backend/app/modules/conversation/router.py` — conversation routes.
- `backend/app/modules/query/retriever.py` — tenant-filtered similarity retrieval.
- `backend/app/modules/query/prompt_builder.py` — delimited untrusted-context prompt builder.
- `backend/app/modules/query/citation_mapper.py` — retrieved-chunk citation mapping.
- `backend/app/modules/query/orchestrator.py` — streaming answer orchestration.
- `backend/app/modules/query/router.py` — query SSE route.
- `backend/app/modules/feedback/service.py` — message feedback persistence.
- `backend/app/modules/feedback/router.py` — feedback route.
- `backend/app/providers/llm_provider.py` — streaming LLM interface and deterministic provider.
- `backend/tests/test_query.py` — prompt/retrieval unit and SSE API/tenant isolation tests.
- `frontend/app/workspaces/[workspaceId]/chat/page.tsx` — conversation list/chat page.
- `frontend/app/api/query/route.ts` — streaming BFF proxy.
- `frontend/app/api/conversations/[id]/route.ts` — conversation BFF proxy.
- `frontend/app/api/messages/[id]/feedback/route.ts` — feedback BFF proxy.
- `frontend/components/chat/ChatWorkspace.tsx` — client chat state and submit workflow.
- `frontend/components/chat/MessageBubble.tsx` — semantic message rendering.
- `frontend/components/chat/CitationChip.tsx` — citation action.
- `frontend/components/chat/StreamingIndicator.tsx` — accessible streaming status.
- `frontend/components/source-viewer/SourceViewerPanel.tsx` — cited excerpt viewer.
- `frontend/lib/sse.ts` — POST SSE frame parser.
- `frontend/types/conversation.ts` — conversation/citation contracts.
- `frontend/tests/sse.test.ts` — SSE parser test.
- `e2e/chat.spec.ts` — upload, query, citation, and feedback browser journey (written after slices).

### Usage, integration, and delivery
- `backend/app/modules/usage/service.py` — workspace usage aggregation.
- `backend/app/modules/usage/router.py` — usage HTTP route.
- `backend/tests/test_usage_integration.py` — cross-feature usage/conversation integration test.
- `frontend/app/workspaces/[workspaceId]/usage/page.tsx` — usage dashboard page.
- `frontend/components/usage/UsageSummary.tsx` — usage metrics UI.
- `e2e/usage.spec.ts` — usage browser journey (written after slices).
- `frontend/playwright.config.ts` — Playwright server configuration.
- `test_report.yaml` — results for unit, API, integration, build, visual, and E2E checks.
- `publish_manifest.yaml` — publication status manifest.
- `developer_metadata.json` — downstream delivery metadata.

## Verification
- Backend unit/API per slice: `PYTHONPATH=. "$HOME/venvs/docmind/bin/python" -m pytest tests/test_<slice>.py -q` → all selected tests pass.
- Frontend unit: `node node_modules/vitest/vitest.mjs run` from `frontend/` → all tests discovered and pass.
- Backend full suite/integration: `PYTHONPATH=. "$HOME/venvs/docmind/bin/python" -m pytest -q` from `backend/` → all tests pass.
- Frontend build: `NODE_ENV=production node node_modules/next/dist/bin/next build` from `frontend/` → exits zero without type errors.
- E2E: `node node_modules/@playwright/test/cli.js test` from `frontend/` with real backend and frontend servers → all user journeys pass without console errors.
- Visual preflight: Playwright desktop/mobile screenshots of workspace, documents, and chat states reviewed against the minimalist system before final E2E.

## Deployment
Docker Compose runs `backend` and `frontend`; the frontend BFF accesses `http://backend:8000` by service name. Local host test settings use environment variables only.
