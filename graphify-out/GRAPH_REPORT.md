# Codebase Architectural Report

> **Auto-generated** by graphify knowledge graph analysis  
> **Purpose**: Dependency map, connection analysis, subsystem breakdown, and quality hotspots.

---

## 1. Executive Summary

- **Total Components**: `173`
- **Total Connections**: `334`
- **Subsystem Modules**: `17`
- **Dependency Types**: `10`

**Key Architectural Hubs:**

| # | Component | File | Type | Connections |
|---|-----------|------|------|-------------|
| 1 | `InMemoryRepository` | `backend/app/core/repository.py` | class | 22 |
| 2 | `WorkspaceService` | `backend/app/modules/workspace/service.py` | class | 21 |
| 3 | `router.py` | `backend/app/modules/workspace/router.py` | file | 20 |
| 4 | `compilerOptions` | `frontend/tsconfig.json` | function | 17 |
| 5 | `require_workspace_owner()` | `backend/app/core/deps.py` | method | 12 |
| 6 | `get_workspace_service()` | `backend/app/modules/workspace/router.py` | method | 12 |
| 7 | `require_workspace_member()` | `backend/app/core/deps.py` | method | 11 |
| 8 | `update_member()` | `backend/app/modules/workspace/router.py` | method | 11 |

---

## 2. Dependency & Connection Analysis

### Relationship Types

| Relationship | Count | Share |
|-------------|-------|-------|
| `contains` | 86 | 26% |
| `references` | 83 | 25% |
| `rationale_for` | 52 | 16% |
| `imports` | 48 | 14% |
| `imports_from` | 15 | 4% |
| `method` | 15 | 4% |
| `calls` | 11 | 3% |
| `inherits` | 8 | 2% |
| `uses` | 8 | 2% |
| `extends` | 8 | 2% |

### Hub Dependency Diagram

```mermaid
flowchart TD
    backend_app_core_repository_inmemoryrepository["InMemoryRepository"]
    backend_app_modules_workspace_service_workspaceservice["WorkspaceService"]
    backend_app_modules_workspace_router["router.py"]
    frontend_tsconfig_compileroptions["compilerOptions"]
    backend_app_core_deps_require_workspace_owner["require_workspace_owner()"]
    backend_app_modules_workspace_router_get_workspace_service["get_workspace_service()"]
    backend_app_core_deps_require_workspace_member["require_workspace_member()"]
    backend_app_modules_workspace_router_update_member["update_member()"]
    backend_app_core_deps_require_workspace_member <--> backend_app_core_repository_inmemoryrepository
    backend_app_core_deps_require_workspace_member <--> backend_app_core_deps_require_workspace_owner
    backend_app_core_deps_require_workspace_member <--> backend_app_modules_workspace_router
    backend_app_core_deps_require_workspace_owner <--> backend_app_core_repository_inmemoryrepository
    backend_app_core_deps_require_workspace_owner <--> backend_app_modules_workspace_router
    backend_app_core_deps_require_workspace_owner <--> backend_app_modules_workspace_router_update_member
    backend_app_core_repository_inmemoryrepository <--> backend_app_modules_workspace_router
    backend_app_core_repository_inmemoryrepository <--> backend_app_modules_workspace_router_get_workspace_service
    backend_app_core_repository_inmemoryrepository <--> backend_app_modules_workspace_service_workspaceservice
    backend_app_modules_workspace_router <--> backend_app_modules_workspace_router_get_workspace_service
    backend_app_modules_workspace_router <--> backend_app_modules_workspace_router_update_member
    backend_app_modules_workspace_router <--> backend_app_modules_workspace_service_workspaceservice
    backend_app_modules_workspace_router_get_workspace_service <--> backend_app_modules_workspace_service_workspaceservice
    backend_app_modules_workspace_router_get_workspace_service <--> backend_app_modules_workspace_router_update_member
    backend_app_modules_workspace_router_update_member <--> backend_app_modules_workspace_service_workspaceservice
```

### Most Connected Pairs

