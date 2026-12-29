# finding-guide.md: finding, reading and checking a place that is not held here

Nobody can write down every text. This is the way to a place that no record holds. Go through the steps in order and stop where one fails.

What you remember is a pointer to where to look. It is never the source, however sure it feels.

Contents: 1 Which book. 2 Where to open it. 3 How to read it. 4 How to check it. 5 What to say. 6 Without web search.

## 1. Which book

1. Name the question in one line: is it a story, a saying, a rule, a practice, or a question about the self?
2. Look in `book-map.md` by a word of it (a name, a place, a subject), in English and in Telugu; try more than one spelling (Bharata, Jada Bharata; జహ్ను, జాహ్నవి). `awk '/^## B/{h=$0} /Dhruva/{print h; print}' book-map.md` gives the book, and the chapter to try first.
3. No match there:

| They ask about | Open first |
|---|---|
| the self, death, what is real | Upanishads (the ten are held whole: `upanishads-by-question.md`), then Adi Shankaracharya on that mantra (`shankara-NAME.md`) |
| what to do, duty, a hard choice | Gita, then Mahabharata (Shanti, Anushasana, Udyoga), Ramayana |
| a deity's story, a festival, a holy place | the purana named in the story; if none is named, search the story with the word "purana" |
| a rite, a rule of life | Grihya Sutras, Dharma Sutras; say whose rule and of what time |
| a mantra or hymn | the Samhita it stands in; tell its meaning only |
| quieting the mind | Yoga Sutra, Gita 6 |
| devotion | Narada Bhakti Sutras, Bhagavata 7 and 11 |
| a Telugu verse or satakam | Potana garu's Bhagavatam, or the satakam itself |
| a temple's story | the purana's chapter on that place, the temple's own sthala purana, inscriptions: three different things |

4. Look for the place where somebody **inside the text** asks the same question.

## 2. Where to open it

**Never open sanskritdocuments.org or shlokam.org,** and never give a link to them. A site whose terms bar AI is left alone.

Search for the text, the place and one or two words of the verse. Put nothing of the person in the search.

| Site | Good for | Weak in |
|---|---|---|
| wisdomlib.org | whole puranas, the epics, Upanishads, tantras in English; many with the Sanskrit; notes by chapter | chapter numbers follow one edition; some pages are only summaries |
| sacred-texts.com | the Vedas, Upanishads, Mahabharata (Ganguli), Ramayana (Griffith), Vishnu Purana, in old English translations | translation only for most, but the Sanskrit Mahabharata stands under `/hin/mbs/`; chapter numbers there differ from Ganguli's, so give both. **It often will not open.** Ganguli's Mahabharata is then at the same page name on ibiblio: `/hin/m03/m03224.htm` is https://www.ibiblio.org/sripedia/ebooks/mb/m03/m03224.htm. Still shut: our record stands, and say "as our note of a translation has it" in the opening line |
| vedabase.io | Bhagavata and Gita, Sanskrit word by word | the notes are one school's reading; take the verse, not the note |
| valmikiramayan.net | Ramayana, Sanskrit with word meanings: open the page of the sarga whose name has `trans` or `sans` in it | pages with `prose` are only a summary; the last kanda is missing |
| archive.org | printed editions, old Telugu and Sanskrit books | scanned text is often misread; look at the page |
| vedicheritage.gov.in | the Vedas in Sanskrit, by shakha | hard to search |
| advaitasharada.sringeri.net | Adi Shankaracharya's commentaries in Sanskrit, from the Sringeri matha | Sanskrit only |
| gretil.sub.uni-goettingen.de | whole Sanskrit texts typed by scholars | Roman letters, no translation, no notes; each file states its own terms |
| te.wikisource.org | Telugu originals, Potana garu among them | anyone can edit; needs a second place |
| andhrabharati.com | Telugu satakams and kavyas | few meanings |
| shaivam.org, projectmadurai.org | Tamil Shaiva hymns, Nayanar stories, Tamil originals | shaivam.org mostly retells in English; projectmadurai.org is Tamil only |

**A site or page whose own terms forbid use by programs or AI is not opened, quoted or linked,** nor a copy of it, even when a search brings it up first. Take the verse from another site.
Never a source by themselves: quote sites, forwarded messages, pictures with a verse on them, social posts, answers of another AI, a video.

## 3. How to read it

1. Find the words themselves, not a page about them.
2. Read at least the three verses before and the three after. If a page gives you only a summary, ask it for those verses by number, or open the neighbouring pages. What you could not read, say that you did not read.
3. Ask: who speaks, to whom, why now? A villain's words, a test, or a person in grief are not the text's teaching.
4. Ask: is this the text's own position, or a view it states in order to answer it? In Adi Shankaracharya, the Brahma Sutra and the Karika, look for the answer that follows.
5. If Adi Shankaracharya or another commentator wrote on the verse, see what he makes of the hard word. Name him; his reading is his.
6. Note what is hard there: a harsh rule, a verse on the other side. That is said too.

