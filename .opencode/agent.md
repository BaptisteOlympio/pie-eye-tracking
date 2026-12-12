# Agent conventions

## Worktrees

All git worktrees for this repository live under `.opencode/worktrees/<name>`
inside the repo root. Never create worktrees outside this directory (not in
`~/.local/share/opencode/worktree`, not next to the checkout).

The directory is configured in `.opencode/opencode.json`:

```json
{
  "worktree": {
    "directory": ".opencode/worktrees"
  }
}
```

This is the source of truth — it must stay in sync with this file. If the
location needs to change, update the config, this document, and `.gitignore`
together.

`.opencode/worktrees/` is ignored by git. Do not commit worktree contents.

## Checks

Run `make check` before considering work done.
