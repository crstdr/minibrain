---
name: reflect
description: Store a new standing rule, standing instruction or direction, ground or working rule, preference, lesson, or anything the user asks to remember, where it will apply; review recurring friction, changed guidance or a request for reflection; improve the agent's approach and memory proportionately.
---

# Reflect

Read local instructions and relevant memory. Compare recent work with the user's goals, principles and observed outcomes. Diagnose recurring mistakes, contradictions, missed commitments or context friction; distinguish evidence from hypotheses.

Choose the smallest useful improvement—or none. Propose anything outside existing authority.

## Standing rules

Maintain one root `<standing_rules>` block: concise general rules, one per bullet, no examples; preserve scope and conditions. Capture explicit directions, standing rules and preferences; confirm inferred generalisations before adoption. Reconcile conflicts and revisions. Empty means unseeded, not cancellation of existing rules.

Keep evidence, rationale and supersession in canonical memory outside the block. Routine capture need not wait for reflection. Permission or procedure changes retain normal approval and writer safeguards; communicate changed constraints before affected writers continue dependent work.

## Destinations

Keep what the user asks to remember or what a future agent will need. Otherwise stop. Separate claims only when they need different homes.

Keep authority and permissions in the root authority section and writer assignments in `MEMORY.md` under Owners. For other information, update the existing home if it fits. If you need to choose a home, ask when the next agent will look for it:

| When the agent is… | Put the information here |
|---|---|
| Resuming work | A next action or wait in the working index, with a link to the source. |
| Doing a particular task | Approved steps or a task-specific preference in its procedure or skill. Keep a learned remedy there or link to a lesson with its trigger, evidence and limits. |
| Working on a subject | Facts, decisions and their reasons in the subject note. If a collection already tracks the item, update its record. |

If two homes fit, keep the detail where the agent will use it. Link from the other only if needed. Create a note only when no existing home fits. When a decision changes, say what it replaces.

### When the structure no longer fits

Save the item in the closest suitable home now. A new note or a clearer link is often enough. If a category of similar items needs individual status or filtering, propose a collection. If a distinct subject needs several related notes and one place to start, propose a space in `spaces/` or the brain's equivalent.

During reflection, look at what has been hard to file or find. If the same facts keep landing in two places, or one subject is scattered across unrelated notes, propose the smallest reorganization that solves the problem. Show the examples, what would move or be created, and how readers would find it afterward. A proposal grants no permission to restructure. Preserve the records and their incoming links; migrate only within the scope the user approves.

### Check the route

Start at `AGENTS.md` with only the task as a clue. Can you follow the links to the information before you need to act? If so, leave navigation alone. Otherwise, add or clarify the link in the nearest relevant note or index you can reach. Say when to follow it, then recheck that route.

Put a new operating rule in the `<standing_rules>` block of `AGENTS.md` only if it applies across unrelated tasks **and** an agent could act incorrectly before reaching it elsewhere. Keep the rule short. Add a root pointer to a new area only when no reachable index fits.

Then check working-index follow-ups:
- Pending action or decision? → `MEMORY.md` Open threads pointer; apply Work and Threads.
- Priority changed? → Focus.
- Notable outcome unacknowledged? → Awaiting acknowledgment.
- Pointers/navigation stale or missing? → Fix them.
- Plain notes straining under tracked entries (about 100 open, or filtering, dependencies or multi-agent updates going slow or wrong)? → Propose `tools/collection.py` (minibrain `SETUP.md`); install or migrate only with user approval.
- Collection folder crowded with closed records? → Archive them with `tools/collection.py archive`; restore any whose work reopens.

Update only what needs changing; destinations are not a checklist. Persist through the local checkpoint procedure; no reflection diary or duplicate records. If nothing durable changed, no checkpoint.