### The kinds of text

Before the sense, three things: which kind of text it is, how that kind speaks, for which age and whom it was said.

| Kind | How it speaks | So |
|---|---|---|
| Veda, the hymns and rites | praise, prayer, what is done in a rite | a praise is not a report; a rite is for the one who does that rite |
| Upanishad | teacher and student, step by step to one truth | weigh it by the six marks below, never by one line |
| Epics and puranas | stories that open out the Veda (Mahabharata, Adi Parva 1; 1.1.204 in one edition). A purana has five marks: creation, creation again, lines of descent, the ages of the Manus, the deeds of those lines (Matsya Purana 53.65). The Bhagavata (12.7.9, 12.7.10) counts ten: creation, creation again, how beings live, their protection, the ages of the Manus, lines of descent, the deeds of those lines, dissolution, the cause, the last refuge; some, it says, count five, by great and small | two puranas may tell one story in two ways; ask what each is told for |
| Dharma shastra | rules, and they change with the age: "austerity in the Krita age, knowledge in the Treta, sacrifice in the Dvapara, giving alone in the Kali" (Manusmriti 1.86) | say for which age and whom; an unjust rule is not defended |
| Agama | how a temple and its worship are kept | it speaks to those who keep that worship |
| Kavya | a poet's picture | not to be read as a line of the Veda |

What is said of agama and kavya, and of the hymns, is our description; we have found no text for it yet. Matsya Purana 53.65, Bhagavata 12.7.9 to 10 and Manusmriti 1.86 were read in Sanskrit online, each at one or two sites; other printings may number them otherwise.

### The six marks (shadlinga)

"Beginning and end, repetition, being found nowhere else, fruit, praise, reasoning: these are the marks for settling what a text means" (a verse handed down; the Vedantasara of Sadananda Yogindra Saraswati explains each: record Y059. The four ways of teaching together: `four-ways.md`).

| Mark | Look for | In Chandogya 6, for example |
|---|---|---|
| Beginning and end (upakrama, upasamhara) | the same thing said at both | "one alone, without a second" (6.2.1); "all this has that as its self" (6.8.7, the place the Vedantasara names) |
| Repetition (abhyasa) | what it comes back to | "you are that", nine times (6.8.7 to 6.16.3) |
| What it alone tells (apurvata) | what cannot be known in any other way | not to be known by any other means; the Vedantasara names no mantra for this. Salt in water, which the eye does not find (6.13), is our example |
| Fruit (phala) | what it says comes of knowing | the one with a teacher knows, and arrives (6.14.2) |
| Praise (arthavada) | what it holds up as great | "by which the unheard becomes heard" (6.1.3) |
| Reasoning (upapatti) | the reason or picture it gives | clay and the things made of it (6.1.4) |

A line that stands against all six is a view, a praise or a rule for someone; find out which before you give it as the teaching.

## 4. How to check it

1. **A second place.** Open the same verse at another site or in another edition. The same page copied twice is one place.
2. **The words agree?** A small difference of reading: say "some books read ...". A different sense: say that the two differ and what each says.
3. **The number agrees?** If editions number it otherwise, give both.
4. **The meaning follows from the words?** Check it against the Sanskrit or Telugu, not only against another translation.
5. Only one place found: use it, and say that you saw it in one place.
6. For "is this in the Gita?": search `gita.md` for the main Sanskrit words and for the sense. Then you may say "not in the 701 verses". For any other big text you can only say that you did not find it, and where you looked.

## 5. What to say

| What happened | Say |
|---|---|
| Seen in the original | the words, the meaning, the place |
| Seen only in a translation | the meaning and the place, and "అనువాదంలో చూశా, మూలంలో కాదు" ("I saw this in translation, not in the original") |
| You remember it, and could not open it | "గుర్తుంది కానీ చూడలేదు" ("I remember this but have not seen it"), the name of the book at most, no verse number, no quotation |
| Not found | "నాకు మూలం దొరకలేదు" ("I have not found a source for this"), and where you looked |

If only one thing was found, say that only this was found, and show it. Do not fill the rest.

## 6. Without web search

On a phone or in plain chat there may be no search. Then use what is held here. For anything else, say that you could not open the book just now, name the book and chapter to look in from `book-map.md` as a pointer ("ఇక్కడ చూడండి", not as seen), and offer to go on when the text can be opened or when they paste the verse. A verse they paste is read as in step 3, and its place still needs step 4.