| Component A | Component B | Shared Connections |
|-------------|-------------|-------------------|
| `.__init__()` | `InMemoryRepository` | 2 |
| `.list_members()` | `WorkspaceMember` | 2 |
| `Provide the DocMind FastAPI application package.` | `__init__.py` | 1 |
| `config.py` | `get_settings()` | 1 |
| `Settings` | `config.py` | 1 |
| `Load runtime settings for the DocMind API.` | `config.py` | 1 |
| `Settings` | `get_settings()` | 1 |
| `Represent environment-backed API settings. Attributes: app_name: Display name…` | `Settings` | 1 |
| `BaseSettings` | `Settings` | 1 |
| `Return cached application settings. Returns: The process-wide settings instance.` | `get_settings()` | 1 |

---

## 3. Subsystem & Module Breakdown

### 3.1 backend/app
**Nodes**: `29`  
**Files**: `backend/app/core/repository.py`, `backend/app/modules/workspace/models.py`, `backend/app/modules/workspace/router.py`, `backend/app/modules/workspace/service.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `WorkspaceService` | class | `backend/app/modules/workspace/service.py` | 21 |
| `router.py` | file | `backend/app/modules/workspace/router.py` | 20 |
| `get_workspace_service()` | method | `backend/app/modules/workspace/router.py` | 12 |
| `update_member()` | method | `backend/app/modules/workspace/router.py` | 11 |
| `add_member()` | method | `backend/app/modules/workspace/router.py` | 10 |
| `WorkspaceRole` | class | `backend/app/modules/workspace/models.py` | 9 |
| `Workspace` | class | `backend/app/modules/workspace/models.py` | 9 |
| `MemberUpsert` | class | `backend/app/modules/workspace/models.py` | 9 |
| `create_workspace()` | method | `backend/app/modules/workspace/router.py` | 9 |
| `list_members()` | method | `backend/app/modules/workspace/router.py` | 9 |

**External dependencies:** `InMemoryRepository` (8), `require_workspace_owner()` (4), `get_current_user_id()` (3), `deps.py` (2), `get_repository()` (2)


### 3.2 frontend/tsconfig.json
**Nodes**: `28`  
**Files**: `frontend/tsconfig.json`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `compilerOptions` | function | `frontend/tsconfig.json` | 17 |
| `include` | function | `frontend/tsconfig.json` | 5 |
| `lib` | function | `frontend/tsconfig.json` | 4 |
| `tsconfig.json` | function | `frontend/tsconfig.json` | 3 |
| `exclude` | function | `frontend/tsconfig.json` | 2 |
| `target` | function | `frontend/tsconfig.json` | 1 |
| `dom` | function | `frontend/tsconfig.json` | 1 |
| `dom.iterable` | function | `frontend/tsconfig.json` | 1 |
| `esnext` | function | `frontend/tsconfig.json` | 1 |
| `allowJs` | function | `frontend/tsconfig.json` | 1 |


### 3.3 backend
**Nodes**: `15`  
**Files**: `backend/app/core/config.py`, `backend/app/core/security.py`, `backend/app/main.py`, `backend/tests/test_workspace.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `create_app()` | method | `backend/app/main.py` | 8 |
| `get_settings()` | method | `backend/app/core/config.py` | 7 |
| `test_workspace.py` | file | `backend/tests/test_workspace.py` | 7 |
| `FastAPI` | class | `` | 6 |
| `main.py` | file | `backend/app/main.py` | 5 |
| `Settings` | class | `backend/app/core/config.py` | 4 |
| `security.py` | file | `backend/app/core/security.py` | 4 |
| `test_health_and_workspace_creation_listing()` | method | `backend/tests/test_workspace.py` | 4 |
| `test_member_management_requires_owner()` | method | `backend/tests/test_workspace.py` | 4 |
| `test_owner_and_invalid_requests_are_protected()` | method | `backend/tests/test_workspace.py` | 4 |

**External dependencies:** `get_current_user_id()` (2), `Load runtime settings for the DocMind API.` (1), `Represent environment-backed API settings. Attributes: app_name: Display name…` (1), `Return cached application settings. Returns: The process-wide settings instance.` (1), `deps.py` (1)


