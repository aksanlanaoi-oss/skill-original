---
name: song-voice-conversion-preflight
description: "Song Voice Conversion Preflight. Pin down what must stay original"
---

# Song Voice Conversion Preflight

## Pin down what must stay original

- Ask which parts must remain exact before any conversion or generation starts. Cover the melody, the backing music, the backing vocals, the lyrics and the language in one short confirmation.

- Separate a request to keep the original melody from a request to create a new song in a similar style. Treat them as different jobs with different tools.

- Say plainly when a generative music tool cannot reproduce the exact original melody. Offer the routes that can keep it, such as converting the original vocal or singing over the original backing, before producing a sample.

## Check separability before converting

- Inspect the source track for overlapping lead vocals, chorus backing and harmonies before promising that only one voice will change.

- Warn before the work starts when the lead and backing vocals cannot be separated cleanly. State exactly which original voices would remain audible in the result.

- Stop and ask for a choice when the retained parts conflict with the request. Offer converting the whole vocal stem, using a cleaner source, or accepting the retained backing.

## Prove it with a short sample

- Produce a short sample from the hardest section first, such as a chorus with backing vocals, rather than an easy verse.

- Send the sample with the known limits stated in plain words and wait for approval before converting the full song.

- Treat a complaint about the sample as a question about which element is wrong. Ask whether it is the melody, the retained voices, the converted voice or the mix, and change only that element.

## Deliver with the limits already known

- Report the verified duration, codec and file size with the finished file.

- Restate any limit the user already accepted, and never disclose a melody or separability mismatch for the first time at delivery.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to sing over the original backing when the exact melody matters and no clean vocal stem exists. Mixing a real take keeps the melody exact.

- Convert the original language vocal first when a translated version keeps drifting from the melody. It separates the voice problem from the melody problem.
