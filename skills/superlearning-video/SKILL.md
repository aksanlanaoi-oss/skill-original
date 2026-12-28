---
name: superlearning-video
description: "SuperLearning Video — Buat Video Serupa Referensi. Use this skill when pengguna sends a reference video (file or link) and wants a similar video, or a better new version of it. Requested by pengguna on 2026-12-13: 'Install skill superlearning yaitu be"
---

# SuperLearning Video — Buat Video Serupa Referensi

Use this skill when pengguna sends a reference video (file or link) and wants a similar video, or a better new version of it. Requested by pengguna on 2026-12-13: "Install skill superlearning yaitu belajar membuat video serupa sesuai referensi dan dapat menentukan tools nya dan menggunakan tools alat skill untuk membuatnya agar hasilnya menyerupai atau versi baru yang lebih baik" — and refined the same day: "Skill superlearning itu kamu pelajari dan kamu kembangkan di kaggle" (study and develop this skill on Kaggle).

This skill is the conductor, not another renderer. It analyzes the reference, writes the recipe, picks the right existing tool/skill for each element, produces the video through those skills, verifies side-by-side, and logs the recipe so the next reference starts from knowledge instead of zero. That log is the "superlearning": every reference makes the next one faster and closer.

## pengguna's standing constraints (apply before anything else)

