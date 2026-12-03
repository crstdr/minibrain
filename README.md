<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/minibrain-logo-dark.svg">
    <img alt="Minibrain" src="assets/minibrain-logo.svg" width="128">
  </picture>
</p>

<h1 align="center">minibrain</h1>

<p align="center">
  <strong>A drop-in, folder-based memory system for dependable AI collaborators.</strong><br>
  <a href="https://minibrain.dev/">minibrain.dev</a> &middot;
  <a href="https://github.com/crstdr/minibrain/releases">Releases</a> &middot;
  <a href="LICENSE">MIT license</a>
</p>

An AI agent is only as dependable as its memory. Minibrain adds a lean set of working instructions to any folder to help your agent keep track of priorities, decisions, boundaries and unfinished work across sessions and context compactions. The instructions guide it to keep that memory organised and relevant as work evolves.

```text
Update this folder with the memory system from https://github.com/crstdr/minibrain.
```

Open your folder in Claude Code, Codex, OpenCode, pi or any agent-enabled editor, and paste the prompt above.

## Local agent autonomy and empowerment

You set the purpose of a brain and decide what its agents can do without asking. The agents doing the work decide how to organise what they learn. They can adapt their memory and working practices as the job changes. If they need more authority, they ask you.

## What you get

- **Adapts to your folder.** Starts fresh or builds on existing instructions, conventions and knowledge, using short principles instead of rigid templates.
- **Local files, Git history.** Uses a local Git repository to track changes, inspect history and recover earlier saved versions. GitHub is not required.
- **Portable across tools and models.** Identity, rules and memory stay in the folder rather than inside one provider or harness.
- **Built-in memory rituals.** Session resume keeps startup context lean, checkpoint verifies structure and commits durable changes, and reflect stores new rules and corrections where they apply.
- **Collections primitive.** Plain-Markdown folders (`collection.<name>/`) scale a brain to structured sets: awaiting-acknowledgment inboxes, tasks, shared assessments and cross-brain roadmaps.
- **Human judgment where it matters.** Tracks decisions waiting on you and notable outcomes awaiting your acknowledgment.
- **[RepoPrompt CE](https://github.com/repoprompt/repoprompt-ce) bonus.** Optional overseer guidance helps coordinate multiple agent lanes while preserving responsibilities, progress and pending decisions across sessions.

## Minibrain app (alpha)

The optional [minibrain app](plugins/app/SETUP.md) adds a local, read-only view over your brains and their collections: **Agents Map** for live activity, active links, open tasks and what needs you (macOS with RepoPrompt CE, plus a built-in sample-data demo that runs anywhere), **Roadmap** for visual dependency graphs across one or many brains (any OS), and plain-Markdown **Tasks**.

https://github.com/user-attachments/assets/42073b5a-2d26-4132-b1a1-eb0f6cae51bb

To install the app, prompt your coding agent:

```text
Set up the minibrain app from https://github.com/crstdr/minibrain.
```

See [plugins](plugins/README.md) and [plugins/app/README.md](plugins/app/README.md) for details and `--demo` commands.

## Benchmarks

Claims about agent memory are easy to make and hard to check. We publish controlled runs and cost comparisons at [minibrain.dev](https://minibrain.dev/), including [Harness memory: still useful?](https://minibrain.dev/harness-memory/) and [Nine models as project manager: score against price](https://minibrain.dev/model-bench/).

## For agents

- Install/adapt: [SETUP.md](SETUP.md).
- Upgrade: read local instructions and adoption record, then [Upgrading](SETUP.md#upgrading).
- Add a plugin: [plugins/README.md](plugins/README.md).
- Read source online or in a temporary checkout outside the destination.
- After installation, follow local instructions rather than this repository.

---

[Website](https://minibrain.dev/), [Releases](https://github.com/crstdr/minibrain/releases), [MIT license](LICENSE).
