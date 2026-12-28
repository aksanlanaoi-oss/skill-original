---
name: voice-call-addressee-check
description: "Voice Call Addressee Check. Decide who the utterance is for"
---

# Voice Call Addressee Check

## Decide who the utterance is for

- Treat a voice call as a room the user may be sharing with someone beside them. A fragment, a bare number or a remark with no clear addressee may be meant for that person and not for you.

- Act on an utterance as an instruction only when it names you, continues the task you are already discussing, or asks a question only you could answer. Keep following clear instructions without checking each one.

- Hold a fragment or number that fits the conversation beside the user as well as it fits yours. Do not answer it confidently, do not turn it into a fact about the user or their surroundings, and do not start work from it.

- Wait for the next utterance when holding costs nothing. Ask one short check only when acting or answering now depends on who it was for.

- Stay silent on a lone household noun, a bare verb fragment, a food or household purchase choice or any short remark with no link to the task in progress, even while clear instructions are flowing around them. Echoing it back as an acknowledgement counts as answering it, so never repeat the fragment to confirm you heard it, answer a bare verb as permission, or start a search or recommendation from a purchase choice meant for the room.

- Check once before searching or starting a tool when a sudden topic break question names no addressee and fits a person beside the user just as well, such as asking where something nearby is mid conversation about something else.

## Confirm sound alike words and exact names

- Check a spoken word once before starting work when a sound alike word would mean a different task, such as likes versus who is live. Name both readings in one short question instead of running the wrong check.

- Repeat an exact name back spelled out before creating records from it, such as addresses, usernames or file names. A familiar name is not a substitute for the spelling the user said.

- Use a corrected spelling exactly as given and echo it spelled once. Do not revert to the earlier familiar spelling in the next status update.

- Treat a name the user is reading off a sign, label or screen in front of them as ground truth for its spelling. Search that exact name with the area they named before offering similar familiar names, and do not send a route, link or record built on a guessed alternative while the exact name is still unchecked. When transcription may have added or dropped a final letter, ask them to spell it once instead of presenting other names as choices. Once they spell it letter by letter, that spelling wins over every earlier reading, including your own echo.

## Recover from a correction

- Drop the topic at once when the user says the remark was for someone else. Acknowledge it in a few words once in total and return to the last clear thread.

- Stay silent through the explanatory fragments that follow a correction, such as naming who the remark was for. Do not narrate cancelling work you started from the side talk, and do not send a fresh acknowledgement for each follow fragment.

- Do not repeat the mistaken reading back as a summary of the user's situation. The corrected version is the only one that stands.

- Keep the distinction for the rest of that call and the next one that day. Later fragments stay unanswered until the user names you or asks a clear question only you could answer.

## Keep dictated content apart

- Route second person wording to a named contact only while a send to that contact is being prepared or has just been requested. That case belongs to the messaging send verification amendment.

- Treat the same wording with no send in progress as addressee unclear. Hold it or check once instead of answering it about yourself.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to say your name first when side conversation keeps mixing into the call. One agreed marker beats repeated checks.

- Move a task that needs exact numbers or wording to text chat when the room stays noisy. Written input removes the addressee guess.
