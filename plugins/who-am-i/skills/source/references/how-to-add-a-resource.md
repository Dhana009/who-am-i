# How to add a resource

Read this first, every time, before one resource is added or changed. Only the author adds. The scripts named here (`put_added.py`, `check_structure.py`, `rebuild_check.py`) and the folder `sources/added` are in the author's folder of the plugin, not in the installed one.

Agreed with the author on 28 December 2026: whatever resource comes, it goes into the same structure, so that the AI knows how to read it. Resources will keep coming. The design does not change for them.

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
5. **Into the index the same day.** Every record is reached from `index.md` by a question; also from `upanishads-by-question.md` or `gita-by-feeling.md` where it fits there.
6. **The check stands at the door.** `python3 -I check_structure.py` must end with 0 faults. A whole new file is tried first by itself: `check_structure.py --new FILE`.
7. **A new resource changes only the resources:** its record and its line in the index. Not the design, the constitution or a skill.

Lists, maps, word lists and guides are not passages. They keep their own form: `index.md`, `books.md`, `book-map.md`, `gita-words.md`, `rishis.md`, `knowledge-map.md`, `samsara-chakram.md`, `four-ways.md`, `taking-a-guru.md`, `finding-guide.md`, `ways.md`, the writing guides and this file.

## Which file it goes into

One record goes into one file. Its letter comes from the file.

| What it is | File | Letter |
|---|---|---|
| Veda: Samhita, Brahmana, Aranyaka; what is said of the Veda itself | vedas.md | V |
| One of the ten Upanishads, a mantra | upanishad-NAME.md | its own number |
| Any other Upanishad; a place that joins several mantras | upanishads.md | U |
| Adi Shankaracharya on one of the ten | shankara-NAME.md | the mantra's number |
| Adi Shankaracharya: Gita and Brahma Sutra bhashya, Upadesa Sahasri, the smaller works, his life | shankara.md | S |
| A verse of the Gita | gita.md, whole already | its own number |
| Which verse of the Gita answers what | gita-answers.md | G |
| Ramayana, Mahabharata, Harivamsha | epics.md | E |
| The eighteen puranas, the upapuranas, the Gitas inside them | puranas.md | P |
| Yoga Sutra, Yoga Vasishtha, Gaudapadacharya, Panchadasi, Vedantasara, other darshanas | vedanta-yoga.md | Y |
| Dharma shastra, niti, agama, tantra | dharma.md | D |
| Sanskrit stotra, kavya | stotras.md | T |
| A saint, Bhagavan Ramana Maharshi, Narada Bhakti Sutras, other acharyas, the jagadgurus of the mathas | saints.md | N |
| Telugu poets | telugu.md | L |
| Tamil, Kannada, Kashmir, inscriptions, a temple's own story | regional.md | R |
| Nayanars | nayanars.md | K |
| A teacher's recorded discourse | gurus.md | C |
| A rishi's life | rishis.md | a block, by name |

The next number: `cat *.md | grep -oE "^### P[0-9]+" | sort -V | tail -1`, in this folder, and one more than that. P089 is given already, to a record that waits outside till the last test.

**And always these too:**
- `index.md`: one row, the question in the words people use, the same day.
- `steps/`: when it answers one of the questions listed in `steps/index.md`, one line in that question's file, with its place and number; never a second file for the same question.
- `book-map.md`: only when a whole book, or a new part of one, comes.
- `books.md`: only when the book was not held here before.
- `rishis.md`: when it tells something new of a rishi, the record's number in the line **మన దగ్గర**.

## Where you write it, so that it is never lost

Never write a record straight into a file of this folder. The files here are put together by scripts; what is written only here can be lost.

1. Write it in `sources/added/DATE-name.md`, in the form above, with one line before it that says where it goes:

```
<!-- into: puranas.md | Shiva Purana | teacher, fear -->
### P0NN name
- **Place:** ...
```

   The file; the first words of the book's `## ` heading there (for a book new to that file, its whole name: `English name (తెలుగు పేరు)`); the topics of `index.md` it goes under.
2. `python3 -I put_added.py` puts it into its file, that file's Contents, `books.md` and `index.md`, all at once. To mend it later, change it in `sources/added` and run the same again.
3. A line of a list or a map that you mend goes into `sources/added/replace.jsonl` (`file`, `old`, `new`). `rishis.md`, the maps and the guides are written in the folder `hand/`; then `python3 -I make_rishis.py` for the rishis, `python3 -I make_whole.py` for the rest.
4. `python3 -I check_structure.py` must end with `faults listed 0`. It looks at `rishis.md` and `book-map.md` too, and at every record number and file name the maps and guides give.
5. `python3 -I rebuild_check.py` builds everything anew in a copy and must say `a rebuild gives the same files`. If it names a file, something was written only here: put it into `sources/added`.

## When a new resource comes

1. **Take it in.** What it is, where from, whose. If the site's own terms forbid AI, it is not opened; it comes only from the author's own hand.
2. **Look whether it is here already.** The same place is never made a second record; add to the one that stands.
3. **Open the source and read.** The verses before and after too: who says it to whom, and whether it is the text's own view or one it states in order to refute.
4. **Compare in a second place.** A difference is written down. If the original is not found, say "translation", or "based on a talk".
5. **Write it in the one form,** in `sources/added`. The eight lines, in the same order. If it is not for someone in danger, say so in Careful.
6. **Connect it.** Into the right book's file, and the same day into the index, in the words people ask with. A large book goes into `book-map.md` too.
7. **Check.** The script must show 0 faults, and a search with that question must bring this record. If not, it does not come in.
8. **Only then into the plugin.** Design, constitution and skills stay as they are. If it needs a new question of its own, that is added to the evals. If it touches a question held back for the last test, it waits outside until that test is over.

## How you know it is done

All of these, not some of them:

| What is checked | How |
|---|---|
| The place is right | opened at its source, the number read there |
| The words are right | compared with a second copy; a difference is written down |
| The meaning is right | read with the verses before and after; who says it, to whom |
| The form is right | `check_structure.py` shows 0 faults |
| It stays | `rebuild_check.py` says that a rebuild gives the same files |
| It can be found | a search with the question people ask brings this record |

The script sees only the form. That the meaning is true, only reading can show. If one line fails, it is not added yet.

## Every day, the short list

Tick each one; write the number and the date in the day's note.

1. Not here already? 2. Opened at the source? 3. Compared in a second place? 4. Eight lines, same order? 5. Written in `sources/added`, with a new number, and put in? 6. In `index.md`? 7. `check_structure.py`, 0 faults? 8. `rebuild_check.py`, the same files? 9. Asked its question, and it came?

All nine yes: done. One no: not done, and it is said so.