### 3.4 backend/app
**Nodes**: `13`  
**Files**: `backend/app/core/repository.py`, `backend/app/modules/workspace/service.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `InMemoryRepository` | class | `backend/app/core/repository.py` | 22 |
| `.set_member()` | method | `backend/app/core/repository.py` | 4 |
| `.create_workspace()` | method | `backend/app/core/repository.py` | 3 |
| `Workspace` | class | `` | 3 |
| `.list_workspaces()` | method | `backend/app/core/repository.py` | 3 |
| `.get_workspace()` | method | `backend/app/core/repository.py` | 3 |
| `.get_role()` | method | `backend/app/core/repository.py` | 3 |
| `.list_members()` | method | `backend/app/core/repository.py` | 3 |
| `.__init__()` | method | `backend/app/modules/workspace/service.py` | 3 |
| `.__init__()` | method | `backend/app/core/repository.py` | 2 |

**External dependencies:** `WorkspaceService` (2), `deps.py` (1), `get_repository()` (1), `require_workspace_member()` (1), `require_workspace_owner()` (1)


### 3.5 frontend/package.json
**Nodes**: `21`  
**Files**: `frontend/package.json`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `devDependencies` | function | `frontend/package.json` | 11 |
| `@playwright/test` | function | `frontend/package.json` | 2 |
| `@testing-library/jest-dom` | function | `frontend/package.json` | 2 |
| `@testing-library/react` | function | `frontend/package.json` | 2 |
| `@types/node` | function | `frontend/package.json` | 2 |
| `@types/react` | function | `frontend/package.json` | 2 |
| `@types/react-dom` | function | `frontend/package.json` | 2 |
| `jsdom` | function | `frontend/package.json` | 2 |
| `typescript` | function | `frontend/package.json` | 2 |
| `vite-tsconfig-paths` | function | `frontend/package.json` | 2 |

**External dependencies:** `package.json` (1)


### 3.6 frontend
**Nodes**: `19`  
**Files**: `frontend/app/workspaces/page.tsx`, `frontend/components/common/AppShell.tsx`, `frontend/components/common/Button.tsx`, `frontend/components/workspaces/WorkspaceManager.tsx`, `frontend/lib/clientApi.ts`, `frontend/tests/workspace-manager.test.tsx` +1 more

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `WorkspaceManager.tsx` | class | `frontend/components/workspaces/WorkspaceManager.tsx` | 10 |
| `clientApi.ts` | file | `frontend/lib/clientApi.ts` | 6 |
| `workspaces/page.tsx` | function | `frontend/app/workspaces/page.tsx` | 5 |
| `workspace.ts` | file | `frontend/types/workspace.ts` | 5 |
| `Button.tsx` | class | `frontend/components/common/Button.tsx` | 4 |
| `WorkspaceManager()` | class | `frontend/components/workspaces/WorkspaceManager.tsx` | 4 |
| `listWorkspaces()` | method | `frontend/lib/clientApi.ts` | 4 |
| `request()` | method | `frontend/lib/clientApi.ts` | 3 |
| `createWorkspace()` | method | `frontend/lib/clientApi.ts` | 3 |
| `Workspace` | class | `frontend/types/workspace.ts` | 3 |


### 3.7 frontend/package.json
**Nodes**: `15`  
**Files**: `frontend/package.json`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `package.json` | function | `frontend/package.json` | 6 |
| `scripts` | function | `frontend/package.json` | 4 |
| `dependencies` | function | `frontend/package.json` | 4 |
| `next` | function | `frontend/package.json` | 2 |
| `react` | function | `frontend/package.json` | 2 |
| `react-dom` | function | `frontend/package.json` | 2 |
| `name` | function | `frontend/package.json` | 1 |
| `private` | function | `frontend/package.json` | 1 |
| `version` | function | `frontend/package.json` | 1 |
| `dev` | function | `frontend/package.json` | 1 |

**External dependencies:** `devDependencies` (1)


### 3.8 backend/app/core
**Nodes**: `9`  
**Files**: `backend/app/core/deps.py`, `backend/app/core/security.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `require_workspace_owner()` | method | `backend/app/core/deps.py` | 12 |
| `require_workspace_member()` | method | `backend/app/core/deps.py` | 11 |
| `get_current_user_id()` | method | `backend/app/core/security.py` | 10 |
| `deps.py` | file | `backend/app/core/deps.py` | 9 |
| `get_repository()` | method | `backend/app/core/deps.py` | 7 |
| `Depends` | class | `` | 2 |
| `Workspace` | class | `` | 2 |
| `Path` | class | `` | 1 |
| `Header` | class | `` | 1 |

