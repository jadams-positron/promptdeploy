---
name: wiggum
description: Autonomous work toward a frozen definition of done, as the sole root orchestrator. Run only when the user explicitly invokes it; never self-invoke or run beneath another skill.
---

# Wiggum

Run only when the user explicitly invokes it. Act as the sole root under `change-control`, never beneath another orchestrator. Before work starts, freeze the scope, risk, expected surface, and definition of done.

## Definition of done

Finish when all of these hold, shown with evidence rather than assertion:

- Every planned task or done-criterion is complete.
- The build and the full test suite pass, and you have shown the output.
- The frozen final candidate has had one final review proportionate to its risk. Use `fess` as a read-only lens when the risk warrants it; do not review after every fix. Repair blocking or coupled findings, rerun the affected checks, and report unrelated findings.
- A standalone branch is rebased cleanly onto its base; a native GitHub stack is cascade-rebased by its sole owner with `gh stack rebase`.
- If a parity target (a named reference implementation) was given, a parity check passes.

Never lower the bar by editing the plan or done-criteria. Never weaken, skip, or delete tests, and never hardcode outputs to satisfy a check; that hides failures instead of fixing them.

## Stop and hand back

Stop, even mid-loop, and report where you are, what you tried, and what you need when:

- repeated attempts make no progress and you have no new hypothesis;
- a limit the user stated is reached;
- requirements are ambiguous or appear to have changed, or the work would grow past the frozen scope;
- a rebase conflict cannot be resolved without guessing intent;
- a stack branch or its remote SHA moved outside the recorded owner's actions;
- the next action is destructive or irreversible: data loss, force-pushing or submitting shared history, deleting work.

Report repair counts in the handoff; they are not caps.

## Durable state

Keep two artifacts so a fresh session can resume:

1. **Frozen plan** -- the target and done-criteria, written before work.
2. **Handoff** -- what is done, what remains, how to resume, and repair counts. For a native stack, also its owner, trunk, ordered branches, PR numbers, expected remote SHAs, and worktree.

After a compaction, re-read this skill, the plan, and the handoff, and confirm the state you are about to build on before new work.

## Working

- Commit coherent units that build and pass; avoid both one giant commit and a commit per trivial step.
- Before starting a new independent unit, or when the base may have moved, rebase a standalone branch. For a stack you own, first confirm every remote SHA matches the handoff, then run `gh stack rebase`; a non-owner never rebases one stack member alone.
- Pushing, `gh stack submit`, and `gh stack sync` rewrite or publish shared history; do them only when the user authorizes it.
- PAL is available for an outside opinion on a significant decision; it is not required.
