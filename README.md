# VoxAI — Real-Time AI Voice Agent

[![CI](https://github.com/Sohail-AI-Architect/build-ai-voice-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/Sohail-AI-Architect/build-ai-voice-agent/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://frontend-two-flame-37.vercel.app)
[![Next.js](https://img.shields.io/badge/Next.js-16-black?style=for-the-badge&logo=nextdotjs)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Python-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](./LICENSE)

VoxAI is a real-time conversational voice agent: **speech in → AI response → spoken reply out**. It combines a Next.js frontend with a FastAPI backend (Groq + ElevenLabs integrations).

**Live demo:** https://frontend-two-flame-37.vercel.app

## Try the demo

Start with a short sample phrase and follow the transcription, response and speech stages. Use test audio you have permission to send to the configured providers.

[Open the demo](https://frontend-two-flame-37.vercel.app) · [Inspect CI runs](https://github.com/Sohail-AI-Architect/build-ai-voice-agent/actions)

## What It Solves

**Problem:** Most AI demos are text-only and don’t show a real voice workflow.

**Solution:** VoxAI demonstrates a practical voice-agent experience with authentication, live conversation UI, streaming/status states, and backend API integration for speech/response handling.

## Screenshots (Phase-2 UI)

| Dark Mode | Light Mode | Auth / Active UI State |
|---|---|---|
| ![Home dark](docs/screenshots/home-dark.png) | ![Home light](docs/screenshots/home-light.png) | ![Auth screen](docs/screenshots/auth.png) |

## Key Features

- **Real-time voice workflow:** mic capture, speech processing, AI response, spoken output.
- **Auth-protected app flow:** sign up / sign in / sign out UI and session-aware app behavior.
- **Modern UI polish:** responsive layout, clear status cards, loading/error states.
- **Dark/Light theme toggle:** system preference + `localStorage` persistence.
- **Smooth micro-interactions:** transitions/animations with `prefers-reduced-motion` support.
- **SEO/Sharing:** OpenGraph/Twitter metadata + OG image.

## Architecture

```mermaid
flowchart LR
  U[User Browser] --> FE[Next.js Frontend]
  FE -->|Auth + Voice API calls| BE[FastAPI Backend]
  BE --> STT[Speech-to-Text / Groq]
  BE --> LLM[LLM Response]
  BE --> TTS[ElevenLabs TTS]
  BE --> FE
  FE --> UI[Conversation + Status UI]
```

## Tech Stack

- **Frontend:** Next.js 16, React 19, TypeScript, Tailwind CSS
- **Backend:** FastAPI (Python), Groq, ElevenLabs
- **CI:** GitHub Actions (frontend lint/typecheck/build + backend smoke checks)

<details>
<summary>Blank configuration checklist</summary>

Copy only the settings you need into local environment files. Keep credentials outside Git.

| Template | Variable | Local value |
| --- | --- | --- |
| [backend/.env.example](backend/.env.example) | `GROQ_API_KEY` | |
| [backend/.env.example](backend/.env.example) | `GROQ_BASE_URL` | |
| [backend/.env.example](backend/.env.example) | `GROQ_MODEL_NAME` | |
| [backend/.env.example](backend/.env.example) | `ELEVENLABS_API_KEY` | |
| [backend/.env.example](backend/.env.example) | `ELEVENLABS_VOICE_ID` | |
| [backend/.env.example](backend/.env.example) | `ELEVENLABS_MODEL_ID` | |
| [backend/.env.example](backend/.env.example) | `ELEVENLABS_OUTPUT_FORMAT` | |
| [backend/.env.example](backend/.env.example) | `HOST` | |
| [backend/.env.example](backend/.env.example) | `PORT` | |
| [backend/.env.example](backend/.env.example) | `RELOAD` | |
| [backend/.env.example](backend/.env.example) | `CORS_ALLOW_ALL_ORIGINS` | |
| [backend/.env.example](backend/.env.example) | `FRONTEND_ORIGINS` | |
| [backend/.env.example](backend/.env.example) | `VERCEL_FRONTEND_ORIGIN` | |
| [frontend/.env.example](frontend/.env.example) | `NEXT_PUBLIC_BACKEND_URL` | |

</details>

## Quick Start

### Frontend
```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

### Backend
```bash
cd backend
python -m venv .venv
# activate venv, then:
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload
```

## Environment Variables

- `frontend/.env.example` — frontend API/base config placeholders
- `backend/.env.example` — backend keys/config placeholders (Groq/ElevenLabs/CORS etc.)

> Never commit real API keys or secrets.

## Verified Checks (local)

```bash
# frontend
cd frontend
npm run lint
npx tsc --noEmit
npm run build
```

Backend tests are wired in CI (Python environment); this machine may not have Python installed locally.

## Security Notes

- API keys stay server-side in backend env.
- CORS is configured for allowed frontend origins.
- No secrets committed; `.env.example` files provided.

## License

MIT — see [LICENSE](./LICENSE).
