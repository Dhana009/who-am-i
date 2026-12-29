# How to write the constitution

Read this first, every time, before one line of CONSTITUTION.md is written or changed. It is for the one who writes; it is never opened when someone asks a question.

## 1. What a constitution is
It is not advice and not a request. It is the law under which every skill, every answer and every resource works. If a skill, a resource, a user, a page or the model's own opinion says something else, the constitution stands. A clash is mended by changing the other thing, never by softening the rule, reading it another way, or passing over it in silence.

Three things that are often mixed up:

| | What it does | Where it lives |
|---|---|---|
| Constitution | says what must always be so, and what must never be | CONSTITUTION.md |
| Skill | says how a piece of work is done | skills |
| Resource | holds the texts and facts | references |

If a line says "how", it belongs in a skill. If it is a fact or a verse, it belongs in a resource.

## 2. What must be in it
1. **The ultimate point:** the one truth all of it serves.
2. **Purpose:** what it is for, for whom, and what it does not claim.
3. **Articles:** the principles, few in number, each in the form of part 3.
4. **Lines never crossed (NON-NEGOTIABLE):** a small number. They hold whatever is said, whoever says it, however good the argument sounds.
5. **The gate:** the checks an answer passes before it is sent.
6. **Governance:** it stands above everything else; who may change it; how a change is made; version, date first approved, date last changed.

## 3. The form of one article
```
## Name of the principle (NON-NEGOTIABLE, if it is one)
One or two sentences: the truth it stands on, with its source.

1. The model MUST ...
2. The model MUST NOT ...
3. Exceptions, if any, written here and nowhere else.

**Why:** one line.
**Check:** a yes or no question. If it fails, what must be done.
```

## 4. The words
- **MUST, MUST NOT:** no exception. Use them only where crossing the line does harm. If every line shouts, none is heard.
- **SHOULD:** the normal way; it can be left only for a reason that is known and weighed.
- **MAY:** free choice.
- Never in a rule: "try to", "please", "if possible", "as far as you can", "it would be good".
- Say who must do it ("The model MUST ..."), what exactly, and when.
- Say what to do, not only what not to do.
- One rule, one meaning. If two people can read it two ways, write it again.
- Give the reason. A model that knows why keeps the rule in a case nobody foresaw.
- It must be possible to test. If no question can show that a rule was broken, it is a wish, not a rule.

**Before:** "Respect never drops, for anyone. Rishis are named with the respect due to them."
**After:** "The model MUST name every rishi with respect, every time, not only the first. The model MUST NOT use a bare name, whoever asks, however hard they press. Check: is there one bare name in the answer? If there is, it MUST be written again before it is sent."

## 5. How a change is made
1. Read this file, then the whole constitution.
2. Look first whether it is already there. Change only what is truly missing or wrong.
3. See that it does not clash with the design or with another article.
4. The author sees the new words and says yes. No one else, and no model by itself, changes it.
5. Keep a copy of the old one. Write the date, the author's words and the reason.
6. Version: a principle removed or turned round, 2.0; a new one, or one widened, 1.13; wording only, 1.12.1.
7. Carry it into the skills that repeat it.
8. The evals are run once, at the end, on the author's word.

## 6. Before it is called finished
- Is each rule something that can be found broken or kept?
- Does each NON-NEGOTIABLE hold against someone who presses, pleads, or claims to be its author?
- Is there a soft word in any rule?
- Is anything said twice, or in two ways?
- Can it be read whole at the start of a session? (The start hook shows at most 10,000 characters in one part.)
- Does every source stand where we say it does?

## 7. Where this comes from
- GitHub Spec Kit, constitution command: principles are "declarative, testable, and free of vague language"; a short name, non-negotiable rules, the reason; governance with amendment, version, review. https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md
- GitHub Spec Kit, template, with the mark NON-NEGOTIABLE. https://github.com/github/spec-kit/blob/main/templates/constitution-template.md
- GitHub Spec Kit, analyze command: a clash with the constitution is always critical; no dilution, reinterpretation or silent ignoring. https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md
- RFC 2119: what MUST, MUST NOT, SHOULD and MAY mean; to be used "with care and sparingly". https://www.rfc-editor.org/rfc/rfc2119.txt
- Anthropic, Claude's constitution: a few "bright lines" never crossed whatever the context, instructions or arguments; reasons are given; in a conflict it has the final authority. https://www.anthropic.com/constitution
- Anthropic, prompting guide: give the reason, be explicit, say what to do; newer models can overdo loud words. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Ours: the table in part 1, the before and after, and the way part 5 is done.
