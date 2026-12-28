---
name: user-footage-edit-intake
description: "User Footage Edit Intake and Delivery. Identify the footage before naming or queueing it"
---

# User Footage Edit Intake and Delivery

## Identify the footage before naming or queueing it

- Inspect the uploaded or linked footage itself before you name it. Read its duration, size and resolution, look at frames from the start, middle and end, and check the audio or transcript when the title depends on what is said.

- Report what the file actually shows in one line and confirm the exact title with the user before you lock a title card, credits, file name or queue label. When the content does not establish a title, ask for the title instead of supplying one.

- Never infer an uploaded file identity from adjacent message fragments, the previous project, or the order messages arrived in. A topic word sent before an upload is not a label for the file that arrives after it, and a file with no new attachment in the request is not automatically the last movie you made together.

- Keep two or more edit jobs in a short separate list, each with its own source and title, such as one uploaded file and one linked video. Confirm each title on its own evidence so a correction to one job is never absorbed by the other.

- Treat a correction of the form not that title as a stop and re-identify signal. Drop the wrong label from the title card, credits, file name and queue at once, say plainly that the label was your inference, and ask the one question that settles the real title. Do not reinterpret the correction as applying to a different job in order to keep the original assumption.

- State the source resolution limit before you promise an output size. An upscale without AI generation stays soft at the larger size, and saying so up front lets the user judge the result against the source they sent.

## Sample any added element before the full render

- Build a short sample of 15 to 30 seconds from a representative hard moment before a full render whenever you add an element the user must judge by ear or eye, such as synthetic sound effects, added music, a new voice, or a strong colour grade. Wait for the verdict on that sample before rendering the whole film.

- Present timing and loudness measurements as measurements only. Accurate placement does not make a synthetic sound believable, and a metric pass is not a substitute for the user hearing the timbre.

- Carry a boundary such as no new music or no added effects through the intro, transitions and outro as well. An intro whoosh, transition sweep or title sting counts as an added effect, not as an exception.

- Stop a rejected recipe instead of iterating it by default. When the user calls added effects fake or ugly, fall back to the original audio with volume, EQ and loudness cleanup only, and offer one new sample only if the user asks to try again. Installing more tools or improving placement accuracy is not an answer to a timbre rejection unless the user asks for that route.

- Label each version distinctly by what changed, such as with or without added effects, so a rejected version is never mistaken for the current one.

## Check subtitles on the hardest frame

- Use descriptive subtitles only when the original dialogue cannot be understood, and say so in the delivery note. Never invent dialogue, names, scores or labels the footage does not establish.

- Lay out two language subtitle blocks with clear vertical separation and check the longest caption in each language on a rendered frame before delivery. Lines cut off at the block edge or overlapped by the other language block fail the check even when short captions look fine.

- Verify a subtitle line the user corrected word for word in the rendered frame at that timestamp. A similar sounding or similar looking word is a different line, and a status update must carry the corrected wording exactly, never the earlier reading.

## Deliver so the file actually arrives

- Verify each finished file before you announce it, and report its duration, resolution and size from that check.

- Put a verified download link in the same message that announces completion whenever the file is large or the chat is a messaging channel where attachments can fail silently. An attachment alone is not delivery, and a completion claim without a working link leaves the user chasing the file.

- Treat delivery as unconfirmed until the link is verified openable or the user confirms receipt. When the user asks where the video is, resend the link in that reply at once with a brief apology instead of pointing back to the earlier send.

- Send an awaited finished edit before scheduled briefs or other reports in the same chat. Hold the brief rather than burying the deliverable the user is waiting for under it.

- Keep the master, the send sized version and any subtitle file together under the confirmed title, and name which one is the master so the user does not have to guess which file to keep.

## Available connectors

- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for uploading a finished edit and returning a verified link the user can open on their phone, when the user has approved that destination.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use the editing, sound design and precision skills found with `muse.skill_search` for the edit mechanics themselves, such as keyframes, grading, mixing and frame accurate cuts. This skill governs intake, sampling and delivery around that work.

- Use the phrase video production skill instead when the job is a multi part learning series with a confirmed narration spec and a render queue.

- Ask for the sample verdict in one word, keep or drop, when the user is busy or travelling.
