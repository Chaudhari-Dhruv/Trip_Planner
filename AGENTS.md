# AGENTS.md — WAYFINDER Development Guidelines

## Project Overview

**WAYFINDER** (documented as *Smart Trip Planner – AI-Based Travel Planning and Management System* in the finalized SRS) is an AI-powered web-based travel planning and management platform.

- **SRS Source of Truth:** `Documentation/WAYFINDER_SRS.pdf` (v1.0.0). *(Do not modify the finalized SRS.)*
- **Note:** Features mentioned in `README.md` that are not in the SRS (e.g., Home Feed/Discovery, favourite trips, nearby tourist attractions, in-app turn-by-turn directions) must **not** be implemented without explicit user approval.

## Approved Technology Stack

Do not replace or alter these technologies without explaining a technical reason and getting explicit approval:

- **Frontend:** React.js, Vite, Tailwind CSS
- **Backend:** Python, Django, Django REST Framework
- **Database:** PostgreSQL
- **AI Integration:** Google Gemini API (server-side only)
- **Maps & Location:** Google Maps API, Google Places API (Places calls proxied server-side)
- **Authentication:** Django Authentication + JWT
- **Version Control:** Git & GitHub

## Repository Structure

```text
Trip_Planner/
├── frontend/          # React + Vite + Tailwind SPA
├── backend/           # Django + DRF REST API
├── Documentation/     # Finalized SRS and project docs (do not alter SRS)
├── .gitignore
├── .env.example       # Env var template (never store real secrets here)
├── README.md
└── AGENTS.md
```

### Planned Backend Apps (Phase 1+)
- `config/` — Django project settings, root URLs, WSGI/ASGI
- `core/` — Shared permissions, exception handling, pagination, base utilities
- `accounts/` — Registration, login, JWT auth, logout, user profile (R1)
- `trips/` — Trip CRUD, dashboard summary, AI generation/regeneration, summaries, history, search/filter (R2, R3, R8, R9)
- `itinerary/` — Day-wise itinerary, activities, status tracking, calendar scheduling (R4, R7)
- `budgets/` — Category budget allocations, expenses, calculations, analysis, alerts (R5, R6)
- `places/` — Server-side Google Places proxy for nearby hotels & restaurants (R10)

## Development & Security Rules

1. **Scope Discipline:** Implement only requirements documented in the SRS (R1–R10). Confirm any ambiguous requirements before coding.
2. **Modularity:** Keep frontend and backend cleanly separated. Use thin views with a dedicated service layer (`services/`) for AI prompts, Google Places calls, and budget calculations.
3. **Secrets & Environment:** Never hardcode or commit API keys, passwords, or `.env` files. Keep `GEMINI_API_KEY` and server-side Google Places keys strictly on the backend. Use HTTP-referrer restrictions on any browser Maps JS key.
4. **Authorization:** Enforce authentication and object-level ownership (`trip.user == request.user`) on all private endpoints. Never leak one user's trips, itineraries, budgets, or expenses to another.
5. **Dependencies:** Explain the purpose of every package before installing it; avoid unnecessary dependencies.
6. **File Safety:** Do not overwrite/delete existing files without checking their contents. Do not create duplicate files or unnecessary folders.
7. **Terminal & Git Safety:** Do not run destructive commands, commit, or push without explicit approval.
8. **Verification:** Validate inputs, handle external API failures gracefully, write tests for implemented functionality, and keep documentation up to date.