- **Vertical by default: 1080×1920.** A landscape batch was deleted entirely for violating this. Only go landscape if she explicitly asks.
- **No-card rule.** Any tool needing card payment is disqualified, not worked around.
- **Muse video generation is region-blocked** for her account. Never plan a step that depends on it; do not retry it.
- **Phrase-series render ban:** the local VM must not render the phrase-video series (that belongs to her external fleet). One-off assemblies she explicitly orders locally are fine.
- **Voice privacy:** her voice is processed locally only, with one scoped exception — her own private Kaggle account. Never upload her voice anywhere else.
- **Honest limits upfront.** If an element cannot be replicated exactly (exact melody, a real person's face, inseparable backing vocals), say so before producing, not after delivery. This is the Emotion Radar rule learned from the Bintang Kehidupan / Duri Terlindung / Thanh Tài mismatches.
- **Copyright:** recreate style, structure, pacing and format — do not copy the reference's assets, music, or footage verbatim for publication. Credit original creators where the format is borrowed (her approved framing: "Dinyanyikan oleh Kreator (cover) — ca sĩ gốc: …").

## Workflow

### 1. Analyze the reference

Get the file first (her upload, or yt-dlp for a public link — respect platform terms). Then measure, don't eyeball:

- **Specs:** `ffprobe` duration, resolution, fps, codecs, audio sample rate/channels, bitrate.
- **Shot list & pacing:** scene-cut detection (`ffmpeg -filter:v "select='gt(scene,0.4)',showinfo"` or PySceneDetect) → cut timestamps, average shot length, rhythm (fast montage vs slow holds).
- **Frames:** extract contact sheets (1 fps thumbnails + one frame per shot), inspect visually: composition, camera movement (static/pan/zoom/handheld), subject, background, color grade, lighting.
- **Text overlays:** position, font style/size, color, outline, animation (karaoke highlight, pop-in, typewriter), safe margins. OCR or transcribe on-screen text where needed.
- **Audio:** music (genre, tempo/BPM, where drops land vs cuts), voice (who speaks/sings, language, pace), sound effects, loudness (LUFS, true peak), silence gaps.
- **Effects/transitions:** zoom punches, speed ramps, crossfades, whip pans, masks, stickers, filters.
- **Hook:** what happens in the first 1–3 seconds — this is usually the element worth copying most faithfully.

### 2. Deconstruct into a recipe

Write the recipe before building anything. A recipe is a timing map plus an asset list:

| Time | Shot/scene | Visual | Text overlay | Audio | Effect |
|---|---|---|---|---|---|
| 0.0–2.5s | Hook | … | … | … | … |

Plus: format (aspect, fps), color look, font choices, music spec, voice spec, and the **similarity targets** — the 3–5 elements that make this reference recognizable (e.g. karaoke highlight + poster background + translation line). Everything else is negotiable; the similarity targets are not.

### 3. Choose tools per element (decision rules)

Map each recipe element to the best existing tool/skill. Prefer proven local routes; escalate to Kaggle GPU only when the element needs a model.

| Element in reference | First choice | Fallback / notes |
|---|---|---|
| Cutting, joining, speed, loudnorm, subtitles burn-in | `ffmpeg_video` skill (FFmpeg 8) | `advanced_video_editing` for silence-cutting, beat-sync |
| Animated text, karaoke highlight, cards, data-driven scenes | `remotion_video` (React, deterministic) | HyperFrames via `programmatic_video` if HTML/CSS thinking fits better |
| Kinetic typography, logo/title motion, intros | `motion_graphics` skill | Canvas motion via `programmatic_video` |
| Talking-head cleanup, filler removal, captions | `video_editing` toolbox (auto-editor, faster-whisper) | Transcript-driven re-edit in `advanced_video_editing` |
| Phrase/language learning format | `phrase_video_production` + `ffmpeg_video` | Locked narration spec; fleet renders the series |
| Short drama / comic drama format | `short_drama_production` | Five core documents per episode |
| 3D scene, character, product spin | `blender_animation` (Blender 5.3, CPU, EEVEE first) | Keep resolution/samples low, no GPU locally |
| Poster/background/sticker images | Image generation/edit tools | Face-preservation limit: restyling from a reference portrait does NOT keep a real person's face — start from the person's own photo, single-step edits |
| Narration TTS | edge-tts recipe (see AGENTS.md) / FPT.AI for Vietnamese | Kokoro has no id/vi voices |
| Singing voice conversion | Seed-VC on Kaggle GPU (see `voice_clone`) | Run the `song_voice_conversion_preflight` checks first: melody source, separability, sample approval |
| Music generation (new song, style-similar) | ACE-Step on Kaggle (DiT-only, fp32, thinking=False) | Cannot reproduce an exact existing melody — surface this upfront |
| Transcription / lyric timing | faster-whisper (local CPU small/base, or Kaggle GPU for large) | Pass numpy arrays, never file paths (PyAV bug) |
| Vocal/music separation | Demucs htdemucs (Kaggle GPU for full songs) | Mute converted vocal in silent regions; envelope-matched leveling |
| AI video generation | Kaggle GPU open models only | Muse video is region-blocked; check model size vs T4 16 GB first |

Decision rules:

- **Simplest tool that hits the similarity target wins.** A static poster + karaoke text beats a fragile AI-video pipeline when the reference is a poster lyric video.
- **Deterministic over generative** for text, timing, and layout (Remotion/FFmpeg); generative only for imagery/music/voice timbre.
- **Sample before full build** when similarity is uncertain: render 10–15 s (the hook + one typical scene), show pengguna, then produce the whole thing. Her verdicts are fast and blunt — a sample saves a full rebuild.
- **New downloaded code** (GitHub skill/tool) needs her plain-words confirmation after the execution-risk check, each item separately.

### 4. Plan: similar vs improved

Ask or infer from her words: "buat serupa" = match the recipe as closely as tools allow; "versi lebih baik" = keep similarity targets, upgrade the weak points. Improvement levers, in her proven order of value:

1. Hook stronger in first 2 s (identity-stamped or single-question hook — Creator Radar evidence).
2. On-screen text bigger/clearer, karaoke highlight following narration.
3. Translation line under lyrics/phrases (her poster-video addition).
4. Cleaner audio: voice loud and dominant, music low, true peak ≤ −1.0 dBTP.
5. Vertical reframing with safe margins if the reference is landscape.
6. Staggered, exact captions + title-card cover if it will be posted (never batch-upload).

State the plan in one short message: what stays, what changes, which tools, honest limits, rough time. Then build — she approves routine steps in advance; surface only genuine hard stops.

### 5. Produce

- Build assets first (images, narration, music, converted vocal), verify each asset alone before assembly.
- Assemble through the chosen skill's own pipeline — this skill does not duplicate their mechanics.
- Keep intermediates in a per-job folder `~/workspace/superlearning-video/<job-slug>/` with the recipe file, so the job is reproducible.

### 6. Verify side-by-side

Before reporting success, compare against the reference and report numbers:

- Duration, resolution, fps, codec, file size (ffprobe).
- Frame grabs at matched timestamps (hook, middle, end) vs reference frames.
- Audio: LUFS, true peak, voice/music balance.
- Similarity targets: each one present? Text readable at phone size? Karaoke in sync?
- Iterate on the weakest target first. If a target proves impossible with current tools, stop and tell her plainly with the closest alternative — do not deliver a silent mismatch.

### 7. Learn (the superlearning loop)

After every job, append to `learning/LEARNING_LOG.md`:

- Reference type + similarity targets.
- Recipe summary and tool choices (what was picked, what was rejected and why).
- What worked, what failed, pengguna's verdict in her words.
- Reusable assets/presets created (fonts, templates, prompts, kernel versions).
- Time taken and quota spent, so estimates improve.

Before starting a new reference, read the log: if a similar format was done before, start from that recipe and say so. Periodically fold repeated lessons into this SKILL.md (surgical edits, dated).

## Kaggle development loop (where this skill is studied and developed)

Per pengguna's refinement, Kaggle is this skill's laboratory: the heavy or experimental parts are studied, tested, and improved there, then codified back here. Her account: **akun-kaggle** (phone-verified, private datasets/kernels only). Connector doc: `~/workspace/custom-connectors/custom.kaggle/CONNECTOR.md` — read it before any Kaggle work; it holds the verified upload flow and fixes. Credential lives only in the registered connection, never in files or chat.

**What belongs on Kaggle (Tesla T4, 16 GB):**

- Reference analysis models: Whisper large-v3 transcription/lyric timing, scene detection at scale, OCR, audio source separation (Demucs), pitch/beat analysis.
- Voice: Seed-VC conversion (proven repeatedly), FreeSVC experiments.
- Music: ACE-Step generation (proven recipe: DiT-only, forced fp32, thinking=False; cover mode OOMs on T4 — known limit).
- Image/video models: open video-generation or upscaling models that fit 16 GB; test small (few seconds, low steps) before promising anything.
- Skill experiments: a new technique from a reference (e.g. a transition style, a caption animation, a color look) prototyped in a kernel before it enters the production recipe.

**The loop:**

1. **Experiment** in a private kernel (`lana-superlearning-<topic>`), private dataset for inputs. One variable at a time; small sample first (10–15 s of video, one chorus, one scene).
2. **Measure** against the reference: same verification as step 6 (specs, frames, LUFS/peak, similarity targets) plus compute time and quota spent.
3. **Codify:** write the winning recipe — exact model, version, parameters, fixes — into this SKILL.md (tool matrix / decision rules) and the LEARNING_LOG. A technique that only exists in a kernel notebook is not learned yet.
4. **Reuse:** production jobs call the codified recipe; kernels are re-pushed by slug, not rewritten from scratch.

**Quota discipline:** 30 GPU-hours/week (108,000 s), resets automatically. Check current usage before a big run; batch experiments into one kernel session where possible; queues vary 0–21 min — tell pengguna when a job is queued vs computing. Failed runs still burn quota, so smoke-test parameters on a tiny input first.

**Privacy:** her voice/song uploads go only to her private Kaggle (the scoped exception); datasets and kernels stay private, verified after creation. Nothing of hers goes to Colab, Hugging Face Spaces, or other external services.

**Known Kaggle facts (proven, do not rediscover):** omit `machineShape` for T4; torch 2.11.0+cu130; dataset creation needs `POST /blobs/upload` with `type:"DATASET"`; status/output endpoints are `/kernels/status` and `/kernels/output` with lowercase statuses; Seed-VC repo is `Plachtaa/seed-vc`; pip protobuf downgrade breaks transformers Whisper (upgrade protobuf separately); `munch` needs `--no-build-isolation`; intermediates to `/tmp`; "Maximum batch GPU session count of 2" when re-pushing while queued.

## Quick invocation

pengguna sends a reference video or link and says e.g. "buat serupa" or "versi lebih baik". Then: analyze → recipe → tool plan in one short message → sample if similarity is uncertain → produce → verify side-by-side → deliver with specs → log the recipe.
