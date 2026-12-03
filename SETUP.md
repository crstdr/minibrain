# Install or adapt minibrain

Read this guide; adapt the contents of [starter/](starter/AGENTS.md) into the destination root—not a nested `starter/` folder. Its files use their installed names; this guide and the rest of the distribution stay outside the brain.

## Reading order

1. [AGENTS.md](starter/AGENTS.md) — operating blocks, local rules and procedures.
2. [Reflect](starter/.agents/skills/reflect/SKILL.md) — locally retained maintenance procedure.
3. Applicable references: [Git helper header](starter/tools/minibrain.py). Read it when choosing or changing the Git mechanism, not at every startup.
4. [Acceptance checks](#verify-the-installation) — plan and verify the final adapted installation.

Existing minibrain? Start with [Upgrading](#upgrading).

## Setting up a brain for another agent

Leave a short setup note in the destination folder with the brain's purpose, the scope the user has delegated and a link to the [official minibrain release](https://github.com/make-work/minibrain/releases/latest). Leave installation to the agent that will work there. Don't copy another brain's instructions, memory or helper scripts.

**Setup note example:** “This brain is for [purpose]. Your agreed scope is [scope]. Follow `SETUP.md` in [official release URL]. Preserve existing instructions and memory, and record the version you adopt. If minibrain is already installed, follow the upgrade instructions instead.”

## 1. Inspect

- Read the source online or in a temporary checkout outside the destination; never clone this public distribution into private memory.
- Gather context progressively: the user’s purpose, delegation, approval boundaries, privacy/storage policy. Ask for consequential missing choices when the answer would change what you do next—not as an upfront questionnaire—and do not repeat questions already answered.
- Agree each continuing agent's name and scope with the user; preserve existing assignments. Record them in `MEMORY.md` → Owners.
- Inspect existing notes, instructions, host entrypoints, Git/backup state and available tools. Preserve compatible arrangements; propose consequential restructuring and a backup before migration.
- Keep one writer during setup; read-only helpers may assist when authorised. No installation into shared or global instructions without the relevant user's approval.

## 2. Adapt the starter

| Starter file | Installed role |
|---|---|
| `AGENTS.md` | One authoritative local operating contract; preserve unrelated existing rules. |
| `MEMORY.md`, `MAP.md`, `spaces/Project.md` | Working index, discovery and canonical knowledge; adapt paths/content to existing memory. |
| `tools/minibrain.py` | Ready-made Git/Python helper; preserve its safeguards and reconcile existing local configuration. |
| `tools/collection.py` | Optional. One Markdown file per record (default `collection.<name>/<id>.md`); when to add one: below. |
| `.agents/skills/` | Local `reflect` and `writers`, plus thin `resume`/`checkpoint` pointers; verify discovery or use explicit reads. |
| `CLAUDE.md` | Optional `@AGENTS.md` import, only for a host that reads `CLAUDE.md`. |
| `.gitignore` | Default local exclusions; review them and preserve existing policy. |
| `licenses/minibrain.txt` | Retain this notice for copied minibrain material; never replace the destination's own license. |

Keep a table or marked lines; add a collection (`tools/collection.py`) when the user asks or an installed plugin needs one. Adopt the extension and matching core changes together, preserving local helper names and configuration. Set `GOVERNED_FIELDS` for fields requiring recorded authority across all collections, and `NUMERIC_FIELDS` / `SATISFIED_STATES` for each collection's confirmed numeric fields and prerequisite rules. If retaining `kb.py`, set the extension's `CORE_HELPER` to that filename. Create each collection folder where its records belong: usually inside the space that owns them, or at the root when it spans spaces. Collection names are unique across the brain. A collection whose records link to each other by path stays where it is, because moving it breaks those links. List it under `AGENTS.md` → This brain, e.g. "- `collection.tasks/` — one file per task; `python3 tools/collection.py` shows format and commands. To preview a collection, list its field lines in one command, e.g. `grep -H -i -E '^- (state|owner|due):' collection.tasks/*.md`, then open the records you need." Adoption does not authorise migrating existing content.

When an authorised governance change makes an existing header field governed, manually move its value into a dated `## History` entry with reason and authority, removing the header assignment in the same save. Preserve prior History entries and record the approved instruction change.

Fill `[square-bracket placeholders]` in `AGENTS.md` and memory files from established facts; record honest unknowns and remove unused rows/entries. Clarify missing delegation before acting; placeholders grant no authority. Keep usable path defaults or preserve compatible existing paths, updating references together. Seed `<standing_rules>` only with explicit user rules or confirmed generalisations; an empty block does not revoke existing rules. Preserve their scope and record where any unmigrated rules remain. Record the source URL, inspected ref/commit/date and local adaptations in the existing canonical record; unknown provenance stays unknown.

Keep the XML blocks together at the start of `AGENTS.md`. Verify the host's actual loading path; load the contract once. A host requiring leading metadata or different entrypoints needs a recorded adaptation, not blind copying.

For RepoPrompt CE, add the block in [hosts/repoprompt.md](hosts/repoprompt.md); keep its overseer clauses only for an assigned overseer role. Omit it if the host already supplies RepoPrompt guidance.

If the user names several writers, list them under Owners; they follow `.agents/skills/writers/SKILL.md`. The lock covers this folder only: with separate clones or synced copies, keep a single writer. Neither a source link nor a peer message grants authority.

The starter uses Git and Markdown, not a mandatory storage scheme. Other mechanisms must preserve coherent saves, bounded startup, canonical knowledge, evidence, privacy and unfinished work. Declare unavailable capabilities and verify substitutes. Keep required instructions, maintenance and skills local; operation must not depend on setup chat or this checkout.

## 3. Save and verify

Requires Git and Python 3.8+. Install the helper at `<brain>/tools/minibrain.py`; it locates the brain from that path. If Git has no commit identity, set one for this repository only, never globally.

For collection SQL queries, verify the installed Python provides `sqlite3`. Collection checks and `graph` work independently of that module. Dependency installation requires approval.

Before `git init`, check for an enclosing repository with `git rev-parse --show-toplevel`; distinguish “not a repository” from inspection failure. Resolve integration rather than nesting accidentally. The helper supports a normal dedicated Git working copy, not linked worktrees or distributed sync. Never adopt a public code remote for private memory.

For a new Git brain, copy only chosen files (including hidden skills), adapt them, stage by name, inspect the complete staged diff/stat, then use the supplied helper's `commit` command as in Checkpoint step 4. It supports the first commit and runs the staged and post-commit checks. Follow its failure message. See [helper header](starter/tools/minibrain.py).

For existing brains, preserve knowledge and local adaptations; see [Upgrading](#upgrading) for legacy paths and names.

Run applicable [acceptance checks](#verify-the-installation). Check that no unresolved adoption placeholders remain; `minibrain.py` does not check them. Report changed/preserved material, the local entrypoint and remaining decisions. No implicit push or new tool/service/data-access permission.

## Verify the installation

Test the final local installation. Inject faults only into disposable copies.
Fresh-session checks require a separate session without the setup conversation;
compaction is not a fresh-session test.

- Loading: verify the actual entrypoint loads the contract once, with the local
  skills; required skills and assets survive saving without the source checkout.
- Resume: from files alone, recover purpose, current work, every human wait
  and next action within budget. Compare with sources, not just the index.
  Preserve and report another writer's unfinished work.
- Memory: find knowledge without an open thread; trace its evidence and
  supersession. Distinguish current state, history, inference and unknowns.
  Evidence dates, not save dates; sourced focus.
- Saving: persist related knowledge, navigation, index and outcome together.
  Check that incomplete staged saves, broken links, duplicate registrations
  and thread overflow are detected.
- Continuity: after restart, apply relevant lessons and revised permissions
  with their conditions; retain decision owners and reopening conditions;
  raise due or overdue commitments and triggered standing rules.
- Reflection: retain explicit principles with scope; confirm inferred ones.
  Make the smallest authorised improvement—or no change.
- Spaces, if used: create, find, promote and extend one without losing
  knowledge, links or attachments, or loading every descendant at startup.
- Shared writers, if used: verify ownership, contention, release and scope
  boundaries; agents must honour refusals. Otherwise retain one writer.
  Replacement waits for predecessor; cross-area closure reads all owners' sources;
  attribute saves.
- Upgrades: preserve user knowledge, principles and local adaptations;
  record the source revision and approved differences.

Report host, revision and pass / fail / not run per applicable check;
describe observed equivalents for adapted mechanisms. Unfinished checks
mean partial acceptance. Structural checks do not prove agent compliance
or comparative benefit.

## Optional plugins (beta)

The core install never requires plugins. Add one only on request: [minibrain app](plugins/app/SETUP.md).

## Upgrading

1. Read the destination's instructions and adoption record: note the adopted ref and its local adaptations. Obtain upgrade authority; preserve unfinished work and keep other writers read-only during protocol changes.
2. Inspect the upstream delta outside the destination: `git diff <adopted-ref> <target-ref> -- starter hosts plugins`, or the corresponding GitHub compare view. Read changed source files. In a separate minibrain clone checked out at the target ref, run `python3 tools/upgrade_diff.py HEAD <brain-dir> [--from <adopted-ref>]`. In step 3, account for every line it does not mark `have`. Use the recorded commit even if untagged; if unavailable, disclose the missing baseline rather than assume the nearest release. For pre-0.3.0 installations or those without a recorded minibrain ref, follow this guide's adaptation process while preserving existing memory and local rules.
3. Compare each upstream change with the matching local file: skip it if already fully present; take it where the local text still equals the adopted ref; merge where adapted; ask the user about a change that conflicts with a local rule. Keep local rules pending resolution; report any unapplied upstream changes. Preserve user knowledge, standing rules and adaptations; move an existing `<principles>` block's rules into `<standing_rules>` intact. Inspect newly managed paths before replacing the helper. Update installed plugins by their SETUP's Update steps. A new release grants no authority to migrate, install or publish.
4. Check references to changed sections, commands and skills. Verify each recorded local adaptation against the merged files; changes or removals require approval. Verify helper configuration and coverage match the installed layout.
5. Run applicable [acceptance checks](#verify-the-installation), using the installed helper or verified equivalent. Verify before recording the adopted target ref, local adaptations and unapplied upstream changes; disclose remaining verification gaps. All writers reload before overlap resumes.

From 0.9, history lives in `git log`. Move an existing `CHANGELOG.md` to `archive/changelog-<YYYY-MM-DD>.md` (the date of the move), add the first line "Archived <YYYY-MM-DD>; history continues in `git log`.", and remove local rules that require updating it. If the local Resume reads its latest entries, replace that read with `git log -3 --date=short --format='%ad %s%n%b'`.

Legacy root notes and `topics/` remain supported; folder-space features apply only under `spaces/`. Retain `Map.md` with a matching `MAP_FILE` setting, or agree a file/link migration; case-only renames may need an intermediate name. Existing installations may retain `kb.py`; rename only during an authorised upgrade and update command references together. Retained helper lacks `commit`? Keep the earlier Checkpoint steps 4–5: `check --staged` unpiped, the commit chained with `&&`, then `check` unpiped.

### Migrating acknowledgments

Move pending entries from the old Awaiting acknowledgment list in `MEMORY.md` into `collection.awaiting-acknowledgment/<id>.md`, keeping their original dates and evidence. An unexpected production rollback merits a notice; moving notices belongs in the migration report. An empty inbox is valid.

Example: `collection.awaiting-acknowledgment/production-rollback.md`

```markdown
# Production release rolled back
- state: awaiting-user
- date: 2026-11-28
- by: Release lead
- source: releases.md#rollback @ previous release restored in production
```

If records migrated, validate the committed destination inbox from the target clone: `python3 -B plugins/app/tasks.py --collection "<brain-dir>/collection.awaiting-acknowledgment" check`. Reconcile its pending outcomes with the original list.

## Implementation limits

Instructions and structural tests do not prove agent compliance, semantic completeness, confidentiality or cross-host compatibility. No scheduler, autonomous runtime, encryption or distributed lock is supplied.