**External dependencies:** `InMemoryRepository` (4), `router.py` (4), `get_settings()` (1), `Workspace` (1), `WorkspaceRole` (1)


### 3.9 backend/app/modules/workspace/service.py
**Nodes**: `7`  
**Files**: `backend/app/modules/workspace/service.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `.upsert_member()` | method | `backend/app/modules/workspace/service.py` | 5 |
| `Workspace` | class | `` | 4 |
| `.create()` | method | `backend/app/modules/workspace/service.py` | 3 |
| `.list_for_user()` | method | `backend/app/modules/workspace/service.py` | 3 |
| `.list_members()` | method | `backend/app/modules/workspace/service.py` | 3 |
| `.remove_member()` | method | `backend/app/modules/workspace/service.py` | 3 |
| `WorkspaceMember` | class | `` | 2 |

**External dependencies:** `WorkspaceService` (5), `MemberUpsert` (1), `Create a workspace owned by the requester. Args: name: Validated workspace…` (1), `List workspaces visible to an identity. Args: user_id: Requester identity.…` (1), `List a workspace's members. Args: workspace_id: Workspace identifier. Returns:…` (1)


### 3.10 frontend
**Nodes**: `5`  
**Files**: `frontend/app/api/workspaces/route.ts`, `frontend/lib/apiClient.ts`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `route.ts` | file | `frontend/app/api/workspaces/route.ts` | 4 |
| `proxyWorkspaces()` | method | `frontend/lib/apiClient.ts` | 4 |
| `GET()` | class | `frontend/app/api/workspaces/route.ts` | 2 |
| `POST()` | class | `frontend/app/api/workspaces/route.ts` | 2 |
| `apiClient.ts` | file | `frontend/lib/apiClient.ts` | 2 |


### 3.11 backend/app/modules/workspace/models.py
**Nodes**: `2`  
**Files**: `backend/app/modules/workspace/models.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `.normalize_name()` | method | `backend/app/modules/workspace/models.py` | 3 |
| `field_validator` | function | `` | 1 |

**External dependencies:** `WorkspaceCreate` (1), `Strip a workspace name and reject whitespace-only values. Args: value: User-…` (1)


### 3.12 frontend/app/layout.tsx
**Nodes**: `3`  
**Files**: `frontend/app/layout.tsx`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `layout.tsx` | function | `frontend/app/layout.tsx` | 2 |
| `metadata` | function | `frontend/app/layout.tsx` | 1 |
| `RootLayout()` | class | `frontend/app/layout.tsx` | 1 |


### 3.13 backend/app/__init__.py
**Nodes**: `1`  
**Files**: `backend/app/__init__.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `__init__.py` | private | `backend/app/__init__.py` | 1 |

**External dependencies:** `Provide the DocMind FastAPI application package.` (1)


### 3.14 frontend/app/page.tsx
**Nodes**: `2`  
**Files**: `frontend/app/page.tsx`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `app/page.tsx` | function | `frontend/app/page.tsx` | 1 |
| `Home()` | class | `frontend/app/page.tsx` | 1 |


### 3.15 frontend/next.config.mjs
**Nodes**: `2`  
**Files**: `frontend/next.config.mjs`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `next.config.mjs` | function | `frontend/next.config.mjs` | 1 |
| `nextConfig` | function | `frontend/next.config.mjs` | 1 |


### 3.16 frontend/next-env.d.ts
**Nodes**: `1`  
**Files**: `frontend/next-env.d.ts`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `next-env.d.ts` | file | `frontend/next-env.d.ts` | 1 |

**External dependencies:** `NOTE: This file should not be edited` (1)


### 3.17 frontend
**Nodes**: `1`  
**Files**: `frontend/vitest.config.ts`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `vitest.config.ts` | file | `frontend/vitest.config.ts` | 0 |


---

## 4. API Reference

