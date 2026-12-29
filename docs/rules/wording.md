# Wording

Apply the `unslop` and `technical-writing` skills to every doc. In Claude Code, run `/unslop:unslop` and
`/technical-writing:technical-writing`. The script checks the parts of both skills that do not need judgment.

## Checked by the script

- `heading-one` Start with one level 1 heading, and use no other.
- `heading-levels` Do not skip a heading level.
- `heading-case` Write headings in sentence case. Names keep their capitals.
- `opening-sentence` Put a sentence under the title that says what the file covers or concludes.
- `sentence-length` Use at most 25 words in a sentence, and at most 20 in a numbered instruction.
- `sentence-openers` Do not start two sentences in a row with the same two words.
- `word-choice` Do not use the words in the `BANNED` list in [prose.py](../../scripts/doc_rules/prose.py).
- `dash` Do not use a dash to join parts of a sentence.
- `punctuation` Do not use semicolons, curly quotes, `(s)`, or a slash between words.
- `vague-this` Do not start a sentence with "This" and a verb. Name the thing.
- `trailing-ing` Do not end a sentence with an extra clause such as `, ensuring quality`.
- `bold-label` Do not write a bold label with a colon. Use a heading or a sentence.
- `emoji` Do not use emojis.
- `code-tabs` Indent code with tabs.

## Checked by a person

- Give each doc one job: a tutorial, a how-to, a reference, or an explanation. Link to another doc for the other jobs.
- Say who does what. Use the passive only when the actor is unknown or does not matter.
- Put a condition before the instruction it affects.
- Say what a thing does, or give the number. Cut a sentence that could appear in any project.
- Call each thing by its name in the [glossary](../product/glossary.md), everywhere.
- Do not force ideas into groups of three, and do not write "not X, but Y" for effect.
- Do not use metaphors, idioms, or praise.
