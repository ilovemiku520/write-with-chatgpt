# Write with ChatGPT

**English** · [简体中文](README.zh-CN.md)

**Keep the research in Codex. Give ChatGPT the writing assignment.** This Codex skill brings a draft back to the project so you can check it against the work that produced it.

Imagine your algorithm lives in one Codex conversation, the evaluation in another, and the figures in a project folder. You want ChatGPT to turn that material into a paper. Reconstructing the context by hand takes time, and a single missed version label can change what the paper claims.

[Install](#installation) · [Try a local example](#first-run) · [Use it in a project](#writing-examples) · [Enable automatic selection](#automatic-selection)

## What problem does it solve?

Consider a queue that handles jobs in arrival order. A replay shows an urgent job stuck behind a routine one. A later design proposes giving urgent jobs priority. An appealing sentence for the abstract would be *“Priority scheduling reduced the delay.”* The replay only tested the original queue.

The skill asks Codex to keep the design and the observation separate, then give ChatGPT a specific writing problem. A defensible opening might read like this.

> An urgent job waited behind a routine one in a replay of the original queue. Would letting urgent jobs move ahead shorten that wait? The proposed scheduling rule still needs a trial.

| Stage | Who does what | What you get |
| --- | --- | --- |
| Gather the evidence | Codex connects each run to the version it actually tested. It checks baselines, conditions, negative results and sources. | Separate method and results summaries, with a private map back to the originals. |
| Write the piece | ChatGPT chooses the argument, order, examples and wording for the reader and genre you specify. | Editable prose and separate notes about support or missing evidence. |
| Check and revise | Codex compares the draft with the originals, including captions and implied comparisons. It can ask ChatGPT to revise affected passages within the approved scope. | A checked draft and a short account of any unresolved issues. |

You can request just an abstract, a full manuscript, a technical article or a revision. For an essay, supply your position and sources. Experimental data is optional. If you need Word or PDF, request it explicitly so formatting follows the content review.

## Installation

You need a Codex client that loads local skills. The [helper](scripts/exchange.py) uses Python 3.8+ and the standard library. It requires no API key or package installation. A live exchange needs an authorized ChatGPT conversation and compatible desktop tools or a signed-in browser that Codex can operate. You can prepare a brief locally without connecting to ChatGPT.

Review [SKILL.md](SKILL.md) and the helper first. Choose **one** location. The Git commands below work in PowerShell, Bash and Zsh. Use an unused destination to avoid overwriting or nesting an existing installation.

### For all your projects

Run from any directory to install for your user account.

```sh
git clone https://github.com/ilovemiku520/write-with-chatgpt.git "$HOME/.agents/skills/write-with-chatgpt"
```

### For one project

Run from the project's root directory.

```sh
git clone https://github.com/ilovemiku520/write-with-chatgpt.git .agents/skills/write-with-chatgpt
```

**Without Git**, choose **Code → Download ZIP** on GitHub. Extract it and copy the folder containing `SKILL.md` to your chosen destination above. Name that folder `write-with-chatgpt`. The file should end up at `write-with-chatgpt/SKILL.md`, directly inside the skill folder.

Open a new Codex session in the intended project. Type `$write-with-chatgpt` in the composer or look for **Write with ChatGPT** in the skills list. If it is missing, check the [skill locations](https://developers.openai.com/codex/skills/), remove any extra directory level and restart Codex if necessary.

## First run

Paste this into **Codex**. The example is fictional and needs no project files.

```text
$write-with-chatgpt
Prepare a writing brief for a general audience. Keep it local and send nothing.
Design A processes jobs in arrival order. Design B proposes giving urgent jobs priority.
The only replay used A. An urgent job waited behind a routine one.
Tell me which claims the writer can support and which still need evidence.
```

Look for a brief that describes the wait under A and treats B as an untested proposal. If the brief is accurate, try a live exchange with this follow-up.

```text
Open a new private ChatGPT chat. Send only the fictional brief above.
Ask ChatGPT for a title and one opening paragraph. Retrieve the response,
check each claim against the brief and return the prose separately from the notes.
```

## Writing examples

Replace the example names with accessible conversations or files. Specify the reader, language, desired output and which material may be shared.

**Research paper from separate conversations**

> Use `$write-with-chatgpt`. Take the method from the “Scheduler design” Codex conversation and the results from “Replay evaluation”. Check both against the saved run records. Open a new private ChatGPT chat and send only the approved method summary and aggregate results. Have ChatGPT write the introduction and results in English. Verify the comparisons and return Markdown with separate review notes.

**Technical article for a broader audience**

> Use `$write-with-chatgpt` to turn the public release notes into an article for engineers new to the project. Use the existing private ChatGPT chat “Engineering article”. Send only the public notes. Start with a problem a reader would recognize, explain how the feature works and end with a practical limitation.

**Revise after an experiment changes**

> Use `$write-with-chatgpt` to compare my draft with the corrected evaluation table. Find every affected sentence, including the abstract and figure captions. Prepare a revision request locally. Show me the proposed excerpts before sending anything.

For a long paper, ask ChatGPT to establish the argument and terminology first, then write one section at a time in the same approved conversation. Check the title, abstract and conclusion against the completed body.

## Automatic selection

To make ordinary writing requests trigger the skill, append the following to your project's `AGENTS.md` or your global [Codex instructions](https://developers.openai.com/codex/guides/agents-md/) at `~/.codex/AGENTS.md` by default. Keep existing instructions intact. Use a user installation for a global rule.

```md
When I ask you to write or substantially revise a paper, article, report or
section, automatically use $write-with-chatgpt. Keep the method and results
separate in Codex. Have ChatGPT write the prose and Codex check it.
Send only material authorized for the chosen ChatGPT conversation.
Skip this workflow for experiments, code or formatting alone.
```

Start a new session. You can now ask “Turn these results into an article” without naming the skill. The rule selects a workflow. You still control what may leave the project.

## Privacy and troubleshooting

Keep writing rounds in a private directory outside the repository. Codex normally runs the helper for you. It copies selected excerpts into `request.md` **without redaction**. Review that text and the destination before sharing. Keep `local.json` private because it records absolute paths and input fingerprints. Use only manifests generated locally for your own rounds.

| Situation | What to do |
| --- | --- |
| ChatGPT is unreachable | Ask for the complete `request.md` text. After review, paste it into the intended ChatGPT conversation and bring back only the assistant reply with its marker lines. |
| The desktop reader shows only your request | Check the same conversation in ChatGPT and allow time for synchronization. Avoid resending a request that may already have completed. |
| A response is incomplete or an input changed | Recover the complete reply or prepare a new round with the corrected material. The helper checks boundaries and input changes. Codex still needs to check the claims against the original records. |

For a structured round, `received/draft.md` holds the prose and `received/notes.md` holds the writer's evidence notes. See the [desktop procedure](references/desktop.md), [helper commands and file formats](references/exchange.md) and [writer instructions](references/writer.md).

## License

[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE). This is a source-available project. See the license for exclusions and redistribution conditions.
