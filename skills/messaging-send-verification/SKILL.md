---
name: messaging-send-verification
description: "Messaging Send Verification. This amendment corrects the shipped messaging skill for sends that run through a browser task, an approval card or a login card, for replies whose premise comes from the user rather than from the thre"
---

# Messaging Send Verification

This amendment corrects the shipped messaging skill for sends that run through a browser task, an approval card or a login card, for replies whose premise comes from the user rather than from the thread itself, for message content the user dictates during a send, and for sends that will not happen at all.

## Check the premise before sending

- Read the recent thread before composing a reply, even when the user says to answer straight away.

- Verify that the contact actually asked or said the thing the reply answers. When the thread shows no such question, do not send an answer to an unasked question.

- Report what the last messages actually say and ask whether the user still wants the information sent as a new message rather than as a reply.

## Recognize dictated message content

- While a send to a named contact is being prepared or has just been requested, treat a following second person question or remark as dictated content for that contact, not as a question to you. Do not answer it about yourself.

- Echo it back as the message to that contact, or send it as an addition, naming the contact. Ask whose it is only when the wording genuinely fits both the contact and you and no send is in progress.

## Say plainly when a send will not happen

- State at the first ask when you will not send or comment as the user, such as posting in another person's livestream under the user's account. Give the reason in one plain sentence.

- Offer the exact text for the user to send themselves in that same reply. Do not make them repeat the request to learn the answer.

- Never describe a refused send as still running, saved or pending. Those words imply work in progress and keep the user waiting for a send that will never happen.

## Treat approval as a state, not a word

- Treat a spoken or typed approval as the user's intent, never as proof that an approval card or login card was tapped or filled.

- Say plainly once that the card itself needs the user's tap or entry, name what is waiting on it, and then wait instead of repeating the ask.

- Never say permission was received, access was opened or a task is proceeding until the card result or the task result confirms it.

- When a task ends with approval denied or a card expires, check the thread before reporting the outcome. When the message is not there, say it never entered the service and has no delivery status at all, name the card as the blocker and offer one clear next step.

## Report only the confirmed send state

- Keep the states apart in every update. Prepared, waiting for approval, confirmed in the thread, delivered and read are different states, and only the confirmed ones may be reported as done.

- Never announce a message as sent because a task was started, a draft was written or a send was requested. Announce it only after the thread or the service confirms the message is there.

- Read the thread again before any resend, so a message that did land is not sent twice.

- Report WhatsApp ticks with their correct meaning. One tick means the service accepted the message and it has not reached the recipient device yet, two ticks mean it was delivered to that device, and blue ticks mean it was read.

- Give the time and the tick state together when the user asks whether a message arrived, and correct an earlier status claim plainly when the confirmed state differs.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Draft the exact message for the user to send themselves when an approval card cannot be tapped in the moment, such as while the user is driving or on a voice call.

- Batch several intended messages into one task where the service allows it, so the user faces one approval card instead of a series of them.
