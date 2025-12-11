# Frontend Technical Design

## Overview

The frontend is built with **Next.js (App Router)** and **TypeScript**. It prioritizes component reusability and type safety to ensure a consistent user experience.

## Design Decisions & Justifications

### Atomic Design

**Decision**: Components are organized into Atoms, Molecules, and Organisms.
**Justification**:

* **Atoms** (Buttons, Inputs): Ensure visual consistency across the entire app. Changing a button style here updates it everywhere.
* **Molecules** (Search Bars, Cards): manageable chunks of UI logic.
* **Organisms** (NavBars, Grids): Complex sections that form pages.
This structure prevents code duplication and makes it clear where a developer should look to modify a specific part of the UI.

### Server-Side Rendering (SSR)

**Decision**: Using Next.js App Router.
**Justification**: We need the initial page loads to be fast and SEO-friendly (especially for the public gallery). SSR allows us to pre-render the whale images on the server before sending HTML to the client, improving perceived performance.

### Tailwind CSS

**Decision**: Utility-first CSS class system.
**Justification**: Removes the need for separate `.css` files and "naming fatigue" (figuring out class names like `.sidebar-wrapper-inner`). This speeds up development and ensures the final CSS bundle is small (unused utility classes are purged).

## Architecture

### App Router (`src/app/`)

We use the next.js app router

* `page.tsx`: The UI for that route.
* `layout.tsx`: Shared UI (navbars, footers) for that route and its children.

### State Management

**Decision**: Primary state is URL-based (search params) or Server State (React Query / Server Components).
**Justification**: We avoid complex global state stores (like Redux) because the app primarily displays server data. Keeping state in the URL (e.g., `?species=orca`) makes the app shareable and bookmarkable.

## Key Component Locations

* **Atoms**: `src/components/atoms/` (Start here for basic styling changes)
* **API Client**: `src/lib/api.ts` (Typed functions for calling the Backend)
