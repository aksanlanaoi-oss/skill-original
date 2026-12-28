# Skill Original

English summary: A collection of 38 original agent skills (SKILL.md format), written in Indonesian, validated with the official skill-creator validator. Copy any folder from `skills/` into `~/.claude/skills/` (Claude Code) or your agent's skills directory to install.

Koleksi 38 skill agent original berbahasa Indonesia, dibuat dengan skill creator dan divalidasi validator resminya (semua lulus "Skill is valid!").

## Sorotan: `auto-skill-finder` — agent yang mencarikan kemampuannya sendiri

Pernah menyuruh agent bikin sesuatu, lalu dijawab "saya tidak punya tool-nya"? Skill ini mengubah jawaban itu.

Dengan `auto-skill-finder`, kamu cukup memberi perintah — misalnya "bikin video animasi teks". Bila kemampuan untuk mengerjakannya belum terinstall, agent **tidak berhenti dan tidak menyuruhmu mencari sendiri**. Agent akan:

1. mengecek skill yang sudah terinstall lebih dulu;
2. mencari kandidat di ekosistem skill terbuka (find-skills / skills.sh), lalu di GitHub;
3. membandingkan 2–3 kandidat dan hanya memilih yang **gratis, lisensinya jelas** (MIT, Apache-2.0, BSD, dan sejenisnya), **tanpa API key dan tanpa kartu**;
4. membaca README, LICENSE, dan script install-nya sebelum menjalankan apa pun;
5. menginstall lengkap dengan dependensinya, lalu **menguji jalan nyata** — bukan sekadar "terinstall";
6. mengerjakan perintahmu sampai hasil akhir terverifikasi, lalu melaporkan apa yang diinstall, lisensinya, dan hasil ujinya.

Sudah terbukti pada uji nyata: perintah animasi teks kinetik membuat agent menemukan dan menginstall skill kinetic-typography berlisensi MIT, melewati kandidat tanpa file lisensi, dan menghasilkan video contoh vertikal 10 detik 1080×1920.

Ini bukan sulap dan bukan janji semua hal bisa: kandidat berbayar, tanpa lisensi, atau yang mewajibkan API key/kartu akan dilewati dan dicarikan alternatifnya; login, kontrak, dan pembayaran tetap langkahmu sendiri. Tapi untuk kemampuan yang memang tersedia gratis dan legal, agent berhenti berkata "tidak bisa" dan mulai bekerja.

Penjelasan lengkap — masalah, solusi, cara kerja langkah demi langkah, contoh nyata, aturan keamanan, cara install dan pakai — ada di [`skills/auto-skill-finder/README.md`](skills/auto-skill-finder/README.md).

## Cara install

```bash
git clone https://github.com/aksanlanaoi-oss/skill-original.git
cp -r skill-original/skills/<nama-skill> ~/.claude/skills/
```

Untuk Muse/agent lain: salin folder skill ke direktori skills agent tersebut.

## Daftar skill (38)

- `1000-gaya-animasi`
- `auto-skill-finder` — agent otomatis mencari, menilai lisensi, menginstall, dan menguji skill/tool gratis yang dibutuhkan perintahmu (tanpa API key/kartu), lalu mengerjakan perintahnya; lihat [README-nya](skills/auto-skill-finder/README.md)
- `build-purpose-verification`
- `business-radar`
- `cari-ide-bisnis-lokasi`
- `cinema-film-1969`
- `creator-opportunity-radar`
- `downloader-video`
- `driving-conditions-check`
- `editing-akurat-presisi`
- `editing-kreator-cleanroom`
- `editing-video-profesional`
- `emotion-radar`
- `ffmpeg-video`
- `free-app-alternatives`
- `hapus-watermark-video-sendiri`
- `human-chat-persona`
- `kartun-2d`
- `kesehatan-triage`
- `local-login-route-check`
- `messaging-send-verification`
- `meta-iklan-budget-terbatas`
- `pendamping-kesehatan-mental`
- `pengusaha-lokal`
- `perbaiki-prompt-claude`
- `phrase-video-production`
- `public-skill-release`
- `rejeki-finansial`
- `satu-take`
- `sculta-3d`
- `self-learning`
- `self-learning-error-prevention`
- `song-voice-conversion-preflight`
- `sound-design-profesional`
- `super-learning-fast`
- `superlearning-video`
- `user-footage-edit-intake`
- `voice-call-addressee-check`

## Catatan

- Hanya skill original yang disertakan. Skill pihak ketiga yang terpasang di mesin pembuat (mis. paket jakeschincariol, academic-*, humanizer, hallmark, impeccable, video-editor-pro) tidak disertakan karena lisensi/kepemilikannya milik pembuatnya masing-masing.
- Beberapa skill menyebut alat eksternal (FFmpeg, Sculta, dll); pasang alat itu terpisah bila dibutuhkan.
- Lisensi MIT, lihat LICENSE.
