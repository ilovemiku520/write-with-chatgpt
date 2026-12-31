# Write with ChatGPT

A Codex skill for writing papers, articles and reports from project evidence. Codex gathers the method and the results separately. ChatGPT writes the piece. Codex checks the returned draft against the underlying records before delivering editable prose.

Suppose an experiment replayed a queue using the original scheduling rule, and a later design memo proposes giving urgent jobs priority. The replay can illustrate why the new rule might help. It cannot show that the new rule worked. This skill keeps that distinction visible through drafting and revision.

## Install

Review [the skill](SKILL.md) and [the local helper](scripts/exchange.py) first. Copy this repository into a single `write-with-chatgpt` directory under your [Codex skills folder](https://developers.openai.com/codex/skills/). For a project installation, run this from the project root if the destination is unused.

```sh
git clone https://github.com/ilovemiku520/write-with-chatgpt.git .agents/skills/write-with-chatgpt
```

Start a fresh Codex session and select `$write-with-chatgpt`. The local helper uses Python 3.8 or later and the standard library. A live exchange also needs authorized access to ChatGPT through compatible desktop tools or a signed-in browser. Available controls vary by client.

## Try it

**Prepare a brief locally**

> Use $write-with-chatgpt to turn the design memo and the evaluation summary into a writing brief for a general audience. Keep it local. Flag any claims that the evaluation cannot support.

**Request a draft**

> Use $write-with-chatgpt to write the introduction. Open a new private ChatGPT chat and send only the approved method summary and aggregate results. Retrieve the prose and check it against the experiment record. Keep the review notes separate.

For automatic selection, you can add this rule to your own `AGENTS.md`.

> Use $write-with-chatgpt when I ask for a paper, article, report or substantive revision. Keep technical work in Codex and use ChatGPT for the writing. Skip this workflow for experiments or formatting alone. Confirm that the destination and material are authorized before sending.

## What leaves your computer

The Python helper runs locally. It assembles selected excerpts into `request.md` without redacting them. Keep writing rounds outside the repository. Review the complete request and destination before authorizing a transfer. The private `local.json` manifest contains absolute paths and input fingerprints. Keep it local and only use manifests generated for your own trusted rounds.

When an authorized route is available, Codex sends the reviewed text to ChatGPT. If a route is unavailable, Codex can prepare a single message for manual use. No API key is required by the helper. It checks request IDs, reply boundaries and changed inputs. A human or agent still needs to check attribution, factual support and source changes.

## Workflow details

- [Desktop conversations](references/desktop.md) covers chat selection, synchronization delays and recovering an incomplete reply.
- [Local exchange](references/exchange.md) explains the inputs and the prepare, check and collect commands.
- [Writer instructions](references/writer.md) separate the article from the evidence notes.

## License

[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE). This is a source-available project. See the license for exclusions and redistribution conditions.
