<div align="center">

# VoxAI — Real-Time AI Voice Agent

**Talk to an AI agent in real time.** VoxAI captures microphone speech in the browser, streams it to a FastAPI backend, generates a response with Groq, and plays spoken audio back to the user.

[Live Frontend](https://frontend-two-flame-37.vercel.app) · [Backend API](https://backend-three-neon-55.vercel.app) · [GitHub](https://github.com/Sohail-AI-Architect/build-ai-voice-agent)

![Next.js](https://img.shields.io/badge/Next.js-16-black?logo=nextdotjs)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-Python-009688?logo=fastapi&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM%20%2B%20STT-F55036)
![ElevenLabs](https://img.shields.io/badge/ElevenLabs-TTS-111111)
![License](https://img.shields.io/badge/license-MIT-green)

</div>

---

## Overview

VoxAI is a full-stack, real-time voice assistant demo/product foundation. It combines browser voice capture, streaming backend orchestration, LLM responses, and speech playback in a clean authenticated workspace.

### What it includes
- Real-time browser voice capture (MediaRecorder + VAD/silence detection)
- Streaming NDJSON voice responses (`/api/voice/stream`)
- Groq-powered STT/LLM pipeline
- ElevenLabs TTS pipeline with browser speech fallback
- Auth flow: **Sign Up / Sign In / Sign Out** (protected voice workspace)
- Safe health endpoint (no secret/key fingerprint leakage)

## Screenshots

| Auth (Sign In) | Voice Workspace |
|---|---|
| ![VoxAI auth screen](docs/screenshots/auth.png) | ![VoxAI voice workspace](docs/screenshots/home.png) |

## Architecture

```text
Browser (Next.js)
  ├─ Sign Up / Sign In / Sign Out (session cookie)
  ├─ Microphone capture + VAD (MediaRecorder / Web Audio)
  └─ POST /api/voice/stream (audio + history)
        |
        v
FastAPI Backend
  ├─ Auth routes (/api/auth/*, PBKDF2 password hash, signed session token)
  ├─ STT (Groq Whisper)
  ├─ LLM reply (Groq)
  ├─ TTS (ElevenLabs) / browser fallback
  └─ NDJSON stream: transcript -> sentence/audio chunks -> done

Response
  <- transcript / reply text / audio segments
  -> UI transcript + audio playback
```

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js 16, React 19, TypeScript, Tailwind CSS 4, Radix UI, Framer Motion |
| Backend | FastAPI, Python, Uvicorn, Pydantic |
| AI | Groq (STT/LLM), ElevenLabs (TTS) |
| Auth | Email/password signup-signin, PBKDF2 password hashing, signed HTTP-only session cookie |
| Deployment | Vercel (frontend + backend) |

## Repository Structure

```text
build-ai-voice-agent/
├── frontend/                 # Next.js app (UI + auth pages + voice client)
│   ├── src/app/              # /login, /signup, protected voice workspace
│   ├── src/components/       # Header, voice orb, conversation, stats
│   └── src/lib/              # voice + auth API clients
├── backend/                  # FastAPI app
│   ├── routes/               # voice + auth routes
│   ├── services/             # STT/LLM/TTS/auth store
│   ├── tests/                # smoke tests (health sanitization + auth flow)
│   └── .env.example
├── docs/screenshots/
└── .github/workflows/ci.yml
```

## Local Setup

### 1) Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# set GROQ_API_KEY / ELEVENLABS_API_KEY in backend/.env
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2) Frontend

```bash
cd frontend
npm install
cp .env.example .env.local
# NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
npm run dev
```

Open http://localhost:3000.

## Auth Flow (Sign Up / Sign In / Sign Out)

1. **Sign Up**: create account (name, email, password) at `/signup`.
2. **Sign In**: sign in at `/login` (session cookie is set).
3. **Protected workspace**: `/` loads voice agent only for authenticated users.
4. **Sign Out**: header “Sign out” button clears session and redirects to `/login`.

## Environment Variables

### Backend (`backend/.env`)
See `backend/.env.example`. Key values:
- `GROQ_API_KEY` (server-only)
- `ELEVENLABS_API_KEY` (server-only)
- `AUTH_SECRET` (recommended in production)
- `VERCEL_FRONTEND_ORIGIN` / `FRONTEND_ORIGINS` / CORS settings

### Frontend (`frontend/.env.local`)
- `NEXT_PUBLIC_BACKEND_URL` (e.g. `http://localhost:8000` or deployed backend URL)

## Security Notes

- API keys are server-only (never exposed to frontend).
- `/api/health` is sanitized to return only safe status/capability booleans (no key prefixes, fingerprints, or internal env paths).
- Passwords are hashed with PBKDF2-HMAC-SHA256 (no plaintext storage).
- Auth uses signed HTTP-only session cookie.
- CORS is configured for explicit frontend origins/credentials.

## Tests / Verification

### Backend smoke tests
```bash
cd backend
pytest -q
```
Covers:
- `/api/health` does not expose secrets/fingerprints
- auth flow: signup -> me -> signout -> signin -> me
- invalid password rejection

### Frontend quality checks
```bash
cd frontend
npm run lint
npx tsc --noEmit
npm run build
```

### CI
GitHub Actions runs backend smoke tests + frontend lint/typecheck/build (`.github/workflows/ci.yml`).

## API (Key Endpoints)

- `GET /api/health` — safe health/capability status
- `POST /api/auth/signup` — create account
- `POST /api/auth/signin` — sign in
- `GET /api/auth/me` — current session user
- `POST /api/auth/signout` — sign out
- `POST /api/voice/stream` — streaming voice turn (NDJSON)
- `POST /transcribe`, `POST /chat`, `POST /tts`, `POST /voice`, `GET /voices` (voice pipeline)

## License

MIT — see [LICENSE](LICENSE).