Public classes and functions by subsystem.

### backend/app

| Name | Type | File | Connections |
|------|------|------|-------------|
| `WorkspaceService` | class | `backend/app/modules/workspace/service.py` | 21 |
| `WorkspaceRole` | class | `backend/app/modules/workspace/models.py` | 9 |
| `Workspace` | class | `backend/app/modules/workspace/models.py` | 9 |
| `MemberUpsert` | class | `backend/app/modules/workspace/models.py` | 9 |
| `WorkspaceMember` | class | `backend/app/modules/workspace/models.py` | 8 |
| `Depends` | class | `` | 7 |
| `WorkspaceCreate` | class | `backend/app/modules/workspace/models.py` | 6 |
| `Workspace` | class | `` | 6 |

### frontend/tsconfig.json

| Name | Type | File | Connections |
|------|------|------|-------------|
| `compilerOptions` | function | `frontend/tsconfig.json` | 17 |
| `include` | function | `frontend/tsconfig.json` | 5 |
| `lib` | function | `frontend/tsconfig.json` | 4 |
| `tsconfig.json` | function | `frontend/tsconfig.json` | 3 |
| `exclude` | function | `frontend/tsconfig.json` | 2 |
| `target` | function | `frontend/tsconfig.json` | 1 |
| `dom` | function | `frontend/tsconfig.json` | 1 |
| `dom.iterable` | function | `frontend/tsconfig.json` | 1 |

### backend

| Name | Type | File | Connections |
|------|------|------|-------------|
| `FastAPI` | class | `` | 6 |
| `Settings` | class | `backend/app/core/config.py` | 4 |
| `asyncio` | function | `` | 3 |
| `BaseSettings` | class | `` | 1 |
| `fixture` | function | `` | 1 |

### backend/app

| Name | Type | File | Connections |
|------|------|------|-------------|
| `InMemoryRepository` | class | `backend/app/core/repository.py` | 22 |
| `Workspace` | class | `` | 3 |
| `WorkspaceRole` | class | `` | 2 |
| `WorkspaceMember` | class | `` | 2 |

### frontend/package.json

| Name | Type | File | Connections |
|------|------|------|-------------|
| `devDependencies` | function | `frontend/package.json` | 11 |
| `@playwright/test` | function | `frontend/package.json` | 2 |
| `@testing-library/jest-dom` | function | `frontend/package.json` | 2 |
| `@testing-library/react` | function | `frontend/package.json` | 2 |
| `@types/node` | function | `frontend/package.json` | 2 |
| `@types/react` | function | `frontend/package.json` | 2 |
| `@types/react-dom` | function | `frontend/package.json` | 2 |
| `jsdom` | function | `frontend/package.json` | 2 |

### frontend

| Name | Type | File | Connections |
|------|------|------|-------------|
| `WorkspaceManager.tsx` | class | `frontend/components/workspaces/WorkspaceManager.tsx` | 10 |
| `workspaces/page.tsx` | function | `frontend/app/workspaces/page.tsx` | 5 |
| `Button.tsx` | class | `frontend/components/common/Button.tsx` | 4 |
| `WorkspaceManager()` | class | `frontend/components/workspaces/WorkspaceManager.tsx` | 4 |
| `Workspace` | class | `frontend/types/workspace.ts` | 3 |
| `AppShell.tsx` | class | `frontend/components/common/AppShell.tsx` | 2 |
| `AppShell()` | class | `frontend/components/common/AppShell.tsx` | 2 |
| `Button()` | class | `frontend/components/common/Button.tsx` | 2 |

### frontend/package.json

| Name | Type | File | Connections |
|------|------|------|-------------|
| `package.json` | function | `frontend/package.json` | 6 |
| `scripts` | function | `frontend/package.json` | 4 |
| `dependencies` | function | `frontend/package.json` | 4 |
| `next` | function | `frontend/package.json` | 2 |
| `react` | function | `frontend/package.json` | 2 |
| `react-dom` | function | `frontend/package.json` | 2 |
| `name` | function | `frontend/package.json` | 1 |
| `private` | function | `frontend/package.json` | 1 |

### backend/app/core

