---
name: write-with-chatgpt
description: "Have ChatGPT write or revise an article, research paper, section or report from Codex work. Keep algorithm design and experimental evidence separate, relay the brief to ChatGPT Chat and verify the returned prose. 写论文、写文章、让 Chat 写、把实验结果写成报告、润色论文。Skip algorithm-only, experiment-only and format-only requests."
---

# Write with ChatGPT

Codex owns the technical record. ChatGPT owns the argument, structure, voice, drafting and substantive revisions. Preserve the author's decisions. Default to editable prose. A request for an article does not imply a PDF, submission, publication or permission to share project data.

## Establish the writing assignment

- Use the requested language, audience, genre, length, venue and voice. Infer what is clear from the task. Match the requested unit, from a single abstract to a full paper. Respect requests for an outline, preparation only, local-only work or an explicit writer choice.
- Identify the question worth answering, the strongest supported observation and its most important qualification. Give ChatGPT the material to develop an argument. Avoid prewriting its paragraphs, prescribing a generic outline or asking it merely to polish a Codex draft unless the user supplied or requested one.
- For long pieces, have ChatGPT establish the throughline, terminology and section roles, write coherent sections, then revise across them. Keep the same authorized writing conversation. Revisit the title, abstract and conclusion against the finished body. A short piece usually needs one request.

## Build the evidence in Codex

Read the relevant source artifacts in their own locations. When the work lives in different Codex threads, use the designated sources, retrieve only needed details and follow references back to saved evidence. Do not make the user transcribe information you can access. Keep a private mapping from short IDs to exact file, version, run, table row or source passage.

- **Design** (D1, D2…). State the problem, assumptions, mechanism, rationale, implementation version and which variants are proposed, implemented or tested. Keep theory, intuition and proof status distinct.
- **Experiments** (E1, E2…). Record the variant actually run, protocol, baseline, split, metric, unit, value, uncertainty when available, and limits. Include material regressions, costs and negative results. Link each run to its design version. A run on an earlier version cannot validate the current design. Preserve exploratory versus held-out status.
- **Sources and author input** (S1, S2…). Include the minimum verified citations with supported claims, constraints, terminology, existing prose or style excerpt as relevant. Preserve attribution and exact quotation boundaries. Apply the project's mathematical verification requirements including Lean 4 where required. Never let a writer upgrade an open obligation.

Use only relevant categories. A perspective essay needs no fictional experiment. A method can be explained without results. If records conflict, reconcile against primary artifacts or flag the specific gap and continue with supported material. Exclude secrets, raw logs, full histories and unrelated personal details. Keep local paths in the private map.

## Exchange text with the writer

Read [the desktop procedure](references/desktop.md) before any live exchange. For a research article or a round trip across sessions, use [the local helper](references/exchange.md) to produce a self-contained message and separate the returned prose from checking notes. For a short edit, adapt the [writer instructions](references/writer.md) directly with the relevant text and exact boundary lines `BEGIN DRAFT <id>`, `BEGIN NOTES <id>`, `END RESPONSE <id>` using a fresh ID.

- Review the exact outgoing text and destination. Respect applicable local security checks. Only send with the user's explicit permission covering this ChatGPT destination and material. Use permission already granted. Activation alone does not grant permission. If permission or the destination is missing, prepare the complete message now and ask only for what is needed to proceed.
- Use actual ChatGPT Chat. A Codex worker, side chat, local model or API response cannot establish ChatGPT participation. If the route is unavailable, provide the ready-to-paste message and specific blocker. Resume from the matching reply when available. Do not replace the writer or present a handoff as finished prose.
- When authorized and reachable, send, retrieve, check and integrate the article in the same task. Do not stop at a prompt file or ask the user to shuttle text that the app can carry.

## Verify and deliver

Read the entire returned text as a draft. Check each factual clause, including headings, captions and implied comparisons, against the private map. Inspect evidence independently of the writer's notes. Check version, units, comparisons, causal language, citation support, chronology and omitted qualifications. Recheck the current source if an experiment changed. Distinguish a plausible explanation from a measured or proven result.

If an error changes meaning, give ChatGPT the precise passage, evidence ID, correction and editorial goal within the authorized exchange. Ask it to revise the affected passage and any dependent claims, then check again. Make mechanical fixes locally. Preserve the author's voice and ChatGPT's phrasing where accurate. Keep unsupported passages out of the deliverable and identify material unresolved gaps.

Return clean prose or a new editable file in the requested form. Keep evidence IDs and review notes separate from reader copy unless requested. Preserve real citations. If PDF or Word is explicitly requested, finish the writing and evidence review first, then use the relevant document workflow and inspect the actual rendered file. Preserve the editable source. Report what ChatGPT actually wrote, what Codex checked, and any limitations briefly.
