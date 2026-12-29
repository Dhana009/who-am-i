# Adding a record: one form for every resource

Whatever resource comes, it goes into the same form, so that the AI knows how to read it. Resources will keep coming; the design does not change for them.

## The rule

1. **One passage is one record, with its own number.** A letter and a number (S052), or the text's own number where the whole text is held (2.47, Katha 1.1.9). A letter belongs to one kind of record only. A number once given is never given to another passage.
2. **The same lines, in the same order, in every record:**

| Line | What it holds | When there is nothing |
|---|---|---|
| Place | the text and the place in it, in Telugu, then in English in brackets | never empty |
| Question | the question that it answers, in the words people use | not written yet |
| Words | the passage itself; for a commentary under copyright or a story, where its words are to be read | not kept here |
| Meaning | the meaning; for a commentary, a teacher or a life, the sense in our words | never empty |
| Read at | the page or book where it was read; for a talk, the video and the minute | not recorded |
| Seen | original, translation, captions, or not opened | not known |
| Checked | in how many places it was compared | not known |
| Careful | where it can be misread, or what must not be hidden | nothing noted |

   Three more lines stand only where they are true, each in one fixed place: **Speaker** after Place, **Asked in the text** after Question, **Note** and **Page prints** after Meaning.
3. **What we do not have is written as not known.** It is never made up, and never left out in silence.
4. **One block.** `### `, the number, a short name; then the lines, with no blank line inside; one blank line after. So one search by number or by a word brings the whole record and nothing else.
5. **Into the index the same day.** Every record is reached from `index.md`, `upanishads-by-question.md` or `gita-by-feeling.md`, by a question.
6. **The check stands at the door.** `python3 -I tools/check_structure.py --new FILE` must end with 0 faults before a new file goes into the plugin.
7. **A new resource changes only the resources:** its record and its line in the index. Not the design, the constitution or a skill.

Lists, maps, word lists and guides (index, books, book-map, gita-words, the writing guides) are not passages. They keep their own form.

## When a new resource comes

1. **Take it in.** What it is, where from, whose. If the site's own terms forbid AI, it is not opened.
2. **Look whether it is here already.** The same place is never made a second record; add to the one that stands.
3. **Open the source and read.** The verses before and after too: who says it to whom, and whether it is the text's own view or one it states in order to refute.
4. **Compare in a second place.** A difference is written down. If the original is not found, say "translation", or "based on a talk".
5. **Write it in the one form.** The eight lines, in the same order. If it is not for someone in danger, say so in Careful.
6. **Connect it.** Into the right book's file, and the same day into the index, in the words people ask with. A large book goes into `book-map.md` too.
7. **Check.** The script must show 0 faults, and a search with that question must bring this record. If not, it does not come in.
8. **Only then into the plugin.** Design, constitution and skills stay as they are. If it needs a new question of its own, that is added to the evals. If it touches a question held back for the last test, it waits outside until that test is over.
