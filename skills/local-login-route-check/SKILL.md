---
name: local-login-route-check
description: "Login Route Check. Verify the login surface first"
---

# Login Route Check

## Verify the login surface first

- Check how the tool or service actually signs in before promising a route. Read its own help or docs and confirm whether login is a web page, a terminal wizard, or an app on the user's device.

- Confirm where each secret would be typed and who can type there. A page or terminal that only exists inside your machine is not a surface the user can use from their phone.

- Check that any secure entry route can hold every secret the login needs at once. Do not offer a card or browser page that cannot complete the sign in.

- Check a backup or locally installed browser before promising a login in it. Confirm it can reach the internet from this machine and name the credential route it can actually use, since a saved vault password cannot be handed to a local browser.

- Confirm the exact domain and account before showing a secure card when a service has similar domain variants, such as a country domain beside a global one. Name that domain and account in the same message that carries the card, keep one card active at a time, and never announce in one message that a card is coming in the next.

## State a missing route plainly

- Say at the start when there is no safe route for the user to enter the secrets themselves. Name what will not happen instead of opening a browser or offering a card that cannot finish the job.

- Present the real choices once, such as signing in on the user's own device or leaving the tool or account signed out for now. Follow the choice the user picks.

- Do not keep pushing an alternative the user has already set aside in favor of the local route. Restate the local limit once and let the choice rest.

## Verify the sign in actually landed

- Report a login as successful only after an authenticated page confirms it, such as the account name, a signed in menu or content that needs the account. A filled card, a saved credential, a green robot check or a submitted form is not a login.

- Treat a return to an empty login form after verification as a failed login loop, not progress. Say so plainly, correct any earlier success claim at once, and do not resubmit the same credential to test the loop again.

## Handle secrets the user sends anyway

- Brief the user before you trigger any email or phone verification. Say in that same start message that they need to send nothing to chat and that the only action they may need is tapping approve on a card. Never say verification will be settled through their email without that brief, since it reads as an invitation to paste the code.

- Do not use, forward or store a secret the user sends in chat, even when they insist on that route. Never pass it to a browser task and never report a success as achieved with the code they sent. Say plainly in one short line that it will not be used, pause that step, and offer the card or protected route instead.

- Keep the secret value out of every reply, file and search. Refer to it only by what it is, such as an app id or a login code.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer a supported connector or registered API access when one exists for the service. A real connection removes the terminal login problem entirely.

- Install and verify the tool signed out when the user wants it ready. A working signed out install plus one plain limit beats a login attempt with no safe entry route.
