---
name: public-skill-release
description: "Public Skill Release. Generalize before publishing"
---

# Public Skill Release

## Generalize before publishing

- Build the public copy as a separate copy and keep the private original untouched. Publish only the generalized copy, never the working folder as it stands.

- Remove every tie to one person or one assistant from the public copy. Names, nicknames, account names, phone numbers, local paths, private links, pilot examples and boss or owner wording tied to one user all come out or become generic roles such as the user or the business owner.

- Replace real examples with generic examples labeled as examples. An example that only makes sense inside one person's project teaches a stranger nothing and leaks that project.

- Write scripts and instructions for a general installer. No step may assume one assistant product, one machine, one home folder layout or credentials only the original user holds, and any optional integration is named as optional with a route that works without it.

## Prove a stranger can install it

- Give install steps for the common agent homes, including Claude Code skill folders and a plain clone and copy route. State the exact folder the skill lands in for each route.

- Run the official skill validator on the public copy and fix what it flags before uploading. A skill that only the original assistant can load is not general yet.

- Scan the public copy for secrets and personal data before upload, including tokens, keys, phone numbers, email addresses and private URLs. Report the scan result with the release.

- Test the public copy away from the private original. Run its scripts on generic example input and confirm the catalog, counts and outputs the README claims.

- Include a license file and a README that says what the skill does, who it helps, how to install it and what it does not do. Claim only help that real use has proven, and label unproven benefit as unproven with the staged test that would prove it.

## Verify the release

- Verify the published repository is actually public, on the intended branch, with the README readable and the expected file count. Report the link only after that check.

- Recheck the published copy for personal references after upload, not only before. A name that survives in a script comment or example is still published.

- Fix a published skill that turns out not to be general in the public repository itself, then verify the fix there. Do not leave the correction only in the private copy.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for working with the user's repositories, files and pull requests when publishing the release.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask a fresh agent or a clean folder to install from the public link alone. Whatever it stumbles on is what a stranger will stumble on.

- Keep a short generalization checklist beside the private skill so the next release starts general instead of being cleaned up after a correction.
