# Frontend Documentation

## Overview

The frontend is a Next.js application that provides an interactive interface for whale species generation and rating. Built with TypeScript and Tailwind CSS, it offers a responsive and intuitive user experience.

## Tech Stack

-   **Next.js 15.5.4** - React framework with App Router
-   **TypeScript 5** - Type-safe development
-   **React 19.1.0** - Latest React features and concurrent rendering
-   **Tailwind CSS 4** - Utility-first CSS framework
-   **Prettier 3.6.2** - Code formatting
-   **ESLint 9** - Code linting

## Architecture

### App Router Structure

Using Next.js App Router for improved performance and developer experience:

```
src/app/
├── page.tsx           # Home/landing page
├── layout.tsx         # Root layout
├── globals.css        # Global styles
├── about/
│   └── page.tsx       # About page
├── contact/
│   └── page.tsx       # Contact page
├── tool/
    └── page.tsx       # Main species identification tool
```

### Atomic Design System

Components are organized following Atomic Design principles:

```
src/components/
├── atoms/                    # Smallest building blocks
│   ├── Input/               # Form inputs
│   ├── LinkButton/          # Navigation buttons
│   └── SimpleButton/        # Action buttons
│
├── molecules/               # Simple component combinations
│   ├── ContactForm/         # Contact form
│   ├── MenuButton/          # Navigation menu
│   ├── Stars.tsx           # Star rating component
│   └── TagChip.tsx         # Species tag chips
│
├── organisms/               # Complex components
    └── NavLinkBar/         # Main navigation
```

## Development Setup

### Prerequisites

-   Node.js 18+
-   npm, yarn, pnpm, or bun

### Installation

```bash
cd frontend
npm install
```

### Development Server

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
# or
bun dev
```

Visit [http://localhost:3000](http://localhost:3000)

## Scripts

```json
{
    "dev": "next dev --turbopack",
    "build": "next build --turbopack",
    "start": "next start",
    "format": "prettier --write .",
    "lint": "npx eslint .",
    "lint:fix": "npx eslint . --fix"
}
```

## Configuration

### TypeScript Configuration

-   Strict mode enabled
-   Path aliases configured (`@/` for `src/`)
-   Next.js optimizations

### Tailwind CSS Setup

```javascript
module.exports = {
    content: [
        "./src/pages/**/*.{js,ts,jsx,tsx}",
        "./src/components/**/*.{js,ts,jsx,tsx}",
        "./src/app/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            // Custom design tokens
        },
    },
    plugins: [],
};
```

### Next.js Features

-   **App Router** for improved performance
-   **Turbopack** for faster builds
-   **Image Optimization** with next/image

## Deployment

### Vercel (Recommended)

```bash
npx vercel deploy
```

### Custom Server

```bash
npm run build
npm run start
```

### Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
HUGGING_FACE_TOKEN=your_token_here
```

## Accessibility

We aim to be fully accesibilty compliant (AA) see our accesibility plan for more info
