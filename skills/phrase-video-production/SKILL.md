---
name: phrase-video-production
description: "Phrase Video Production. Confirm the spec before any long render"
---

# Phrase Video Production

## Confirm the spec before any long render

- Confirm the target language narrator and the meaning language narrator by name before you build audio.

- Confirm the language used for on screen labels and chapter titles before you build cards.

- Confirm whether a respelling line appears at all, whether it is read aloud and which narrator reads it before you build audio or cards.

- Confirm the narration order for each phrase before you build audio.

- Confirm the practice pause length and the part length before you start the queue.

- Confirm the visual content, including whether images of people appear at all, and how many times each target phrase is repeated.

- Do not carry a previous series format into a new series silently. When the user gives a partial spec, recap the defaults you are about to use in one short list, covering respelling on or off, who reads what, repeats and visuals, and build the sample only from that recap.

- Record the confirmed spec in the build script or data file so a later part reuses the same choices.

## Approve a sample before the queue starts

- Build one short sample with the confirmed spec before you render a full part.

- Show the sample to the user and wait for approval before you start the queue.

- Fix every correction in the sample and rebuild the sample when the user asks for a change.

- Start the queue only after the user approves the sample.

## Run one queue with a pace based ETA

- Run long parts in one sequence in the order the user chose and do not start a second series in parallel on a shared machine.

- Reconcile the queue against delivered, uploaded and superseded versions before you report progress or a queue position. When the user has approved or uploaded a replacement version of a part, stop or drop the older render of that part instead of leaving it ahead of the next part, and say which version is current.

- Measure the time each finished part took and compute the remaining time from the recent pace.

- Give the finish time as a range and name the restart risk when you give an ETA.

- Update the ETA when the pace changes and say what changed the pace.

- Split a long series into parts by whole phrases and keep each part short enough to render alone after a failure.

- Keep the audio and picture for a finished part so a restart reuses finished work where the build route allows it.

## Choose, check and report the external render lane

- Before you commit a render to an external lane, state any known gate on that lane, such as a slider captcha, full free servers or a quota, and name the fallback lane. Say when you will offer the fallback if the gate does not pass, so the wait has a limit the user can see.

- When a gate blocks the lane, report it once and early with what is ready, the exact blocker, how long it has blocked, and that the render has not started, so no render ETA exists yet. Offer the fallback choice at that point instead of repeating that you are still trying each time the user asks.

- Never send a link that only opens inside your logged in browser as if the user can open it on their phone. Say plainly that the page is bound to your session and will fail or ask for a login there, and offer live browser takeover in the app or the fallback lane instead. Warn the same way when the user asks for the link.

- Switch lanes only on the user's choice when they named the lane themselves. Once they choose the fallback, stop work on the blocked lane, confirm the switch, and start the ETA clock only when the render actually starts, keeping gate waiting time separate from render time.

- Name the exact surface inside a provider before you test or report on it. Providers often have similarly named surfaces with different machines, credits and settings, such as a browser sandbox beside a VM devbox. Repeat the surface the user named in every status and result, and never answer for one surface with the other surface's result. When the user corrects the surface, acknowledge it, drop the previous surface's result instead of resending it, and test the corrected surface.

- Verify that a requested tier or CPU change exists on that exact surface and plan before you promise it. Some surfaces have no CPU setting at all because they run in the browser, and some tiers are fixed at creation or paid only. Once verified, state that plainly once with the current spec and the usable fallback, instead of checking the same menus again each time the user asks.

- Answer a status question with the interim confirmed state first, in one line. Say whether it is done or not yet, the current spec or stage, the real blocker, and which fallback is usable now. If a check is still running, give the last confirmed state and name the one thing being verified, instead of a holding line that you will check.

- Stop a scheduled lane guard run quickly when the same provider site is already open in another browser task and navigation is being rejected. Report the lane status as unverified for that run once and let the next scheduled run retry, instead of retrying navigation for tens of minutes and failing the whole run.

- Keep the recorded lane order apart from the runnable order. A frozen lane or one with zero credits is not presented as the primary lane without that qualifier, even when the user just ranked it first. Say it is recorded first but not runnable, name the first lane that can actually run, and when the user parks a lane or restores another to first place, read the final order back in one line and apply that latest ranking.

## Deliver one part at a time and verify it

- Verify each finished part with `/usr/bin/ffprobe` and report duration, resolution, frame rate, codec and file size.

- Send one part at a time and treat it as unconfirmed until the user says it arrived, waiting for that confirmation before you send the next part. When they ask where the file is, say it has not arrived in the other chat, or name a part to resend, resend that part in the current chat at once instead of pointing back to the earlier send. Prefer a download link when an in chat send has already failed to arrive.

- Keep every finished part on disk with its subtitles and re render script so the user can rebuild it later.

- Tell the user the queue position of the part you just delivered and the part that comes next.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Build the picture and audio with the FFmpeg skill when the video uses static cards and narration.

- Build the picture and audio with the programmatic video skill when the video uses HyperFrames or Remotion animation.

- Check the video editing skill when a transcription step needs local speech to text.
