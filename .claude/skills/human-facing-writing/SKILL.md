---
name: human-facing-writing
description: Use when writing, rewriting or reviewing anything people will read in this project, including the README, guides, reports, issues, captions, error messages and replies to the owner.
---

# Writing for people

Write for a curious newcomer who was not in the conversation and does not know aviation. They should understand the main point on the first read and know what to do next.

## Before writing

Check what really exists: open the file, run the command, read the current numbers. Then decide who will read this and what they need to do afterwards.

## While writing

Start with what the reader most needs, and leave detail for later sections or a link. Explain a technical word the first time it appears. Use full, natural sentences of varied length. Prefer a plain verb and a real example to a claim about quality.

Use a heading, table or list when it helps someone find or compare things. Ordinary explanation belongs in paragraphs.

The project sounds like a friendly workshop: curious, practical and open about what is unknown. Excitement comes from the aircraft and the work, so describe those.

| Write this | Instead of this |
|---|---|
| "It should land on water or a runway and carry about a tonne." | "Redefining what amphibious aviation can be." |
| "The hull volume matches a hand sum within 0.2%." | "A robust, validated hull model." |
| "We have not tried this on Windows." | "Windows support is coming soon." |
| "The tank is too heavy for the long trip, so carry kerosene for the reserve." | "The problem isn't energy. It's reserves." |

## Habits to remove when editing

- Setting up a wrong idea just to correct it.
- Telling the reader that something is important, honest or surprising.
- Closing a paragraph with a slogan or a second summary.
- Groups of three used for rhythm, and strings of very short sentences.
- Long dashes, bold text and semicolons used often enough to notice.
- Invented names for ordinary things.
- Mentions of earlier drafts, chats, agents or corrections that the reader never saw.

These are habits to notice, and a sentence may still need one of them. Never swap a clear sentence for an awkward one to satisfy this list.

## Before finishing

1. Compare every number, command, link and claim with its source. Mark estimates.
2. Read it as a stranger. Cut what they do not need.
3. Run `python3 tools/check_docs.py`.
4. For a front page or public document, ask a separate reviewer who has not seen the conversation to read it and describe what they understood.

Research reports carry a "Last edited" date and time under the title, and every new one is added to `docs/research/README.md`.
