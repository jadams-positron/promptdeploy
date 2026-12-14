---
name: parallelize
description: Run independent subtasks in concurrent subagents while you keep working as the coordinator, then integrate what they return. Use when the user asks to parallelize, fan out, or run subtasks concurrently. The coordinator alone runs git and mutates shared state; subagents read freely but write only to isolated namespaces and hand back artifacts.
---

# Parallelize

You, the coordinator, keep working while subagents run. Subagents read the codebase and write only inside their own namespace, then hand back artifacts that you integrate.

## The invariant

**Only the coordinator runs git or mutates shared state.** A subagent may read anything and write only inside the namespace you assign it. Directly or as a side effect, a subagent must not:

- run git in any form, even `git status`; subagents share your index and `index.lock`, so a concurrent call can abort your commit or leave a stale lock;
- edit files you are editing, or any file outside its namespace;
- install or update dependencies or lockfiles;
- write shared caches, build or test output, or generated files;
- trigger side-effect writes: format-on-save, editor or LSP daemons, git hooks, pre-commit frameworks;
- bind a shared port, or start a daemon, watcher, or background process;
- touch a shared database, container, cloud resource, global config, auto-loaded `.env`, or `.git` metadata;
- follow a symlink out of its namespace.

If a task cannot finish without one of these, do it serially. Per-ecosystem isolation recipes and a brief template: `references/parallelize-playbook.md`.

## Safety checklist

Dispatch a task only if every answer is yes:

1. **Stable reads** -- it does not depend on state you will change, or have changed but not committed, before you integrate it.
2. **Disjoint writes** -- its write set is disjoint from your in-flight edits and from every other subagent's, for the whole dispatch.
3. **Environmental isolation** -- every write, temp files included, lands in its namespace; it touches nothing on the list above.
4. **Self-contained artifact** -- it produces a complete file or report at a unique path, plus a short summary.
5. **Integration independence** -- you do not need its result for your next step.
6. **Verifiable and cleanable** -- you can inspect it, integrate it, test the end state, and remove its namespace.

Small work is cheaper inline. Dispatch no more than you can review and integrate; integrate one wave before you start the next.

## Briefs

A subagent has none of your context. Give it the objective, the unique output path in its namespace, the inputs to read (including the current content of any uncommitted file it must build on, because a worktree cannot see your uncommitted edits), and explicit boundaries: your in-flight files, each sibling's files, and the invariant above. The boundaries line prevents most duplicated work and collisions.

## Integration and cleanup

- Name each namespace `wg-<id>/<task>`, outside the working tree or gitignored, so every isolate is easy to find and remove. Give each one its own temp, cache, and build directories.
- When a subagent returns, check that its writes stayed in its namespace and that yours stayed out of it. Place new files yourself. For a rewrite of an existing file, diff against the version the subagent read and merge; do not overwrite blindly.
- After integrating, run the build and tests once on the end state rather than trusting each subagent's report. Stage explicit paths, never `git add -A` while a namespace exists.
- Clean up only after everything is integrated and green: `git worktree remove <path>` (a refusal means work is not yet integrated; do not force it), then `git worktree prune`. Never `rm -rf` a worktree. Leave nothing orphaned.
