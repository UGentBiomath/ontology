
## Never restore files with `git checkout --` while work is uncommitted (2026-07-27)

Ran negative controls by mutating a `.ttl`, re-running the gate, then
`git checkout -- <file>` to restore. Three files still held uncommitted step-3
work; the checkout silently threw it away. Cost: ~20 minutes re-typing edits
whose exact text only existed in the transcript.

**Rule:** a negative control mutates a file that may be dirty, so restore from a
copy, never from git:

```bash
cp "$f" /tmp/ctl.bak ; <mutate> ; ./test-cqs.sh ; cp /tmp/ctl.bak "$f"
```

`git stash`/`git checkout` are for restoring to a *commit*, and a negative
control is not at a commit. Better still: commit the step first, then run its
controls — a green gate is a fine thing to commit before proving it can go red.
