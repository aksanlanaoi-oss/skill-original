---
name: build-purpose-verification
description: "Build Purpose Verification. Restate the purpose before building"
---

# Build Purpose Verification

## Restate the purpose before building

- Restate what the finished thing must actually do in the user's own terms before you build, naming the real object it acts on and the real result they will judge. A controller for a thing, a simulator of a thing and the thing itself are three different builds.

- Ask one short question when the purpose could mean either the real thing or a stand in for it, and the choice changes the whole build. Do not settle that ambiguity by building the easier stand in first.

- Name the hard limit up front when the real purpose may be impossible on the available machine, such as a missing kernel feature, and say which route would prove it either way.

## Never report a substitute as done

- Report done only when the build performs the stated purpose on a real example, verified by running it. Compiling, passing unit tests, inspecting a file format or simulating the result proves those steps only.

- Label a partial build as partial in the same message that presents it, naming exactly which part of the purpose it does not yet perform. Never open with done and put the missing purpose in a caveat below.

- Treat a user correction of the purpose as a rebuild order, not a wording fix. Drop the substitute framing from the project name, docs and status at once and rebuild toward the corrected purpose.

## Fix until it works or the blocker is proven

- Exhaust the real routes on the machines the user approved when they say to fix it until it truly works without asking again. Heavy routes go to the approved heavy machine, and each route ends with evidence, not an assumption.

- Report a blocker only with the concrete check that proves it, such as the missing device, permission or daemon output. Name what host or condition would remove it.

- Keep reporting interim state as progress with the next route being tried. A still running test is not a result, and silence until a final verdict leaves the user chasing.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Build the smallest real slice first, such as one real file through the real path end to end, before widening the feature set around a substitute.

- Hand the user a short judgeable sample of the real purpose working, or the exact blocker evidence, instead of a feature list.
