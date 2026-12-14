---
description: Explicitly turn on autonomous mode with frozen scope and one root orchestrator
disable-model-invocation: true
---

Follow the `wiggum` skill as the sole root, with `change-control`. Do not run this command from another skill.

Take the environment from the working tree's direnv; do not run commands through `nix develop` or install dependencies on the fly. If a dependency is missing and it belongs in the Nix environment, add it there and run `direnv reload`; otherwise stop and ask for it.

$ARGUMENTS
