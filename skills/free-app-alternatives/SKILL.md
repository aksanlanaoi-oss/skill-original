---
name: free-app-alternatives
description: "Free App Alternatives — Alternatif Open-Source untuk Aplikasi Berbayar. Use this skill when pengguna wants to replace a paid app with a free open-source one, asks what a tool from the 'Stop bayar sembilan aplikasi ini' video (@suckarsha, sent by pengguna 2026-12-04) does,"
---

# Free App Alternatives — Alternatif Open-Source untuk Aplikasi Berbayar

Use this skill when pengguna wants to replace a paid app with a free open-source one, asks what a tool from the "Stop bayar sembilan aplikasi ini" video (@suckarsha, sent by pengguna 2026-12-04) does, or wants one of these nine set up. All nine repos were verified live on the GitHub API on 2026-12-04; star counts below are from that check, not from the video's cards (the video's counts run lower/older).

## The nine swaps

| Paid app | Free alternative | Repo | License | Stars (2026-12-04) | What it does |
|---|---|---|---|---|---|
| Higgsfield | Open Generative AI | Anil-matcha/Open-Generative-AI | MIT | 37.6k | AI image & cinematic video generation studio (JavaScript web app) |
| ElevenLabs | VoiceStudio | debpalash/VoiceStudio | AGPL-3.0 | 122.4k | Fully local TTS + voice cloning, runs on your own machine (Python) |
| Semrush | OpenSEO | every-app/open-seo | MIT | 29.6k | SEO research: keywords, site audit, rank tracking (TypeScript) |
| Notion | AppFlowy | AppFlowy-IO/AppFlowy | AGPL-3.0 | 79.9k | Notes, docs, wikis, project boards with AI (Dart/Flutter) |
| Wispr Flow | OpenWhispr | OpenWhispr/openwhispr | MIT | 12.6k | Voice-to-text dictation, local (Whisper / NVIDIA Parakeet) or cloud models |
| Asana | OpenProject | opf/openproject | GPL-3.0 | 18.0k | Project management: tasks, timelines, boards (Ruby) |
| Calendly | Cal.diy | calcom/cal.diy | MIT | 50.6k | Scheduling / booking links, the open Cal.com fork (TypeScript) |
| Intercom | Chatwoot | chatwoot/chatwoot | (custom/MIT-core) | 41.0k | Live chat + omnichannel support inbox (Ruby) |
| Loom | Cap | CapSoftware/Cap | (open source) | 25.9k | Screen recording with shareable links (Rust, desktop app) |

## How each fits pengguna's work

- **VoiceStudio** is the most directly useful one: a local ElevenLabs replacement (TTS + voice cloning, 100% offline) for her phrase-video narration work. Python; CPU inference works but is slow, model downloads are large. Never clone a real person's voice found online without consent — that standing rule still applies; licensed/synthetic voices and pengguna's own voice only.
- **Open Generative AI** is a front-end studio that routes to free/third-party AI image and video model APIs — output quality and each provider's terms vary, and "free" routes can disappear. Treat it as an experiment, not a production pipeline; her proven pipelines (Remotion/FFmpeg/HyperFrames + image generation) stay primary.
- **OpenSEO** fits the Creator Opportunity Radar work: keyword and topic research for TikTok/YouTube series planning without a Semrush subscription.
- **AppFlowy** is a desktop/mobile app (Flutter) — it is something pengguna installs on her own devices, not something asisten runs on the VM. asisten's knowledge work stays in Google Docs/Drive unless she moves.
- **OpenWhispr** is a desktop dictation app for her own computer; on this VM there is no microphone or desktop, so it is a recommendation for her, not a VM install.
- **Cap** is likewise a desktop screen recorder for her own machine.
- **OpenProject, Cal.diy, Chatwoot** are full self-hosted platforms (Ruby/TypeScript stacks, need a database and a server, normally Docker). This VM has no Docker. Only set one up if pengguna names a real use (e.g. a booking page for a business, a support inbox) and a host for it; do not install them speculatively.

## Install status on asisten's VM (2026-12-04, pengguna's order "install semua")

All nine are cloned under ~/workspace/open-source-apps/. Dependency installs verified 2026-12-04:

- **Open-Generative-AI** — deps installed (npm, 1044 packages, submodules in). Web studio; needs provider API keys to actually generate.
- **VoiceStudio** — deps installed (bun install 1089 packages + `setup:api` built the Python backend venv with PyTorch CPU and WhisperX). Backend present at VoiceStudio/backend (main.py). Desktop/Electron front-end not run here (no display); the API backend is the usable part.
- **openseo** — deps installed (pnpm 10.30.3, 360 packages). Note: repo asks Node >=26, VM has Node 24 — install passed, runtime unproven; full use needs its database (Docker compose).
- **openwhispr** — deps installed (npm, 980 packages, --ignore-scripts). Desktop dictation app; not run here (no mic/display).
- **AppFlowy** — source only. Flutter desktop/mobile app for pengguna's own devices; no Flutter SDK on this VM.
- **Cap** — source only. Rust desktop app; no Rust toolchain/desktop on this VM.
- **OpenProject / Chatwoot / Cal.diy** — source only, deliberately not run: server platforms needing Docker + PostgreSQL/Redis, which this VM lacks. Staged for a server of pengguna's; see ~/workspace/open-source-apps/DITUNDA.md.

## Standing constraints

- No-card rule: none of these may be "completed" with a paid tier, card verification, or paid API key without pengguna's explicit decision.
- No-GPU rule on this VM: anything needing a GPU runs on Kaggle free GPU or not at all.
- Verify before claiming: repo stats, licenses, and free-tier claims in videos go stale — re-check the GitHub API before quoting numbers.
- When pengguna asks to actually install one, clone the repo under ~/workspace/, follow its own README, prove it runs with a small real test, and only then report success.
