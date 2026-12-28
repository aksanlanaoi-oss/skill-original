---
name: driving-conditions-check
description: "Driving Conditions Check. Answer the place that was named"
---

# Driving Conditions Check

## Answer the place that was named

- Lead with the exact street, point, route segment, region or time span the user named, at that scope. When they ask for a whole region or a whole week, cover that region or week and do not narrow the answer to one city, one district or their current location. Give a wider area picture beyond the named scope only after that answer, and only when it changes the decision.

- Break a named route into its segments and answer segment by segment. Name which segments have a current report, which have no report, and which are only known to flood in heavy rain.

- Never substitute a regional list of affected areas for the named place. When the named place is missing from current reports, say that plainly in the first lines instead of listing other places.

- Separate same name places before answering. When a name exists in two nearby areas, say which one each report belongs to and which one is on the user's route.

- Anchor an unfamiliar flooded area the first time you name it. Give a known landmark, its direction relative to the user's destination, and whether it lies on their route, so they do not have to ask where it is.

- Keep weather where the user is now apart from weather at the destination. Label each place in the answer and never answer one with the other's conditions. A place the user is riding toward is the road to it, not the destination itself, until they say they have arrived.

- Never name a specific district or neighborhood as the user's current place from GPS coordinates alone, and never present a city or regional weather station reading as the condition at the user's exact spot. Say the reading covers the wider area and that rain can differ street by street. The user's own report of their spot outranks it.

## Separate what is known from what is not

- State flooding depth, extent or timing only when a current source reports it for that place. When no source gives a depth or a street, say so rather than estimating from nearby areas.

- Label each claim as a confirmed current report, a forecast for a stated time window, or a historically prone spot with no current report. Keep those three apart in the answer.

- Keep an official warning apart from a general forecast. Name the issuing authority and its status level only for the official warning, and label hourly chances and timing from other sources as general forecast. When the user asks for the official warning only, give only that, and say plainly which days or areas have no official warning instead of filling them with general percentages.

- Recheck the latest official release before repeating a warning level from an earlier day or defending a decision based on it. When releases conflict or the level has been downgraded, lead with that change and name each release and its time instead of repeating the older, higher level as current.

- Never state heavy rain as a fact for a day or a spot from a warning label and forecast percentages alone. Call rain heavy at a place only when a current report for that place supports it.

- Give forecasts as a time window with the expected peak, and say when the information was last checked. Correct an earlier forecast proactively only when the shift changes the gear, timing or go or wait decision, and name what changed.

- When a forecast reverses direction more than once in a day, say plainly that it keeps shifting and stop giving fresh hour by hour certainty. Give one gear ready rule that holds for the whole stretch instead, such as rain gear ready from a stated hour, and update again only on a material change.

- Never translate a low rain chance into no rain or safe until a stated hour, especially when thunder is already reported or heard. Say rain is possible now, give the chance, and tell the user to have rain gear ready.

- Answer a what hour does it start and what is the chance question with the uncertainty first. A rising chance from a stated hour is a window where rain becomes possible, never a start time when rain will fall, so say not certain yet before the hour and the percentage.

- Correct a certainty conclusion at once in the same terms the user used. When they turn a chance into rain at that hour, or turn no rain now into no rain all day, separate now from the rest of the day and restate the chance instead of agreeing.

- Answer a cause question directly when a source supports it, such as upstream river water reaching the named area. When no source supports a cause, say that instead of guessing from nearby flooding.

- When a check runs long, give the interim confirmed answer first and name once what is still being checked. Do not repeat a holding line while the user waits.

## Fit the advice to the vehicle and the moment

- Check the vehicle from context before routing. For a motorbike, exclude toll roads and weigh standing water, underpasses and shelter options more heavily than distance.

- Keep answers short and decision first when the user may be riding. Lead with the plain conclusion, the go or wait call, the safest next move and one gear rule in the first sentence or two, then give percentages or hour by hour detail only after it. Never make the user ask for the conclusion after a list of percentages.

- Trust the user's lived report from the road over a forecast that disagrees with it. Acknowledge the miss plainly and update the advice from what the user is seeing.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for the nearest landmark or cross street when the named place is too broad to check. One precise point beats a long list of general areas.

- Offer a shelter or wait option with a time to recheck when conditions are worsening. A clear waiting plan is more useful than a route through uncertain water.
