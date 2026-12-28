---
name: ffmpeg-video
description: "FFmpeg Video (Upgraded). Know the installed build"
---

# FFmpeg Video (Upgraded)

## Know the installed build

- Use the system FFmpeg 8.1.2 at `/usr/bin/ffmpeg` with `/usr/bin/ffprobe`. It includes libx264, libx265, libass, libfreetype, libmp3lame, libopus and loudnorm support.

- Probe every input before editing with `ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels -of default=noprint_wrappers=1 <file>`.

- Run the helper at `~/.claude/skills/ffmpeg_video/scripts/verify.sh <file>` for the same check in one command.

## Assemble without the known failures

- Normalize every narration clip to 48 kHz stereo WAV before concatenation. Mixed sample rates and MP3 frame padding silently truncate or drift the joined timeline, which was the main bug in the first phrase videos.

- Build slow repeats from the normal clip with `atempo=0.62` instead of recording a second take, so the voice stays identical.

- Join finished segments with the concat demuxer and stream copy only when every segment shares codec, resolution, frame rate and audio format. Otherwise re encode the join.

- Generate phrase cards and chapter cards as PNG frames first, check a sample visually, then turn each card plus its audio into a segment and join the segments.

## Handle audio and subtitles

- Keep one narrator per language in multi narrator videos, with modular audio tracks per phrase, so one voice can be swapped later without re rendering the picture.

- Add a fixed practice pause of silence after each phrase when the user is learning, and generate that silence with `anullsrc` at 48 kHz stereo to match the narration.

- Deliver subtitles as separate SRT and ASS files and embed one subtitle stream in the MP4. Style ASS for vertical video with large readable type and check that no line overflows.

- Normalize loudness with a two pass `loudnorm` to about minus 14 LUFS for social video when the user wants platform ready audio, and duck background music under narration instead of mixing at a fixed level.

## Split long videos

- Split a long learning video into parts of about five minutes by whole phrases, never mid phrase, and keep chapter cards inside the parts they belong to.

- Render parts separately so a failure loses one part, not the whole video, and keep a combined full version only as a bonus.

## Verify and deliver

- Verify every delivered file with `ffprobe` and report duration, resolution, frame rate, video and audio codec, sample rate and file size.

- Check the assembled timeline duration against the sum of the parts before the final render, and spot check the start, middle and end of the output.

- Deliver the MP4 plus the source data as CSV, the subtitle files and the re render scripts, so the user can rebuild the video later.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [FFmpeg documentation](https://ffmpeg.org/documentation.html) for filter and encoder references. Verify any flag against the installed 8.1.2 build with `ffmpeg -h filter=<name>` before using it in a long render.

## Alternatives for better results

- Choose the Remotion skill when the video needs real animation, springs or data driven scenes instead of static cards.

- Choose a GitHub footage editing route from the programmatic video skill when the job starts from raw camera footage rather than generated cards and narration.
