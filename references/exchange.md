# One writing round

Codex runs this offline helper. The user does not need to operate it. Use a private task directory outside shared or versioned output. Keep raw design records and experimental artifacts intact. Write concise UTF-8 excerpts from the relevant material, each with its own evidence IDs. Never point the helper at a repository tree, a secret file or a raw conversation.

- **brief.md** specifies what the reader should understand, genre, language, audience, voice, length, scope, boundaries and any specific revision request. This is the only required input.
- **method.md** describes the algorithm and its status by version.
- **results.md** contains observations with experiment IDs, exact protocol and version mapping.
- **sources.md** supplies context and verified citation keys, passages, author input or other nonexperimental evidence.
- **draft.md** supplies existing copy only for revision.

Omit unused options. Put design and observations in their own inputs when both matter. A useful concise distinction is “D1 runs a fixed queue. D2 proposes a priority queue and has no implementation. E1 records a stalled job under D1 on a development trace. There is no D2 comparison.” A writer can explain the motivation for D2 without claiming it solved the stall.

Use Python 3 with the absolute path to `scripts/exchange.py` under this skill. The example runs in the private task directory, with `$tool` set to that path.

```powershell
python -I -S -B -X utf8 $tool prepare round-01 --brief brief.md --method method.md --results results.md --sources sources.md
python -I -S -B -X utf8 $tool check round-01
```

Inspect **all** of `round-01/request.md` and the intended destination. The helper includes each selected excerpt verbatim apart from line endings and outer whitespace. It does not redact data. Review the original sources for changes too. Only the text of `request.md` is intended for the writer. Keep `local.json`, the private source map, credentials and paths local. See [the desktop procedure](desktop.md) for permission and actual delivery.

Save only the matching assistant message in `reply-01.txt`, preserving the plain marker lines. Then run

```powershell
python -I -S -B -X utf8 $tool collect round-01 reply-01.txt
```

Read both `round-01/received/draft.md` and `round-01/received/notes.md` and perform the factual and editorial checks in [the skill](../SKILL.md). The helper checks the request ID, boundaries and unchanged local inputs. It cannot authenticate a writer, detect a change upstream of an excerpt, or decide whether a claim is true.

If the draft is empty, inspect the notes in the reply. Resolve material blockers before asking for a revision. For a revision, keep the original, prepare a new directory and ID, add the previous prose with `--draft`, and give targeted feedback in the new brief. Use a separate directory per section or round. Never reuse a manifest received from another party.
