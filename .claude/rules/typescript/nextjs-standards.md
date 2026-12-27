# TypeScript & Next.js Standards

- Strict TypeScript (`strict: true`); avoid `any`.
- Use App Router conventions, Server Components by default, and `'use client'` only for interactive state.
- Keep API calls typed against backend Pydantic schemas.
- Run `pnpm lint` and `pnpm build` before opening a PR.