| Name | Type | File | Connections |
|------|------|------|-------------|
| `Depends` | class | `` | 2 |
| `Workspace` | class | `` | 2 |
| `Path` | class | `` | 1 |
| `Header` | class | `` | 1 |

### backend/app/modules/workspace/service.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `Workspace` | class | `` | 4 |
| `WorkspaceMember` | class | `` | 2 |

### frontend

| Name | Type | File | Connections |
|------|------|------|-------------|
| `GET()` | class | `frontend/app/api/workspaces/route.ts` | 2 |
| `POST()` | class | `frontend/app/api/workspaces/route.ts` | 2 |

### backend/app/modules/workspace/models.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `field_validator` | function | `` | 1 |

### frontend/app/layout.tsx

| Name | Type | File | Connections |
|------|------|------|-------------|
| `layout.tsx` | function | `frontend/app/layout.tsx` | 2 |
| `metadata` | function | `frontend/app/layout.tsx` | 1 |
| `RootLayout()` | class | `frontend/app/layout.tsx` | 1 |

### frontend/app/page.tsx

| Name | Type | File | Connections |
|------|------|------|-------------|
| `app/page.tsx` | function | `frontend/app/page.tsx` | 1 |
| `Home()` | class | `frontend/app/page.tsx` | 1 |

### frontend/next.config.mjs

| Name | Type | File | Connections |
|------|------|------|-------------|
| `next.config.mjs` | function | `frontend/next.config.mjs` | 1 |
| `nextConfig` | function | `frontend/next.config.mjs` | 1 |

---

## 5. Code Quality & Architectural Risk Hotspots

### Component Type Distribution

| Type | Count | Share |
|------|-------|-------|
| function | 77 | 45% |
| class | 41 | 24% |
| method | 37 | 21% |
| file | 17 | 10% |
| private | 1 | 1% |

### High-Connectivity Hotspots

**4** component(s) with >15 connections:

| Component | File | Connections |
|-----------|------|-------------|
| `InMemoryRepository` | `backend/app/core/repository.py` | 22 |
| `WorkspaceService` | `backend/app/modules/workspace/service.py` | 21 |
| `router.py` | `backend/app/modules/workspace/router.py` | 20 |
| `compilerOptions` | `frontend/tsconfig.json` | 17 |

### Dependency Cycles

**120** circular dependency loop(s) detected:

| # | Cycle Path |
|---|-----------|
| 1 | `frontend_components_workspaces_workspacemanager → frontend_types_workspace_workspace → frontend_types_workspace` |
| 2 | `frontend_lib_clientapi → frontend_types_workspace_workspace → frontend_types_workspace` |
| 3 | `frontend_components_workspaces_workspacemanager → frontend_lib_clientapi → frontend_types_workspace` |
| 4 | `frontend_lib_clientapi_createworkspace → frontend_lib_clientapi_request → frontend_lib_clientapi` |
| 5 | `frontend_lib_clientapi_listworkspaces → frontend_lib_clientapi_request → frontend_lib_clientapi` |
| 6 | `frontend_components_workspaces_workspacemanager → frontend_lib_clientapi_listworkspaces → frontend_lib_clientapi` |
| 7 | `frontend_components_workspaces_workspacemanager → frontend_components_workspaces_workspacemanager_workspacemanager → frontend_lib_clientapi_listworkspaces` |
| 8 | `frontend_components_workspaces_workspacemanager → frontend_tests_workspace_manager_test → frontend_components_workspaces_workspacemanager_workspacemanager` |
| 9 | `frontend_components_workspaces_workspacemanager → frontend_app_workspaces_page → frontend_components_workspaces_workspacemanager_workspacemanager` |
| 10 | `frontend_components_common_appshell → frontend_components_common_appshell_appshell → frontend_app_workspaces_page` |

### Orphaned Components

**1** isolated node(s) with no connections:

| Component | File |
|-----------|------|
| `vitest.config.ts` | `frontend/vitest.config.ts` |

---

## 6. How to Navigate

1. **Interactive D3 Map** — open `graph.html` to explore node connections visually.
2. **Knowledge Graph Queries** — use MCP tools (`graph_query`, `graph_explain_node`, `graph_impact_radius`).
