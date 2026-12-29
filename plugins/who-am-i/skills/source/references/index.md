# Which record answers which kind of question

## How to read this file

- Looked in `steps/index.md` first? There each question people ask has one file that says where its answer is. Nothing there: here.
- Nothing fits here? Look in `upanishads-by-question.md`, 1,482 questions, each with its mantra in the ten Upanishads, and in `gita-by-question.md`, a question for every verse of the Gita.
- Then `verses-by-question.md`, 4,418 more verses, most of them from the puranas and the Ramayana; and last `teachers-by-question.md`, records based on teachers' discourses. Search these two by a word, never whole.
- Find the question by its meaning, not only its words, and look at two or three topics near it.
- Then take the whole record by its id: `awk -v RS= '/^### U006 /' upanishads.md`. The first letter of the id tells the file.
- **asked** in the last column: the same question is asked inside the text. Begin from such a place.
- For a feeling and the Gita: `gita-by-feeling.md`. For a book: `books.md`.

## The whole, in one look

Open one of these first when the question is about the whole and not about one verse.

| File | What it holds |
|---|---|
| [samsara-chakram.md](samsara-chakram.md) | The wheel of samsara and the way out: where a question stands on it, with a drawing |
| [knowledge-map.md](knowledge-map.md) | The whole knowledge, from the root to us: how many Vedas and Upanishads, the eighteen vidyas, who gave what, the guru parampara, the acharyas, what we hold and what we do not, with a drawing |
| [rishis.md](rishis.md) | The rishis and munis: who each is, what each gave, how to name them, which records hold their words |
| [four-ways.md](four-ways.md) | The four ways of teaching: what each is, its source, how it works |
| [taking-a-guru.md](taking-a-guru.md) | No guru: whom one can take as guru, how it is done, what to do until one comes. గురువు లేనప్పుడు ఎవరిని, ఎలా స్వీకరించాలి |
| [how-to-write-the-constitution.md](how-to-write-the-constitution.md) | Only for whoever changes the constitution. Never opened for a person's question |
| [how-to-add-a-resource.md](how-to-add-a-resource.md) | Only for whoever adds a text: where it goes, how, and what "done" means. Never opened for a person's question |
| [book-map.md](book-map.md) | which chapter of which book to open |

## Subjects without a record of their own yet

Told from the place named, and only what stands there. No prediction and no remedy is given. For someone who is afraid of one of these, first the fear, then the text: the Source skill, part 4, the row on a thing feared or trusted.

| Asked in these words | What is there | Open |
|---|---|---|
| horoscope, astrology, jyotisha, planets, birth chart, lucky day (muhurta); జాతకం, జ్యోతిషం, గ్రహాలు, ముహూర్తం | jyotisha as a limb of the Veda, for the time of a rite; the later books on horoscopes | `knowledge-map.md`, part 3 (search `జ్యోతిషం`); the word in the Veda's own list: Mundaka 1.1.5, Chandogya 7.1.2 |
| is it the planets, or fate, that brings my sorrow; గ్రహాల వల్లేనా, నా రాతేనా | neither people, gods nor planets, the mind (the mendicant in the Bhagavata); fate and free will | P026, N039 |
| vastu, the direction of a house, building a house or temple; వాస్తు, ఇల్లు కట్టడం, దిక్కులు | sthapatya, the art of building; which books | `knowledge-map.md`, part 3 (search `వాస్తు`); Matsya Purana 252 to 270 in `book-map.md`, B17. Its verses are not held yet: open the chapter before quoting |

## Which letter is which file

| Letter | File | What it holds |
|---|---|---|
| V | [vedas.md](vedas.md) | Four Vedas: Samhitas, Brahmanas, Aranyakas; what is said about the Veda itself |
| U | [upanishads.md](upanishads.md) | Upanishads, great and small |
| S | [shankara.md](shankara.md) | Adi Shankaracharya: commentaries, Upadesa Sahasri, Tattvabodha, Atmabodha, Vivekachudamani, Bhaja Govindam, Aparokshanubhuti; lives of Adi Shankaracharya |
| Y | [vedanta-yoga.md](vedanta-yoga.md) | Gaudapadacharya, Panchadasi, Ashtavakra Gita, Avadhuta Gita, Yoga Vasishtha, Yoga Sutra, Brahma Sutra, other darshanas |
| E | [epics.md](epics.md) | Ramayana and Mahabharata, with the Gitas inside the Mahabharata other than the Bhagavad Gita |
| P | [puranas.md](puranas.md) | Puranas, upapuranas, Bhagavata, and the Gitas inside them |
| D | [dharma.md](dharma.md) | Dharma shastras, niti, agamas and tantras |
| T | [stotras.md](stotras.md) | Sanskrit stotras and kavyas |
| L | [telugu.md](telugu.md) | Telugu poets: Potana garu, Yogi Vemana, Annamayya, Dhurjati, the temple satakams |
| N | [saints.md](saints.md) | Narada Bhakti Sutras, Bhagavan Ramana Maharshi, other acharyas, saints of other languages, modern teachers |
| R | [regional.md](regional.md) | Shiva in Tamil, Kannada, Kashmir, inscriptions, temples, sthala puranas |
| G | [gita-answers.md](gita-answers.md) | Which verses of the Gita answer which question, with what to be careful of |
| a number such as 2.47 | [gita.md](gita.md) | the Bhagavad Gita |
| K | [nayanars.md](nayanars.md) | lives of the devotees of Shiva |
| C | [gurus.md](gurus.md) | records based on teachers' discourses |
| B | [book-map.md](book-map.md) | which book to open |

## Contents: the topics

| Topic | What it covers | Records |
|---|---|---|
| safe | the body in danger, being hurt, stopping medicine | 6 |
| gods | God, the deities, images, worship | 94 |
| veda | the Veda, Sanatana Dharma, caste and women, yajna | 66 |
| books | what a book is about; books that differ; sayings not in the Gita | 14 |
| self | who am I, maya, the world, freedom, ego | 68 |
| path-order | Tattvabodha in its own order, for teaching step by step | 33 |
| path | which path, no guru, no time, family, japa | 21 |
| teacher | guru, study, learning | 42 |
| bhakti | devotion, surrender | 22 |
| mind | a wandering mind, practice, meditation | 16 |
| watch | the seer and the seen, for one who practises | 21 |
| fear | fear, worry | 10 |
| hurt | fear of results, guilt, anger, pride, half-held verses | 18 |
| anger | anger, insult, enemies, jealousy | 13 |
| sorrow | suffering, happiness | 20 |
| death | death, birth again | 12 |
| fate | karma, fate, effort | 7 |
| desire | desire, money, detachment | 18 |
| conduct | duty, family, speech, food, how to live | 27 |
| living | other questions of living | 34 |
| stotra | stotras, temples, satakams | 42 |
| shiva | Shiva in every text | 355 |
| gurus | the gurus on a verse | 5 |
| lives | the devotees of Shiva: who they were, what happened | 73 |

## safe: the body in danger, being hurt, stopping medicine

| Record | Question | Place |  |
|---|---|---|---|
| U077 | the body; I am not the body so why care for it; stopped medicine; fasting too much | స్కంద ఉపనిషత్తు 10 |  |
| G043 | someone at home beats me; is it my karma to bear it | గీత 16.2 |  |
| E019 | someone at home beats me; is it my karma to bear it; a woman who asked, is this dharma | మహాభారతం, సభా పర్వం 66, వన పర్వం 12 | asked |
| G024 | keeping oneself safe; lifting oneself up | గీత 6.5 |  |
| G017 | caring for the body is a duty; giving up what one must do | గీత 3.8, 18.7 |  |
| Y055 | should I end this body to be free; is the body the problem; is hurting the body renunciation | యోగ వాసిష్ఠం, నిర్వాణ ప్రకరణం |  |

## gods: God, the deities, images, worship

| Record | Question | Place |  |
|---|---|---|---|
| U013 | one God, so many gods | బృహదారణ్యక ఉపనిషత్తు 3.9.1-9 | asked |
| V041 | one God, so many gods; puranas differ | ఋగ్వేదం 1.164.46 |  |
| P073 | 33 crore gods | స్కంద పురాణం 6.142.26 |  |
| U038 | is there a God at all; is God a made-up story | కేనోపనిషత్తు 1.6, కొన్ని పుస్తకాల్లో 1.5 |  |
| S053 | is there a God at all; do I exist | బ్రహ్మసూత్ర భాష్యం 1.1.1, ఆది శంకరాచార్యులు గారు |  |
| T007 | who are the parents of Shiva; when was he born | కుమారసంభవం 5.72, 5.81, మహాకవి కాళిదాసు గారు | asked |
| U074 | who are the parents of Shiva; is God born | శ్వేతాశ్వతర ఉపనిషత్తు 6.9 |  |
| P082 | Rudra was born from Brahma | విష్ణు పురాణం 1.8 |  |
| U003 | which Rudra is born and which is the cause | అథర్వశిఖ ఉపనిషత్తు, చివరి భాగం | asked |
| U004 | who is Shiva | అథర్వశిర ఉపనిషత్తు, మొదటి భాగం | asked |
| P053 | what does Shiva do | శివ పురాణం 1.10.2 |  |
| U073 | how to see God; where to look for him | శ్వేతాశ్వతర ఉపనిషత్తు 4.20 |  |
| U076 | is Shiva greater or Vishnu | స్కంద ఉపనిషత్తు 8, 9 |  |
| U028 | how is God in a stone; idol, image, temple | ఈశావాస్య ఉపనిషత్తు 1 |  |
| D046 | why this one stone, if he is everywhere | కులార్ణవ తంత్రం, 6వ ఉల్లాసం |  |
| U043 | installing a linga; is worship of images in the Veda | మహానారాయణ ఉపనిషత్తు 16, తైత్తిరీయ ఆరణ్యకం 10 |  |
| P054 | svayambhu; who installed the image | శివ పురాణం 1.18.33, 37, 39-41 |  |
| S057 | how is God in a stone; and in me | బ్రహ్మసూత్ర భాష్యం 1.2.7, 1.2.14, 1.3.14, ఆది శంకరాచార్యులు గారు |  |
| P085 | why images, if there is one God | విష్ణుధర్మం 2.71-73 | asked |
| U059 | why images; God has no body | రామ పూర్వ తాపనీయ ఉపనిషత్తు 1.7 |  |
| P006 | until when should one worship the image | భాగవతం 3.29.25 |  |
| V044 | why naivedya; does God need food | ఋగ్వేదం 3.28.4 |  |
| P009 | why naivedya; does God need food | భాగవతం 7.9.11 |  |
| G033 | why naivedya; what should I offer; small old temple | గీత 9.26 |  |
| V058 | why naivedya; eating alone; sharing food | ఋగ్వేదం 10.117.6; గీత 3.13 |  |
| S113 | people talk big about god but do not live it; I talk about Vedanta but nothing changes in me | అపరోక్షానుభూతి 133 |  |
| S074 | where did my life go; I will turn to God when I am old; am I wasting my youth | భజ గోవిందం 7 |  |
| Y039 | is devotion to God a way in yoga; I cannot control my mind, can I just surrender | పతంజలి యోగ సూత్రాలు 1.23 |  |
| N021 | is asking God for things devotion; what is bhakti not | నారద భక్తి సూత్రాలు 7 |  |
| N027 | should I leave the world for God; what about my worldly losses; must I give up my job to be devoted | నారద భక్తి సూత్రాలు 61, 62 |  |
| N030 | should I argue about God; people argue with me about my faith | నారద భక్తి సూత్రాలు 74 |  |
| N044 | is serving people a worship; how can I worship outside a temple | ఉపదేశ సారం 5 |  |
| N049 | how does the ego end by thinking of God; prayer to remove ego | అరుణాచల అక్షరమణమాల 1 |  |
| L069 | who is God; where did this world come from; whom should I pray to | పోతన భాగవతం 8-73 |  |
| L070 | does God really exist; I pray but nobody answers; I doubt God | పోతన భాగవతం 8-86 |  |
| L072 | does God hear when I cry; will God come for someone like me | పోతన భాగవతం 8-95 |  |
| L068 | where is God; is God only in the temple; how can I find God | పోతన భాగవతం 7-275 | asked |
| L098 | I hide my wrongs from others; does God know what I do inside | వేమన పద్యం, అంతరంగము నందు |  |
| L006 | are all people equal before God; does caste or wealth matter; is God one | అన్నమయ్య కీర్తన, తందనాన ఆహి, బ్రహ్మమొకటే, సంపుటం 2, 385 |  |
| L007 | why do people see God in different forms; which form of God is right | అన్నమయ్య కీర్తన, ఎంత మాత్రమున |  |
| L008 | is life just a drama; what is real between birth and death; what is liberation | అన్నమయ్య కీర్తన, నానాటి బతుకు నాటకము |  |
| L019 | I know everything is temporary, still why do I cling; why do I forget God | శ్రీకాళహస్తీశ్వర శతకం 3 |  |
| L020 | family and money bind me, how can I think of God; my mind is full of attachment | శ్రీకాళహస్తీశ్వర శతకం 9 |  |
| L021 | I worship but troubles still come; why do devotees suffer | శ్రీకాళహస్తీశ్వర శతకం 12 |  |
| L089 | does wealth give happiness or nearness to God; what is worth asking for | త్యాగరాజ కీర్తన, నిధి చాల సుఖమా |  |
| E035 | can Krishna repeat the Gita; was Krishna upset when Arjuna forgot | అనుగీత, మహాభారతం అశ్వమేధిక పర్వం 16.10 నుంచి 12 | asked |
| P050 | did even Rama grieve; how was Rama consoled when he lost Sita | శివ గీత 2.5 | asked |
| E007 | what is the rope and snake example; how does the world appear in God | రామ గీత 37, అధ్యాత్మ రామాయణం ఉత్తరకాండ 5వ సర్గ | asked |
| E051 | will God accept me if I come only once; I have done wrong, can I still take refuge | వాల్మీకి రామాయణం యుద్ధకాండ 18.33 | asked |
| E054 | who is Rama in one line; what does Rama stand for | వాల్మీకి రామాయణం అరణ్యకాండ 37.13 | asked |
| T038 | are all paths leading to the same God; which path is right for me | శివమహిమ్న స్తోత్రం 7 |  |
| T040 | can we ever describe God fully; why is God beyond words | శివమహిమ్న స్తోత్రం 32 |  |
| T046 | what is the greatest dharma of all; why chant Vishnu Sahasranama | విష్ణు సహస్రనామం ముందు భాగం 14 | asked |
| T044 | will chanting cure my illness; what does the phala of Vishnu Sahasranama promise | విష్ణు సహస్రనామం ఫలశ్రుతి 8 | asked |
| T036 | why do we need Shakti along with Shiva; what does Soundarya Lahari begin with | సౌందర్య లహరి 1 |  |
| T037 | can my daily work be worship; how to make ordinary life a prayer | సౌందర్య లహరి 27 |  |
| T041 | what flower does Shiva want; I go to many places for puja but miss something | శివానంద లహరి 9 |  |
| T003 | who wrote Hanuman Chalisa; in which language is it; how does it begin | హనుమాన్ చాలీసా మొదటి దోహా, చివరి చౌపాయి |  |
| N051 | who is Brahman according to Ramanujacharya; is God without qualities; what is meditation for Ramanujacharya; is remembering God the same as bhakti | శ్రీ భాష్యం 1.1.1, రామానుజాచార్యులు గారు |  |
| N053 | if God is one, why are there so many beings; how does Ramanujacharya explain oneness | వేదార్థ సంగ్రహం 117వ భాగం, రామానుజాచార్యులు గారు |  |
| N072 | I have given everything to God but still worry; how to stop worrying | నవరత్నం 1, వల్లభాచార్యులు |  |
| N007 | what should I ask God for; can I love God without wanting anything | శిక్షాష్టకం 4, చైతన్య మహాప్రభువు గారు |  |
| N063 | is God love; what does anbe sivam mean and where is it said | తిరుమందిరం 270 |  |
| N064 | how did Manikkavachakar pray; does God ever leave my heart | తిరువాచకం, శివపురాణం 1, 2 పాదాలు |  |
| N065 | can I worship by my own effort or only by God's grace | తిరువాచకం, శివపురాణం 18వ పాదం |  |
| N003 | what is inner and outer purity; what simple rules please God | బసవణ్ణ వచనం 150, కళబేడ కొలబేడ |  |
| N001 | what happens when the mind is fully in God; total absorption | అక్క మహాదేవి వచనం, ఎన్న మన ప్రాణ భావ |  |
| N010 | where should I look for God; is God in the temple or somewhere else | కబీర్ పాటలు 1, మో కో కహాఁ |  |
| N069 | does God look at caste or status; what relation does God accept; what is the first kind of bhakti | రామచరితమానస్ అరణ్యకాండ, దోహా 35 ముందు | asked |
| N016 | what does Mirabai's love for Krishna say; who is my own in this world | మీరాబాయి పదం, గిరిధర గోపాల్ |  |
| N068 | what is it like to become one with God according to Tukaram | తుకారాం అభంగం 2482 |  |
| N067 | does God know my needs; will God take care of me | తుకారాం పాట 69, మాక్నికల్ అనువాదం |  |
| N058 | can God be reached through many paths; are all religions true according to Sri Ramakrishna Paramahamsa | శ్రీ రామకృష్ణ కథామృతం, మార్చి 1882, దక్షిణేశ్వరం |  |
| N056 | will every sincere person reach God; does the path matter or sincerity | శ్రీ రామకృష్ణ కథామృతం 2వ సంపుటి, 11 మార్చి 1883 | asked |
| L023 | I have no education, can I reach God; is learning needed for devotion; who can worship Shiva | శ్రీకాళహస్తీశ్వర శతకం 13 |  |
| L044 | who will take care of me; I worry about livelihood; does God look after every living thing | నరసింహ శతకం 44 |  |
| L047 | does God come when we cry out in danger; what is the story of the bees of Simhachalam | సింహాద్రి నారసింహ శతకం, కారుణ్య దృష్టిచే |  |
| L004 | where was God when bad things happened; is God only in the temple; is God really in this temple | ఆంధ్రనాయక శతకం 9 |  |
| L081 | what flowers does God want; what is real worship; is truth and kindness a puja | సర్వేశ్వర శతకం 95 |  |
| L034 | what does saying God's name do; is a small prayer enough | కృష్ణ శతకం 4 |  |
| L110 | I have many faults, will God still take me; how to admit my mistakes before God | ఒంటిమిట్ట రఘువీర శతకం 17 |  |
| L037 | I am ill or poor and cannot do pujas or pilgrimages; is remembering God once enough | కుక్కుటేశ్వర శతకం 68 |  |
| L107 | if God is one why so many forms; are all of us one | విశ్వనాథ శతకం 9 |  |
| L108 | I cannot afford a costly puja; what does Shiva really want | విశ్వనాథ శతకం 88 |  |
| L057 | how did Potana garu come to write the Bhagavatam; where was he when Rama appeared; was it Ganga or Godavari | పోతన భాగవతం 1-15 |  |
| L058 | who asked Potana garu to write the Bhagavatam in Telugu; did Rama really appear to Potana garu | పోతన భాగవతం 1-16, 1-17 | asked |
| L076 | I am poor, what can I offer God; does God want costly gifts | పోతన భాగవతం 10 ఉత్తరభాగం 1010 | asked |
| L062 | how can one God be in everybody; is God one or many | పోతన భాగవతం 1-226 |  |
| L051 | Telugu work on Basaveswara and Shiva's devotees; who wrote it; stories of innocent devotees | బసవ పురాణం |  |
| L002 | Telugu work on Srirangam, Goda Devi (Andal) and Ranganatha; who wrote it; who asked Krishnadevaraya to write | ఆముక్తమాల్యద |  |
| V080 | Is the name Shasta in the Veda; who is the ruler within all people; శాస్తా పేరు వేదంలో ఉందా? అయ్యప్ప స్వామి వేదంలో ఉన్నారా? | తైత్తిరీయ ఆరణ్యకం (కృష్ణ యజుర్వేదం), మూడో ప్రశ్న, పదకొండో అనువాకం |  |
| P096 | How was Mahashasta (Ayyappa Swami, Hariharaputra) born of Shiva and Mohini; did Mohini bear a child? అయ్యప్ప స్వామి పుట్టుక, మగవాడికి మగవాడికి ఎలా? | బ్రహ్మాండపురాణం, లలితోపాఖ్యానం, 10వ అధ్యాయం, 69 నుంచి 77 శ్లోకాలు; పుట్టుక 75 |  |
| P097 | Where does a purana call Shasta the son of Hari and Hara (Hariharaputra)? హరిహరపుత్రుడు అన్న పేరు ఎక్కడ ఉంది? | స్కాందపురాణం, శంకర సంహిత, శివరహస్య ఖండం, అసుర కాండం, 13వ అధ్యాయం, 12 నుంచి 20 |  |
| P094 | How did Yashoda Devi protect the child Krishna after Putana; is there a mother's prayer to guard a small child from harm? చిన్నపిల్లలకి రక్ష | భాగవతం, పదో స్కంధం, 6వ అధ్యాయం, 19 నుంచి 29 శ్లోకాలు |  |

## veda: the Veda, Sanatana Dharma, caste and women, yajna

| Record | Question | Place |  |
|---|---|---|---|
| E023 | is Sanatana Dharma a religion; who founded it | మహాభారతం, శాంతి పర్వం 156.4, 156.21 |  |
| G041 | is Sanatana Dharma a religion; who founded it | గీత 14.27, 4.11 |  |
| U078 | how should one live; truth, mother, father | తైత్తిరీయ ఉపనిషత్తు 1.11 |  |
| V055 | who wrote the Veda; the rishis themselves say they made it | ఋగ్వేదం 10.39.14, 7.22.9 |  |
| G019 | were animals killed in yajna; ahimsa | గీత 4.33, 9.26, 16.2 |  |
| D047 | aeroplanes, atom bombs, science in the Veda | వైమానిక శాస్త్రం మీద IISc బెంగళూరు వ్యాసం, 1974 |  |
| U010 | who wrote the Veda; the rishis' names stand on the mantras | బృహదారణ్యక ఉపనిషత్తు 2.4.10 |  |
| S115 | who wrote the Veda; the rishis' names stand on the mantras; why believe the Veda; proof; every religion says its own book is true; why yours | బృహదారణ్యక 2.4.10, శంకర భాష్యం |  |
| S055 | who wrote the Veda; the rishis' names stand on the mantras | బ్రహ్మ సూత్రం 1.1.3 |  |
| S059 | who wrote the Veda; the rishis' names stand on the mantras; the Veda has no beginning; history says 3500 years; how old | బ్రహ్మ సూత్రం 1.3.29 |  |
| S060 | who wrote the Veda; the rishis' names stand on the mantras | బ్రహ్మ సూత్రం 1.3.30, శంకర భాష్యం |  |
| U075 | who wrote the Veda; the rishis' names stand on the mantras | శ్వేతాశ్వతర ఉపనిషత్తు 6.18 |  |
| V036 | who wrote the Veda; the rishis' names stand on the mantras | యాస్కుడి నిరుక్తం 1.20 |  |
| V056 | who wrote the Veda; the rishis' names stand on the mantras | ఋగ్వేదం 10.90.9, పురుష సూక్తం |  |
| P002 | who wrote the Veda; the rishis' names stand on the mantras | భాగవతం 1.4.19 |  |
| V031 | who wrote the Veda; the rishis' names stand on the mantras; the Veda has no beginning; history says 3500 years; how old | మీమాంసా సూత్రం 1.1.27, 28 |  |
| V032 | who wrote the Veda; the rishis' names stand on the mantras; the Veda has no beginning; history says 3500 years; how old | మీమాంసా సూత్రం 1.1.29 నుంచి 31 |  |
| Y024 | who wrote the Veda; the rishis' names stand on the mantras; why believe the Veda; proof; aeroplanes, atom bombs, science in the Veda | న్యాయ సూత్రం 2.1.68, వాత్స్యాయన భాష్యం |  |
| S058 | the Veda has no beginning; history says 3500 years; how old | బ్రహ్మ సూత్రం 1.3.28, శంకర భాష్యం |  |
| V028 | the Veda has no beginning; history says 3500 years; how old | పతంజలి మహాభాష్యం, పస్పశాహ్నికం |  |
| V029 | why believe the Veda; proof | జైమిని మీమాంసా సూత్రం 1.1.5 |  |
| V030 | why believe the Veda; proof | శబర భాష్యం, మీమాంసా సూత్రం 1.1.5, 1.1.2 |  |
| Y021 | why believe the Veda; proof; every religion says its own book is true; why yours | న్యాయ సూత్రం 1.1.7, వాత్స్యాయన భాష్యం |  |
| S065 | why believe the Veda; proof | బ్రహ్మ సూత్రం 2.1.1, శంకర భాష్యం |  |
| S054 | why believe the Veda; proof; every religion says its own book is true; why yours | బ్రహ్మ సూత్రం 1.1.2, శంకర భాష్యం |  |
| G003 | why believe the Veda; proof | గీత 2.18, శంకర భాష్యం |  |
| S056 | why believe the Veda; proof | బ్రహ్మ సూత్రం 1.1.4, భాష్యం చివరి శ్లోకం |  |
| S070 | why believe the Veda; proof; did Krishna belittle the Veda in the Gita; every religion says its own book is true; why yours | బ్రహ్మ సూత్రం 4.1.3, శంకర భాష్యం |  |
| S114 | why believe the Veda; proof; aeroplanes, atom bombs, science in the Veda | బృహదారణ్యక, శంకర భాష్యం మొదలు |  |
| G048 | why believe the Veda; proof; aeroplanes, atom bombs, science in the Veda | గీత 18.66, శంకర భాష్యం |  |
| Y022 | rites do not give the result; creation stories contradict | న్యాయ సూత్రం 2.1.57 |  |
| Y023 | rites do not give the result; creation stories contradict | న్యాయ సూత్రం 2.1.58 నుంచి 60 |  |
| S064 | rites do not give the result; creation stories contradict; aeroplanes, atom bombs, science in the Veda | బ్రహ్మ సూత్రం 1.4.14, శంకర భాష్యం |  |
| Y019 | rites do not give the result; creation stories contradict | గౌడపాద కారిక 3.15 |  |
| V034 | rites do not give the result; creation stories contradict | మీమాంసా సూత్రం 1.2.1, 1.2.7, 1.2.10 |  |
| V033 | rites do not give the result; creation stories contradict | శబర భాష్యం, మీమాంసా సూత్రం 1.1.32 |  |
| S061 | rites do not give the result; creation stories contradict; aeroplanes, atom bombs, science in the Veda | బ్రహ్మ సూత్రం 1.3.33, శంకర భాష్యం |  |
| D001 | caste, shudra, women and the Veda; lead in the ear | గౌతమ ధర్మసూత్రం 12.4 నుంచి 6 |  |
| S062 | caste, shudra, women and the Veda; lead in the ear | బ్రహ్మ సూత్రం 1.3.34, శంకర భాష్యం |  |
| S063 | caste, shudra, women and the Veda; lead in the ear; caste, shudra, women and the Veda; lead in the ear | బ్రహ్మ సూత్రం 1.3.38, శంకర భాష్యం |  |
| S116 | caste, shudra, women and the Veda; lead in the ear | బృహదారణ్యక 6.4.17, శంకర భాష్యంతో |  |
| U016 | caste, shudra, women and the Veda; lead in the ear | బృహదారణ్యక 4.5.1 |  |
| V057 | caste, shudra, women and the Veda; lead in the ear | ఋగ్వేదం 10.90.12, పురుష సూక్తం |  |
| V001 | caste, shudra, women and the Veda; lead in the ear | ఐతరేయ బ్రాహ్మణం 2.19 |  |
| V070 | caste, shudra, women and the Veda; lead in the ear | శుక్ల యజుర్వేదం 26.2 |  |
| V035 | caste, shudra, women and the Veda; lead in the ear | మీమాంసా సూత్రం 1.3.3 |  |
| G021 | caste, shudra, women and the Veda; lead in the ear; every religion says its own book is true; why yours | గీత 5.18 |  |
| S069 | were animals killed in yajna; ahimsa | బ్రహ్మ సూత్రం 3.1.25, శంకర భాష్యం |  |
| E012 | were animals killed in yajna; ahimsa | మహాభారతం, శాంతి పర్వం 12.257.9 |  |
| V063 | were animals killed in yajna; ahimsa | శతపథ బ్రాహ్మణం 3.1.2.21 |  |
| Y033 | were animals killed in yajna; ahimsa | చార్వాకుల శ్లోకం |  |
| U052 | were animals killed in yajna; ahimsa; did Krishna belittle the Veda in the Gita | ముండక ఉపనిషత్తు 1.2.7 |  |
| G008 | did Krishna belittle the Veda in the Gita | గీత 2.42 |  |
| G009 | did Krishna belittle the Veda in the Gita | గీత 2.42, శంకర భాష్యం |  |
| G010 | did Krishna belittle the Veda in the Gita | గీత 2.45 |  |
| G011 | did Krishna belittle the Veda in the Gita | గీత 2.46 |  |
| G012 | did Krishna belittle the Veda in the Gita | గీత 2.46, శంకర భాష్యం |  |
| G042 | did Krishna belittle the Veda in the Gita | గీత 15.15 |  |
| G051 | did Krishna belittle the Veda in the Gita | గీతా భాష్యం, ఆది శంకరాచార్యుల ఉపోద్ఘాతం |  |
| U051 | did Krishna belittle the Veda in the Gita | ముండక ఉపనిషత్తు 1.1.4, 5 |  |
| S066 | every religion says its own book is true; why yours | బ్రహ్మ సూత్రం 2.1.11, శంకర భాష్యం |  |
| Y020 | every religion says its own book is true; why yours; whose belief is right; how do I deal with people who argue about God and philosophy; should I quarrel with other views | గౌడపాద కారిక 3.17 |  |
| S068 | every religion says its own book is true; why yours | బ్రహ్మ సూత్రం 2.2.32, శంకర భాష్యం |  |
| V079 | Is the evil eye (drishti, nazar) spoken of in the Veda; is there a prayer for protection from it and from bad dreams? దిష్టి వేదంలో ఉందా? | అథర్వవేదం (శౌనక శాఖ), నాలుగో కాండ, తొమ్మిదో సూక్తం, ఆరో మంత్రం |  |
| V125 | Does the Veda praise the fee given to priests?; Did priests make up the Veda for their living?; పురోహితుల పొట్ట కోసం అల్లిందా ఈ వేదం?; దక్షిణ గురించి వేదం ఏం చెప్తుంది? | ఋగ్వేదం 10.107.2, 10.107.8 |  |
| V126 | Why is Rahu kalam avoided; what does Rahu do to the mind? What did Svarbhanu (Rahu) do to the sun in the Veda? రాహు కాలంలో కొత్త పని ఎందుకు మొదలుపెట్టరు? గ్రహణం వేదంలో ఉందా? | ఋగ్వేదం, ఐదో మండలం, 40వ సూక్తం, 5, 6 మంత్రాలు; అత్రి మహర్షి |  |

## books: what a book is about; books that differ; sayings not in the Gita

| Record | Question | Place |  |
|---|---|---|---|
| P065 | puranas contradict each other; which one is true | శివ పురాణం, కోటి రుద్ర సంహిత 27.23-24 | asked |
| E009 | what are the puranas for | మహాభారతం, ఆది పర్వం 1 |  |
| P003 | why was the Bhagavata written; discontent after achieving everything; empty | భాగవతం 1.4.26-31, 1.5.5, 1.5.8-9 | asked |
| P005 | what should a dying person do; where to start the Bhagavata | భాగవతం 1.19.37-38, 2.1.14, జవాబు 2.1 | asked |
| P016 | what is the Bhagavata about | భాగవతం 12.13.4-9, 12.13.12, 2.10.1 |  |
| P055 | how was Kartikeya, Murugan, Subrahmanya born; six faces | శివ పురాణం, రుద్ర సంహిత, కుమార ఖండం 2, 3 |  |
| E028 | how was Kartikeya, Murugan, Subrahmanya born; six faces | మహాభారతం, వన పర్వం 224, 228, శల్య పర్వం 44 |  |
| E053 | how was Kartikeya, Murugan, Subrahmanya born | రామాయణం, బాల కాండ 36, 37 |  |
| G050 | not in the Gita; Gita saaram; whatever happened was good | గీత, 701 శ్లోకాలు వెతికాం |  |
| U024 | misheard teaching; check what you were told | ఛాందోగ్య ఉపనిషత్తు 8.8, 8.9 | asked |
| P086 | How do I remember the names of the eighteen puranas; is there one verse that holds them all? | దేవీ భాగవతం, మొదటి స్కంధం, 3వ అధ్యాయం, 2వ శ్లోకం |  |
| P087 | Which are the 108 holy places of the Goddess; how did the Shakti pithas come to be? | దేవీ భాగవతం, ఏడో స్కంధం, 30వ అధ్యాయం, 55 నుంచి 84 శ్లోకాలు |  |
| P088 | How did rudraksha come from Shiva's tears; may women and everyone wear rudraksha? | శివ పురాణం, విద్యేశ్వర సంహిత, 25వ అధ్యాయం, 5 నుంచి 8, 47 శ్లోకాలు |  |
| Y059 | how do I know what a text is really saying; shadlinga, the six marks; may I pull out one line | వేదాంతసారం, సదానంద యోగీంద్ర సరస్వతి గారు, 30వ ఖండిక |  |

## self: who am I, maya, the world, freedom, ego

| Record | Question | Place |  |
|---|---|---|---|
| U014 | who am I | బృహదారణ్యక ఉపనిషత్తు 4.3.2-7 | asked |
| N048 | who am I; to whom does this thought come | నేనెవరు?, భగవాన్ రమణ మహర్షి గారు, ప్రశ్నలు 1, 2, 11 | asked |
| G036 | who am I; the body is a field | గీత 13.2, 13.3 |  |
| Y043 | what is ahankara, ego; is it pride | యోగ సూత్రం 2.6; అధ్యాస భాష్యం, ఆది శంకరాచార్యులు గారు; గీత 3.27 |  |
| U040 | what is ahankara, ego; we did it | కేనోపనిషత్తు 3, 4 ఖండాలు |  |
| S067 | is the world unreal; what is maya, mithya | బ్రహ్మసూత్ర భాష్యం 2.2.28, 2.2.29, ఆది శంకరాచార్యులు గారు |  |
| U019 | is the world unreal; what is maya, mithya | ఛాందోగ్య ఉపనిషత్తు 6.1.2-4 | asked |
| U035 | what happens after death | కఠోపనిషత్తు 1.1.20, 2.2.7 | asked |
| U015 | what happens after death; what goes along | బృహదారణ్యకం 4.4.2-6; గీత 15.8 |  |
| E010 | is everything karma, fate; free will | మహాభారతం, అనుశాసన పర్వం 6 | asked |
| Y045 | is everything karma; how karma works | యోగ సూత్రం 2.12-14, 4.8-9; గీత 3.34, 6.32 |  |
| U022 | I understood everything but no experience | ఛాందోగ్య ఉపనిషత్తు 7.1.3 | asked |
| U009 | I understood everything but no experience; steps | బృహదారణ్యకం 2.4.5; యోగ సూత్రం 1.14; బ్రహ్మసూత్రం 4.1.1 | asked |
| U012 | what changes after knowing who I am; how does the wise one live | బృహదారణ్యకం 3.5.1; భాగవతం 11.10.36 | asked |
| T012 | what changes after knowing who I am; how to live | నిర్వాణ షట్కం 1; గీత 14.22-23, 2.71, 5.10, 3.20 | asked |
| U079 | the root question; the teacher asked which layer next | తైత్తిరీయ ఉపనిషత్తు 3 | asked |
| S095 | is knowledge really needed; can I be free just by good works; what is the direct way to moksha | ఆత్మబోధ 2 |  |
| S096 | is life a dream; why does everything feel so real; why so much love and hate | ఆత్మబోధ 6 |  |
| S097 | am I the doer; I feel I am always running; why do I feel I am doing everything | ఆత్మబోధ 19 |  |
| S098 | am I the doer; why do I think I did this; my mind is shaking so am I shaking | ఆత్మబోధ 22 |  |
| S101 | how do I find myself; where do I search for god or peace; is liberation something new I must get | ఆత్మబోధ 44 |  |
| S086 | what is bondage; how did I get stuck; how do I get out; what is me and what is not me | వివేకచూడామణి 49 | asked |
| S088 | why must I see it myself; is it enough that a learned person knows; can someone explain god to me | వివేకచూడామణి 54 |  |
| S090 | is repeating I am Brahman enough; does just saying the words help; how do I make it real | వివేకచూడామణి 62 |  |
| S091 | I spend all my time on my body and looks; can I seek truth while pampering the body | వివేకచూడామణి 84 |  |
| S092 | what is bondage; why do I suffer; why do I think I am this body | వివేకచూడామణి 137 | asked |
| S094 | my ego comes in the way; why is ego so dangerous; can I be free and keep my pride | వివేకచూడామణి 299 |  |
| S108 | how firm should this knowledge be; when does one become free; I understand but do not feel it | ఉపదేశసాహస్రి పద్యం 4.5 |  |
| S110 | who am I; how did this world come; what should I ask myself | అపరోక్షానుభూతి 12 |  |
| S111 | am I this body; what is ignorance | అపరోక్షానుభూతి 17 |  |
| S075 | who is really mine; who are my wife and children to me; why am I so attached to family | భజ గోవిందం 8 |  |
| S080 | who am I; where did I come from; is this life a dream | భజ గోవిందం 23 |  |
| Y030 | what is the witness; who sees my thoughts; what remains when the mind is quiet | పంచదశి 10.11, నాటకదీపం |  |
| Y001 | how do I get knowledge; how will I be free; how do I get detachment | అష్టావక్ర గీత 1.1 | asked |
| Y002 | what should I do first if I want freedom; which qualities should I grow; how should I see pleasures | అష్టావక్ర గీత 1.2 | asked |
| Y004 | what exactly is my bondage; why do I feel tied; who is the one who sees | అష్టావక్ర గీత 1.7 | asked |
| Y005 | I feel I am doing everything; how to drop the feeling "I am the doer"; why does "I did it" hurt | అష్టావక్ర గీత 1.8 | asked |
| Y008 | what is bondage and what is freedom; why does my mind keep wanting and grieving; how do I know I am free | అష్టావక్ర గీత 8.1 నుంచి 8.2 |  |
| Y009 | can a wise person do anything, good or bad; if I am not the doer can I do as I like | అష్టావక్ర గీత 18.49 |  |
| Y053 | how can I live in the world and not be bound by it; can a working person be free | యోగ వాసిష్ఠం, వైరాగ్య ప్రకరణం, సర్గ 30, శ్లోకం 17 | asked |
| N031 | who am I; if I am not the body or the mind then what am I | నాన్ యార్ | asked |
| N034 | I carry all my worries myself; how do I surrender to God | నాన్ యార్ | asked |
| N047 | where does the ego come from; how does the ego go | ఉపదేశ సారం 19, 20 |  |
| N041 | how do I look within; how deep should I search for myself | ఉళ్ళదు నార్పదు 28 |  |
| E006 | what is the root of samsara; will rituals alone free me | రామ గీత 9, అధ్యాత్మ రామాయణం ఉత్తరకాండ 5వ సర్గ | asked |
| E046 | what is the greatest wonder in the world; why do we live as if we will never die | యక్ష ప్రశ్న 116, మహాభారతం వన పర్వం | asked |
| E031 | who really knows dharma; how do I know if someone is a good person | మహాభారతం శాంతి పర్వం 254.9 | asked |
| E003 | what is ignorance or avidya in one line; am I this body | అధ్యాత్మ రామాయణం అయోధ్యకాండ 4.33 | asked |
| N013 | is the world real according to Madhvacharya; what are the five differences | మహాభారత తాత్పర్య నిర్ణయం 1.69 |  |
| N059 | what is virtue really; is showing off my good deeds dharma | తిరుక్కురళ్ 34 |  |
| N017 | how long does this body last; why turn to God now | తిరువాయ్మొళి 1.2.2, నమ్మాళ్వార్ |  |
| N076 | is living only for myself enough; why should I serve others | వివేకానంద, మైసూరు మహారాజుకు లేఖ, 23 జూన్ 1894 | asked |
| L080 | how long will this body and youth last; why don't we turn to God though we know life is short | సర్వేశ్వర శతకం 83 |  |
| L111 | how do I cross this ocean of worldly life; is my devotion as strong as Hanuman's | ఒంటిమిట్ట రఘువీర శతకం 45 |  |
| Y061 | what is adhyaropa; the rope and the snake | వేదాంతసారం, 6వ ఖండిక |  |
| Y062 | what is apavada; how is a wrong seeing taken away | వేదాంతసారం, 21వ ఖండిక |  |
| P092 | can I be my own guru; what can I do till I find a guru | ఉద్ధవ గీత, భాగవతం 11.7.20 |  |
| S122 | why did I get this body; where do like and dislike come from; how does samsara begin | ఉపదేశసాహస్రి పద్యం 1.3 |  |
| S123 | what is samsara; why is it called a wheel; why does it go on again and again | ఉపదేశసాహస్రి పద్యం 1.4 |  |
| S124 | what is the root of samsara; what has to go for sorrow to end | ఉపదేశసాహస్రి పద్యం 1.5 |  |
| S125 | can good works alone end ignorance; why is knowledge needed | ఉపదేశసాహస్రి పద్యం 1.6 |  |
| S127 | why did God create the world; did God need something; what is lila | బ్రహ్మ సూత్రం 2.1.33, శంకర భాష్యంతో |  |
| U086 | who is the witness; am I the one who enjoys, or the one who sees; who am I apart from the three states | కైవల్య ఉపనిషత్తు 18 |  |
| P090 | why is a human birth special; what is a human life for | భాగవతం 11.9.28 |  |
| T053 | if I am not the body, whose is death; caste, parents, friends, guru and disciple in the last truth | నిర్వాణ షట్కం 5 |  |
| V080 | Is the name Shasta in the Veda; who is the ruler within all people; శాస్తా పేరు వేదంలో ఉందా? అయ్యప్ప స్వామి వేదంలో ఉన్నారా? | తైత్తిరీయ ఆరణ్యకం (కృష్ణ యజుర్వేదం), మూడో ప్రశ్న, పదకొండో అనువాకం |  |
| S131 | what is the tree of samsara like; what is its seed, its water, its fruit; where am I in it; సంసారం అనే చెట్టు | వివేకచూడామణి 145 |  |
| P095 | what does Krishna tell Uddhava of the tree of samsara; who eats its two fruits, and with what axe is it cut; సంసార వృక్షం | భాగవతం, పదకొండో స్కంధం, 12వ అధ్యాయం, 22 నుంచి 24 శ్లోకాలు |  |

## path-order: Tattvabodha in its own order, for teaching step by step

| Record | Question | Place |  |
|---|---|---|---|
| S001 | who is this book for; where do I begin with Vedanta | తత్త్వబోధ, ప్రారంభ శ్లోకం |  |
| S002 | what do I need before I can understand this; am I ready for Vedanta; what are the four qualifications | తత్త్వబోధ, సాధన చతుష్టయం | asked |
| S003 | how do I know what is lasting and what is not; what is viveka | తత్త్వబోధ, వివేకం | asked |
| S004 | does detachment mean giving up everything; what is vairagya | తత్త్వబోధ, వైరాగ్యం | asked |
| S005 | how do I control my mind; my eyes and ears keep pulling me out | తత్త్వబోధ, శమం, దమం | asked |
| S006 | should I leave my duties to be spiritual; how do I bear small discomforts and ups and downs | తత్త్వబోధ, ఉపరమం, తితిక్ష | asked |
| S007 | is faith blind belief; my mind does not stay on one thing | తత్త్వబోధ, శ్రద్ధ, సమాధానం | asked |
| S008 | what is wanting liberation; do I really want to be free | తత్త్వబోధ, ముముక్షుత్వం | asked |
| S009 | what is real and what is not; is the world false | తత్త్వబోధ, తత్త్వ వివేకం | asked |
| S010 | who am I; what is the atman; what is the self | తత్త్వబోధ, ఆత్మ ఎవరు | asked |
| S011 | what is this body; am I this body; why does the body grow old | తత్త్వబోధ, స్థూల శరీరం | asked |
| S012 | what is the subtle body; what is inside me besides this body | తత్త్వబోధ, సూక్ష్మ శరీరం | asked |
| S013 | what is the causal body; why do I not know who I am; where does ignorance come from | తత్త్వబోధ, కారణ శరీరం | asked |
| S014 | what are the three states; what is waking | తత్త్వబోధ, మూడు అవస్థలు, మెలకువ | asked |
| S015 | why do I dream; are dreams real; what is a dream | తత్త్వబోధ, కల | asked |
| S016 | where am I in deep sleep; why do I feel happy after deep sleep | తత్త్వబోధ, గాఢ నిద్ర | asked |
| S017 | what are the five sheaths; what covers the self | తత్త్వబోధ, ఐదు కోశాలు | asked |
| S018 | am I my breath; am I my mind; am I my thinking | తత్త్వబోధ, ప్రాణమయ, మనోమయ, విజ్ఞానమయ కోశాలు | asked |
| S019 | is the happiness I feel my real self; what is the bliss sheath | తత్త్వబోధ, ఆనందమయ కోశం | asked |
| S020 | what is mine is not me; I say my body my mind so who am I; how do I separate myself from my thoughts | తత్త్వబోధ, కోశాల తరువాత: నాది అన్నది నేను కాదు |  |
| S021 | then who am I really if I am not body or mind | తత్త్వబోధ, ఆత్మ స్వరూపం | asked |
| S022 | what never changes in me; what is existence | తత్త్వబోధ, సత్ | asked |
| S023 | what is consciousness; what knows inside me | తత్త్వబోధ, చిత్ | asked |
| S024 | where is real happiness; what is ananda | తత్త్వబోధ, ఆనందం | asked |
| S025 | how did the world come; what is maya; where did everything come from | తత్త్వబోధ, ఇరవై నాలుగు తత్త్వాల పుట్టుక: మాయ, పంచభూతాలు |  |
| S026 | what is the difference between mind and intellect; what is ego; what is chitta | తత్త్వబోధ, ఇరవై నాలుగు తత్త్వాల పుట్టుక: అంతఃకరణం |  |
| S027 | is god different from me; what is the difference between jiva and ishvara; why am I stuck in birth and death | తత్త్వబోధ, జీవుడు, ఈశ్వరుడు |  |
| S028 | how can I be god when I know so little; how can I and god be one; what does tat tvam asi mean | తత్త్వబోధ, తత్త్వమసి: ప్రశ్న, జవాబు | asked |
| S029 | can a person be free while alive; who is a jivanmukta; am I my caste or gender | తత్త్వబోధ, జీవన్ముక్తుడు | asked |
| S030 | what are the three karmas; how many kinds of karma are there; is my past following me | తత్త్వబోధ, మూడు కర్మలు | asked |
| S031 | why is this happening to me; can fate be changed; what is prarabdha | తత్త్వబోధ, ప్రారబ్ధ కర్మ | asked |
| S032 | can my past karma be wiped out; how do I get free of karma | తత్త్వబోధ, కర్మల ముగింపు |  |
| S033 | does it matter where I die; must I die in Kashi for liberation; what happens to one who knows | తత్త్వబోధ, ముగింపు |  |

## path: which path, no guru, no time, family, japa

| Record | Question | Place |  |
|---|---|---|---|
| G016 | which path is mine; karma, bhakti, jnana | గీత 3.2; 5.5 | asked |
| P013 | which path is mine; karma, bhakti, jnana | భాగవతం 11.20.6-9 | asked |
| S084 | what is work for on the path; are pujas and good works enough; why do rituals if knowledge is what frees | వివేకచూడామణి 11, ఆది శంకరాచార్యులదని చెప్పేది |  |
| E027 | family does not accept my practice; parents object | మహాభారతం, వన పర్వం 214 | asked |
| P010 | family does not accept my practice; father objects | భాగవతం 7.10.15-17 | asked |
| G045 | how to speak at home; giving up duties for practice | గీత 17.15, 18.7, 18.5 |  |
| U021 | I have no guru | ఛాందోగ్య ఉపనిషత్తు 6.14.1-2; ముండకం 1.2.12 |  |
| G039 | I have no guru; learning by hearing | గీత 13.26, 10.10-11 |  |
| G032 | no time for practice; job and home | గీత 8.7, 9.27, 18.46 |  |
| E026 | no time for practice; householders who knew | మహాభారతం, వన పర్వం 205, 206 |  |
| G029 | mind wanders in japa or meditation | గీత 6.34, 6.35, 6.26 | asked |
| U020 | mind wanders in japa or meditation | ఛాందోగ్య ఉపనిషత్తు 6.8.2; శివానందలహరి 20 |  |
| T047 | which mantra should I chant | విష్ణు సహస్రనామం, అనుశాసన పర్వం | asked |
| U034 | are there rules for chanting the name | కలిసంతరణ ఉపనిషత్తు | asked |
| P057 | does a mantra need a guru | శివ పురాణం, వాయవీయ సంహిత 2.14.1, 2.14.64 |  |
| P004 | lost the longing; dryness in practice | భాగవతం 1.6.16-22 | asked |
| Y040 | lost the longing; laziness; obstacles; why can I not stay with my practice; what blocks me; why am I lazy, doubtful and distracted | యోగ సూత్రం 1.30 |  |
| G001 | where do I start the Gita; the map of the Gita | గీత 2.7, 18.73, 2.13 | asked |
| G007 | a little practice is not wasted | గీత 2.40 |  |
| S125 | can good works alone end ignorance; why is knowledge needed | ఉపదేశసాహస్రి పద్యం 1.6 |  |
| S126 | why do the same mistakes come back while likes and dislikes remain; what is taught for moksha | ఉపదేశసాహస్రి పద్యం 1.7 |  |

## teacher: guru, study, learning

| Record | Question | Place |  |
|---|---|---|---|
| S087 | can someone else save me; can my guru or family free me; who will free me | వివేకచూడామణి 51 |  |
| S089 | I have read so many books and nothing changed; is study enough; what use is scholarship | వివేకచూడామణి 58 |  |
| S102 | how should a teacher teach; I keep forgetting, is it alright to ask again and again | ఉపదేశసాహస్రి గద్యం 1.2 |  |
| S103 | why does the teaching not go in; what blocks a student; what should a teacher do when the student does not understand | ఉపదేశసాహస్రి గద్యం 1.4 నుంచి 1.5 |  |
| S104 | how do I know a good teacher; what should a guru be like; is this guru genuine | ఉపదేశసాహస్రి గద్యం 1.6 |  |
| S071 | will my studies and degrees save me at death; what helps when death comes; is learning enough | భజ గోవిందం 1 |  |
| Y013 | does my teacher have to be old, learned or a monk; can I learn from an ordinary person; should I look at the faults of a teacher | అవధూత గీత 2.1 |  |
| N036 | will the guru save me without my effort; are God and guru different | నాన్ యార్ | asked |
| N037 | do I need to read many books; is reading scriptures enough | నాన్ యార్ | asked |
| L065 | what is the real essence of education; I studied a lot, what did I learn | పోతన భాగవతం 7-166 | asked |
| L067 | what are my hands and tongue and life for; who is a true father or teacher | పోతన భాగవతం 7-169 | asked |
| L094 | I am not good at this yet; does practice really work; I want to give up learning | వేమన పద్యం, అనగ ననగ రాగ |  |
| P020 | can I learn from anything around me; do I need only one guru; who were the 24 teachers of the avadhuta | ఉద్ధవ గీత, భాగవతం 11.7.32 | asked |
| P021 | which are the 24 gurus; can nature be a teacher | ఉద్ధవ గీత, భాగవతం 11.7.33 |  |
| E034 | did Arjuna forget the Gita; what if I forget what I learnt | అనుగీత, మహాభారతం అశ్వమేధిక పర్వం 16.6 | asked |
| P035 | what does the word guru mean | గురు గీత 23 | asked |
| P037 | what does a true guru give; how do I know a real guru | గురు గీత 46 |  |
| P036 | why do we bow to the guru; meaning of ajnana timirandhasya | గురు గీత 34 |  |
| E047 | scriptures and teachers disagree, which path should I follow; what is the path | యక్ష ప్రశ్న 117, మహాభారతం వన పర్వం | asked |
| N012 | will reading many books make me wise; what is real learning | కబీర్ దోహా, పోథీ పఢి |  |
| L105 | who is truly my own; what makes a father, mother, relative, friend, guru | వేంకటేశ శతకం 6 |  |
| L048 | I have read a lot but feel no peace; what is learning for | నారాయణ శతకం 5 |  |
| Y059 | how do I know what a text is really saying; shadlinga, the six marks; may I pull out one line | వేదాంతసారం, సదానంద యోగీంద్ర సరస్వతి గారు, 30వ ఖండిక |  |
| Y060 | how does a guru teach step by step; adhyaropa and apavada as a way of teaching | వేదాంతసారం, 5వ ఖండిక |  |
| Y061 | what is adhyaropa; the rope and the snake | వేదాంతసారం, 6వ ఖండిక |  |
| Y062 | what is apavada; how is a wrong seeing taken away | వేదాంతసారం, 21వ ఖండిక |  |
| S128 | where does the saying on adhyaropa and apavada come from; how can words speak of what has no qualities | గీతా భాష్యం 13.13, ఆది శంకరాచార్యులు గారు |  |
| S129 | why did Sri Krishna begin to teach Arjuna just then; what can lift one who is sunk in grief | గీతా భాష్యం 2.11 ముందు మాట, ఆది శంకరాచార్యులు గారు |  |
| Y063 | can God himself be my guru; who was the first guru | పతంజలి యోగ సూత్రాలు 1.26 |  |
| E066 | can I learn from a guru who is not before me; Ekalavya and the clay image of Drona; was he refused for his birth | మహాభారతం, ఆది పర్వం 123.10-37 పుణె ప్రతిలో |  |
| S130 | how do I go to a guru; how should I ask; what is a true guru like | వివేకచూడామణి 33 నుంచి 36, శృంగేరి ప్రతిలో |  |
| U087 | why honour the guru as God; to whom do these teachings open | శ్వేతాశ్వతర ఉపనిషత్తు 6.23 |  |
| P091 | whom should I take as a guru; what two things must a guru have | భాగవతం 11.3.21 |  |
| P092 | can I be my own guru; what can I do till I find a guru | ఉద్ధవ గీత, భాగవతం 11.7.20 |  |
| P093 | how do I choose a guru; may I leave a guru; how long should I test | శివ పురాణం, వాయవీయ సంహిత, ఉత్తర భాగం 15.42-47 |  |
| T054 | may I take Sri Krishna as my guru; Krishnam vande jagadgurum | కృష్ణాష్టకం 1 |  |
| T055 | may I take Adi Shankaracharya as my guru; the verse shruti smriti purananam | ఆది శంకరాచార్యులు గారికి చేసే వందన శ్లోకం |  |
| N077 | I have no guru, what do I do until one comes; how do I find a true guru | శ్రీ అభినవ విద్యాతీర్థ మహాస్వామి వారు, శృంగేరి 35వ జగద్గురువులు, Exalting Elucidations, మొదటి అధ్యాయం "Guru", 9 నుంచి 11 పేజీలు |  |
| N078 | is Dakshinamurti the guru of all; who was the first guru | కంచి మహాస్వామి వారు, Voice of God రెండో భాగం, "Devotion to the Guru" |  |
| N079 | must a guru be a living person; are God, the guru and the Self different | భగవాన్ రమణ మహర్షి గారు, Gems from Bhagavan, 7వ అధ్యాయం, 23 నుంచి 24 పేజీలు |  |
| N080 | Krishna is not alive now, I want a living guru | భగవాన్ రమణ మహర్షి గారు, Talk 336, 22 జనవరి 1937 | asked |
| D049 | is there a way to receive a mantra when there is no guru at all | ఆగమ రహస్యం, 4వ పటలం, 42 నుంచి 44, అని ఒక పేజీ చెప్తుంది |  |

## bhakti: devotion, surrender

| Record | Question | Place |  |
|---|---|---|---|
| S085 | what is real devotion; is bhakti lower than knowledge | వివేకచూడామణి 31 |  |
| S073 | do people love me only for my money; why does no one ask about me now that I am old; will family stay when I stop earning | భజ గోవిందం 5 |  |
| S078 | is a little Gita enough; I have no time to read it all; does small devotion count | భజ గోవిందం 20 |  |
| N019 | what is bhakti; what does devotion really mean | నారద భక్తి సూత్రాలు 2, 3 |  |
| N020 | what changes in a person who has real devotion; will my wanting and grieving stop | నారద భక్తి సూత్రాలు 5 |  |
| N023 | how do I know my devotion is real; what is the sign of devotion | నారద భక్తి సూత్రాలు 19 |  |
| N024 | how does devotion grow; do I need a guru or good people; where do I find a true teacher | నారద భక్తి సూత్రాలు 38, 39 |  |
| N026 | what is pure love; does real love expect something | నారద భక్తి సూత్రాలు 54 |  |
| N028 | I feel proud of my devotion; how do I drop ego and show | నారద భక్తి సూత్రాలు 64 |  |
| N029 | does caste matter in devotion; am I low before God because of birth or lack of learning | నారద భక్తి సూత్రాలు 72, 73 |  |
| N045 | which path is right, work, devotion, yoga or knowledge | ఉపదేశ సారం 10 |  |
| L071 | I have no strength left; I have nobody to help me; how do I surrender when I am broken | పోతన భాగవతం 8-90 |  |
| L064 | once I taste devotion will my mind still run to other things; why does my mind wander | పోతన భాగవతం 7-150 |  |
| L066 | what are the ways of devotion; how can I practise bhakti | పోతన భాగవతం 7-167 | asked |
| T045 | what changes inside a true devotee; will bhakti remove my anger and jealousy | విష్ణు సహస్రనామం ఫలశ్రుతి 13 | asked |
| T043 | what is bhakti exactly; how should the mind hold on to God | శివానంద లహరి 61 |  |
| N054 | what does total surrender sound like; I have nowhere else to go | శరణాగతి గద్యం, రామానుజాచార్యులు గారు | asked |
| N014 | what is bhakti according to Madhvacharya; is love of God needed for liberation | మహాభారత తాత్పర్య నిర్ణయం 1.85 |  |
| N006 | how humble should a devotee be; with what attitude should I chant God's name | శిక్షాష్టకం 3, చైతన్య మహాప్రభువు గారు |  |
| N060 | what does love do to a person; how is a loving person different | తిరుక్కురళ్ 72 |  |
| L113 | who do I turn to when I have no one; how to surrender to the guru | వృషాధిప శతకం 4 |  |
| U087 | why honour the guru as God; to whom do these teachings open | శ్వేతాశ్వతర ఉపనిషత్తు 6.23 |  |

## mind: a wandering mind, practice, meditation

| Record | Question | Place |  |
|---|---|---|---|
| Y031 | am I my mind or the one who watches it; what is ego in this play; which part of me is steady | పంచదశి 10.14, నాటకదీపం |  |
| Y011 | my mind runs everywhere; how do I calm a restless mind; what makes the mind happy | అవధూత గీత 1.18 |  |
| Y057 | what binds me, the world or my mind; can I be free without leaving things | యోగ వాసిష్ఠం, ఉత్పత్తి ప్రకరణం, సర్గ 96, శ్లోకం 59 |  |
| Y018 | if all is one why practise; is there really bondage and freedom; what is the highest truth | గౌడపాద కారిక 2.32 |  |
| Y034 | what is yoga; is yoga only exercise; what happens when the mind is quiet | పతంజలి యోగ సూత్రాలు 1.2 నుంచి 1.3 |  |
| Y035 | how do I quiet my mind; what two things do I need; how do thoughts stop | పతంజలి యోగ సూత్రాలు 1.12 |  |
| Y037 | how long must I practise; why do I see no result; I keep starting and stopping | పతంజలి యోగ సూత్రాలు 1.14 |  |
| Y047 | what do I do when a bad thought comes; I want to hurt or lie, how do I stop; how to turn my mind | పతంజలి యోగ సూత్రాలు 2.33 |  |
| Y046 | what are the basic rules of a good life in yoga; what are yama and niyama; where does yoga begin | పతంజలి యోగ సూత్రాలు 2.30, 2.32 |  |
| N032 | thoughts keep coming, what do I do; how do I quiet my mind | నాన్ యార్ | asked |
| N033 | how long must I keep practising; old habits keep coming back | నాన్ యార్ | asked |
| N043 | how should I work so that my mind becomes clean; what if I offer my work to God | ఉపదేశ సారం 3 |  |
| N046 | what is the mind; where is my mind | ఉపదేశ సారం 17, 18 |  |
| L093 | is ritual enough without a clean mind; what is true worship | వేమన పద్యం, ఆత్మశుద్ధి లేని |  |
| L099 | I can speak well but my mind does not stay; I teach others but do I know myself | వేమన పద్యం, మాటలాడ వచ్చు |  |
| L011 | I thought I knew everything; how does pride of knowledge go | భర్తృహరి నీతి శతకం, ఏనుగు లక్ష్మణ కవి తెలుగు, తెలివి యొకింత  |  |

## watch: the seer and the seen, for one who practises

| Record | Question | Place |  |
|---|---|---|---|
| G037 | శరీరం వేరు, దాన్ని తెలుసుకునేవాడు వేరు అని ఎక్కడ ఉంది అంటే. | గీత 13.2-13.3 |  |
| G038 | భయం, కోరిక, సుఖం, దుఃఖం 'నావి' కాదు అని ఎక్కడ ఉంది అంటే. ఇవన్నీ క్షేత్రంలోవే, తెలుసుకునేవాడివి కావు. | గీత 13.7 |  |
| G020 | 'నేను చేస్తున్నా' బదులు 'ఈ శరీరం చేస్తోంది' అనడానికి మూలం. | గీత 5.8-5.9 |  |
| G018 | 'అంతా నేనే చేస్తున్నా' అన్న బరువు ఎక్కినప్పుడు. | గీత 3.27 |  |
| G006 | ఓడిపోతామేమో అనే భయానికి; గెలుపు, ఓటమి, లాభం, నష్టం. | గీత 2.38 |  |
| G015 | కోరిక అడ్డం తగిలి కోపం అయినప్పుడు. | గీత 2.62-2.63 |  |
| G025 | తనని తను తిట్టుకుంటున్నప్పుడు. | గీత 6.5 |  |
| G027 | నిద్ర, తిండి వదిలేసి సాధన చేస్తుంటే. | గీత 6.16-6.17 |  |
| G028 | 'వాళ్ళ బాధ నాకెందుకు' అన్నప్పుడు. | గీత 6.32 |  |
| G031 | కోరికే తప్పా అని అడిగితే. | గీత 7.11 |  |
| G040 | భయం, బద్ధకం వచ్చినందుకు చిరాకు పడుతుంటే: వచ్చినదాన్ని ద్వేషించడు, పోయినదాన్ని కోరడు. | గీత 14.22 |  |
| G044 | 'శరీరాన్ని పట్టించుకోను' అన్నప్పుడు. | గీత 17.6 |  |
| G047 | భయం ఏది, జాగ్రత్త ఏది అని తేల్చేటప్పుడు. | గీత 18.30 |  |
| G005 | 'ఇది నన్ను ఏం చేస్తుంది' అన్న ప్రశ్నకి. | గీత 2.23 |  |
| Y014 | చూసేది, చూడబడేది ఎక్కడ ఉంది అంటే. | దృగ్దృశ్య వివేకం 1 |  |
| U008 | భయం మూలం ఏంటి అంటే. | బృహదారణ్యక ఉపనిషత్తు 1.4.2 |  |
| Y044 | 'తెలిసినా ఇంకా భయం ఎందుకు' అంటే: తెలిసినవాళ్ళలో కూడా ఉంటుంది. | యోగసూత్రం 2.9, వ్యాస భాష్యం |  |
| Y036 | 'ఎంత కాలం చెయ్యాలి' అంటే. | యోగసూత్రం 1.14 |  |
| Y017 | తాడు, పాము పోలిక ఎక్కడిది అంటే. | మాండూక్య కారిక 2.17, 2.18 |  |
| N050 | సినిమా తెర పోలిక ఎక్కడిది అంటే (భగవాన్ రమణ మహర్షి గారు). | Talk 446 |  |
| P012 | 'ఆ మహాత్ముడు వైద్యం వద్దన్నాడు, నేనూ వద్దంటా' అన్నప్పుడు: గొప్పవాళ్ళ మాట పాటించు, వాళ్ళ ప్రతి చేతనీ కాదు. | భాగవతం 10.33.31 |  |

## fear: fear, worry

| Record | Question | Place |  |
|---|---|---|---|
| S100 | why am I afraid; how do I become fearless | ఆత్మబోధ 27 |  |
| Y029 | I worry all the time about what will happen; how to stop fearing the future; what if I lose what I have | పంచదశి 7.167, తృప్తిదీపం |  |
| L010 | I am afraid of failing so I do not start; I stop halfway when problems come | భర్తృహరి నీతి శతకం, ఏనుగు లక్ష్మణ కవి తెలుగు, ఆరంభింపరు నీచమ |  |
| E061 | I keep worrying about others, what about my own life passing | వాల్మీకి రామాయణం అయోధ్యకాండ 105.21 | asked |
| N002 | how do I stay calm when people praise or blame me; how to live among people without fear | అక్క మహాదేవి వచనం, కొండ మీద ఇల్లు |  |
| L077 | I am afraid, who will protect us; can I trust when the trouble is too big | పోతన భాగవతం 10 పూర్వభాగం 920 | asked |
| T053 | if I am not the body, whose is death; caste, parents, friends, guru and disciple in the last truth | నిర్వాణ షట్కం 5 |  |
| V079 | Is the evil eye (drishti, nazar) spoken of in the Veda; is there a prayer for protection from it and from bad dreams? దిష్టి వేదంలో ఉందా? | అథర్వవేదం (శౌనక శాఖ), నాలుగో కాండ, తొమ్మిదో సూక్తం, ఆరో మంత్రం |  |
| P094 | How did Yashoda Devi protect the child Krishna after Putana; is there a mother's prayer to guard a small child from harm? చిన్నపిల్లలకి రక్ష | భాగవతం, పదో స్కంధం, 6వ అధ్యాయం, 19 నుంచి 29 శ్లోకాలు |  |
| V126 | Why is Rahu kalam avoided; what does Rahu do to the mind? What did Svarbhanu (Rahu) do to the sun in the Veda? రాహు కాలంలో కొత్త పని ఎందుకు మొదలుపెట్టరు? గ్రహణం వేదంలో ఉందా? | ఋగ్వేదం, ఐదో మండలం, 40వ సూక్తం, 5, 6 మంత్రాలు; అత్రి మహర్షి |  |

## hurt: fear of results, guilt, anger, pride, half-held verses

| Record | Question | Place |  |
|---|---|---|---|
| G013 | fear of a result; exam, interview | గీత 2.47 |  |
| G046 | if I should not think of results, does quality matter | గీత 18.26, 18.28 |  |
| G002 | feelings come and go; fear may return | గీత 2.14 |  |
| E059 | father, mother or someone close died; is crying wrong | రామాయణం, అయోధ్యా కాండ 103 | asked |
| G004 | the soul never dies, people told me | గీత 2.20 |  |
| G014 | anger; where it comes from; how to control | గీత 2.62, 2.63, 5.23, 3.37 | asked |
| E057 | anger; even a great one lost to it | రామాయణం, బాల కాండ 64 |  |
| G030 | I knew and did it again; guilt; fell from the path | గీత 6.37, 6.38, 6.40 | asked |
| Y048 | bad thoughts come during puja | యోగ సూత్రం 4.27 |  |
| E029 | proud of my practice, discipline | మహాభారతం, శాంతి పర్వం 253, గంగూలీలో 261 |  |
| U039 | I have attained; I am Brahman, rules do not apply to me | కేనోపనిషత్తు 2.1-3; గీత 18.5, 13.8 | asked |
| G026 | should I stop medicine or food for practice; hating the body | గీత 6.16, 6.17, 17.6; కుమారసంభవం 5.33 |  |
| P014 | they mock my religion; insult | భాగవతం 11.23.50, కొన్ని ప్రతుల్లో 51 | asked |
| G035 | does the Gita tell people to kill | గీత 11.34, 10.20, 18.73; ఉద్యోగ పర్వం 31 |  |
| U023 | I have everything and nothing makes me happy; empty; joy fades | ఛాందోగ్య ఉపనిషత్తు 7.23 |  |
| G022 | I have everything and nothing makes me happy; empty; joy fades | గీత 5.22 |  |
| Y058 | I have attained; gave up everything, but the one who gave it up is left | యోగవాసిష్ఠం, చూడాల, శిఖిధ్వజుడి కథ |  |
| G034 | offering what was done; practice done to be admired | గీత 9.27, 17.18 |  |

## anger: anger, insult, enemies, jealousy

| Record | Question | Place |  |
|---|---|---|---|
| S093 | is my mind my enemy; who tied me; how can the mind free me | వివేకచూడామణి 172 |  |
| S081 | how to give up anger and desire; why do anger and greed keep ruling me; what do I do after leaving them | భజ గోవిందం 26 |  |
| L095 | I get angry often; what does anger do to me | వేమన పద్యం, కోపమునను ఘనత |  |
| L096 | someone hurt me, should I take revenge; how do I treat an enemy | వేమన పద్యం, చంపదగిన యట్టి |  |
| L097 | people always find faults in me; I keep judging others | వేమన పద్యం, తప్పులెన్నువారు |  |
| L088 | who is my real enemy; how does anger and peace affect my life; where are heaven and hell | సుమతీ శతకం 50 |  |
| L087 | should I help someone who hurt me; what is real goodness | సుమతీ శతకం 16 |  |
| E040 | how do I win over an angry or bad person | విదుర నీతి 39.58, మహాభారతం ఉద్యోగ పర్వం | asked |
| E036 | is forgiveness weakness; people think I am weak because I forgive | విదుర నీతి 33.47, మహాభారతం ఉద్యోగ పర్వం | asked |
| E004 | how does anger ruin me; why should I give up anger | అధ్యాత్మ రామాయణం అయోధ్యకాండ 4.36 | asked |
| N061 | how do I bear people who insult me | తిరుక్కురళ్ 151 |  |
| N062 | how should I punish someone who hurt me; best revenge | తిరుక్కురళ్ 314 |  |
| N011 | why do I see faults in everyone; who is the worst person | కబీర్ దోహా, బురా జో దేఖన్ |  |

## sorrow: suffering, happiness

| Record | Question | Place |  |
|---|---|---|---|
| S099 | is this sadness mine; where does my pain go when I sleep; are desire and sorrow part of me | ఆత్మబోధ 23 |  |
| S106 | is suffering my nature; will I always be like this; is this pain me or did it come from somewhere | ఉపదేశసాహస్రి గద్యం 2.45 నుంచి 2.46 | asked |
| S107 | what is the cause of my suffering and what removes it; what is ignorance; what mistake am I making | ఉపదేశసాహస్రి గద్యం 2.47 నుంచి 2.50 | asked |
| S082 | does money bring happiness; why are rich people afraid; is wealth a trouble | భజ గోవిందం 29 |  |
| Y026 | why do I suffer from things that did not happen; is my pain from the event or from my mind; what binds me | పంచదశి 4.33 నుంచి 4.34, ద్వైతవివేకం |  |
| Y028 | why do good people suffer; could they not avoid it; can what must come be stopped | పంచదశి 7.155, తృప్తిదీపం |  |
| Y010 | why am I crying; are birth and death mine; is this name and body me | అవధూత గీత 1.17 |  |
| Y012 | what happens to me when the body goes; the pot and the space inside it | అవధూత గీత 1.31 |  |
| Y041 | how should I behave with happy, sad, good and bad people; how to stop jealousy; how to keep my mind clear among people | పతంజలి యోగ సూత్రాలు 1.33 |  |
| Y042 | why do I suffer; what are the roots of my pain; why am I afraid of death | పతంజలి యోగ సూత్రాలు 2.3 |  |
| N038 | what is happiness; does happiness come from things; why am I unhappy even after getting what I wanted | నాన్ యార్ | asked |
| P026 | who is the cause of my sorrow; is it people, planets, karma or my mind | ఉద్ధవ గీత, భాగవతం 11.23.43 |  |
| P051 | does the self suffer; what in me is not touched by sorrow | శివ గీత 2.6 | asked |
| E042 | what is the use of grieving over what happened; how to stop worrying about the past | వ్యాధ గీత, మహాభారతం వన పర్వం 206.18 | asked |
| E043 | why am I never satisfied; what is the greatest happiness | వ్యాధ గీత, మహాభారతం వన పర్వం 206.20 | asked |
| E045 | what should I give up to be happy; how to be loved by people | యక్ష ప్రశ్న 78, మహాభారతం వన పర్వం | asked |
| E024 | what gives the most happiness and what gives the most sorrow; attachment and letting go | మహాభారతం శాంతి పర్వం 169.33 |  |
| E005 | who gives me joy and sorrow; is someone else to blame for my suffering | అధ్యాత్మ రామాయణం అయోధ్యకాండ 6.6 | asked |
| U007 | what does asato ma sadgamaya mean; which Upanishad is it from | బృహదారణ్యక ఉపనిషత్తు 1.3.28 |  |
| S129 | why did Sri Krishna begin to teach Arjuna just then; what can lift one who is sunk in grief | గీతా భాష్యం 2.11 ముందు మాట, ఆది శంకరాచార్యులు గారు |  |

## death: death, birth again

| Record | Question | Place |  |
|---|---|---|---|
| S083 | is my life worth anything; why is human birth special; am I wasting my life | వివేకచూడామణి 3 |  |
| S079 | will I be born again and again; how do I get out of this cycle; whom do I ask for help | భజ గోవిందం 21 |  |
| Y052 | what is the use of all this; I have everything but no joy; are we born only to die | యోగ వాసిష్ఠం, వైరాగ్య ప్రకరణం, సర్గ 12, శ్లోకం 7 | asked |
| L100 | do I die when the body dies; is the self one in all | వేమన పద్యం, మంటికుండవంటి |  |
| P025 | why is human birth valuable; what is this life for | ఉద్ధవ గీత, భాగవతం 11.20.17 |  |
| E041 | is a person great by birth or by conduct; can anyone be a brahmana | వ్యాధ గీత, మహాభారతం వన పర్వం 206.12 | asked |
| E060 | why does everything end; how do I accept the death of a parent | వాల్మీకి రామాయణం అయోధ్యకాండ 105.16 | asked |
| E063 | should I keep hating someone who has died; when should enmity end | వాల్మీకి రామాయణం యుద్ధకాండ 109.25 | asked |
| V051 | what does Mahamrityunjaya mantra mean; which Veda is it from; does it stop death | ఋగ్వేదం 7.59.12, మహామృత్యుంజయ మంత్రం |  |
| N071 | why is human birth precious according to Goswami Tulsidas | రామచరితమానస్ ఉత్తరకాండ, దోహా 42 తర్వాత | asked |
| L043 | what do we take with us when we die; is saving money everything; should I share my wealth | నరసింహ శతకం 15 |  |
| L073 | what remains after we die; should I keep my word even if I lose everything; is giving worth it | పోతన భాగవతం 8-590 | asked |

## fate: karma, fate, effort

| Record | Question | Place |  |
|---|---|---|---|
| S112 | does fate remain after knowledge; does prarabdha affect a wise person | అపరోక్షానుభూతి 91 |  |
| Y049 | is everything fate; can my effort beat my past; is it too late to change | యోగ వాసిష్ఠం, ముముక్షు ప్రకరణం, సర్గ 5, శ్లోకం 5 |  |
| Y050 | what is fate; who wrote my destiny; is God deciding my luck | యోగ వాసిష్ఠం, ముముక్షు ప్రకరణం, సర్గ 6, శ్లోకం 35 |  |
| N039 | is everything fate or do I have free will; can I change my destiny | ఉళ్ళదు నార్పదు 19 |  |
| S122 | why did I get this body; where do like and dislike come from; how does samsara begin | ఉపదేశసాహస్రి పద్యం 1.3 |  |
| S123 | what is samsara; why is it called a wheel; why does it go on again and again | ఉపదేశసాహస్రి పద్యం 1.4 |  |
| S124 | what is the root of samsara; what has to go for sorrow to end | ఉపదేశసాహస్రి పద్యం 1.5 |  |

## desire: desire, money, detachment

| Record | Question | Place |  |
|---|---|---|---|
| S072 | how do I stop craving more money; how much money is enough; is it wrong to earn | భజ గోవిందం 2 |  |
| S077 | I am proud of my money, looks and people; will this success last; how to be humble | భజ గోవిందం 11 |  |
| Y054 | I have given up everything, why am I still not at peace; is leaving home and money renunciation; the story of Chudala and Shikhidhvaja | యోగ వాసిష్ఠం, నిర్వాణ ప్రకరణం | asked |
| Y056 | what is it that I must really give up; how do I give up the pride of giving up; what is true renunciation | యోగ వాసిష్ఠం, నిర్వాణ ప్రకరణం | asked |
| Y038 | what is vairagya; how do I let go of wanting; does detachment mean having no comfort | పతంజలి యోగ సూత్రాలు 1.15 |  |
| N035 | what is vairagya; what is detachment; what is knowledge | నాన్ యార్ | asked |
| N042 | who gives the result of my work; does karma itself give results | ఉపదేశ సారం 1 |  |
| L101 | why does the world respect only rich people; I am poor and nobody notices me | వేమన పద్యం, విత్తముగలవాని |  |
| L009 | I am tired of life's burdens; my desires and worries exhaust me; whom can I lean on | అన్నమయ్య కీర్తన, అంతర్యామి అలసితి సొలసితి |  |
| L025 | why are people blind with wealth; how long does wealth stay | శ్రీకాళహస్తీశ్వర శతకం 23 |  |
| L027 | my mind keeps running to desires even when I am tired of them; how do I control it | శ్రీకాళహస్తీశ్వర శతకం 32 |  |
| L015 | I will do good later when I have time and money; why not postpone good deeds | దాశరథీ శతకం 94, భక్త రామదాసు గారు |  |
| L014 | will money come with me; I have enough but still want more | దాశరథీ శతకం 67, భక్త రామదాసు గారు |  |
| P024 | who is really poor; who is really rich | ఉద్ధవ గీత, భాగవతం 11.19.44 | asked |
| N052 | how does Ramanujacharya read give up all dharmas; does Gita 18.66 mean stop doing my duties | రామానుజ గీతా భాష్యం 18.66 |  |
| L036 | why am I never satisfied; will more money make me content | కుక్కుటేశ్వర శతకం 64 |  |
| L059 | did Potana garu give his book to a king; to whom did he offer it; should I sell my gift for money and position | పోతన భాగవతం 1-13 |  |
| L063 | I am too attached to my family, what should I do; how to love my people without being bound | పోతన భాగవతం 1-199 | asked |

## conduct: duty, family, speech, food, how to live

| Record | Question | Place |  |
|---|---|---|---|
| S105 | who am I beyond my name, family and job; how did teachers ask who are you | ఉపదేశసాహస్రి గద్యం 1.9 నుంచి 1.13 | asked |
| S109 | why should I question; can I know the truth without inquiry; is thinking it through necessary | అపరోక్షానుభూతి 11 |  |
| S076 | does the company I keep matter; what is the first step to freedom; how does good company help | భజ గోవిందం 9 |  |
| Y003 | am I my caste, job or stage of life; who am I really; how can I be happy now | అష్టావక్ర గీత 1.5 | asked |
| Y006 | does my thinking make me bound or free; is it all in the mind | అష్టావక్ర గీత 1.11 | asked |
| U047 | who am I beyond waking, dream and sleep; what is turiya; what is the self | మాండూక్య ఉపనిషత్తు 7 |  |
| Y015 | why do I not see the truth; what does it mean to wake up; am I asleep even now | గౌడపాద కారిక 1.16 |  |
| Y016 | is this waking life like a dream; how do I know what is real; is something that comes and goes real | గౌడపాద కారిక 2.6 |  |
| N022 | if I am devoted can I stop my duties; should a devotee leave work and rules | నారద భక్తి సూత్రాలు 12 నుంచి 14 |  |
| N025 | are my friends pulling me down; how does bad company affect me; why do small bad habits grow | నారద భక్తి సూత్రాలు 43 నుంచి 45 |  |
| L056 | who is really doing my work; I feel proud of what I made | పోతన భాగవతం 1-18 |  |
| D020 | should I always tell the bitter truth; how to speak truth without hurting | మనుస్మృతి 4.138 |  |
| D019 | what does Hinduism say about honouring women; yatra naryastu pujyante | మనుస్మృతి 3.56 |  |
| D023 | does Manusmriti say women do not deserve freedom | మనుస్మృతి 9.3 |  |
| D022 | does Manusmriti have cruel caste laws; is Manusmriti casteist | మనుస్మృతి 8.270 |  |
| D048 | what dharma is common to everyone; which duties apply to all people | యాజ్ఞవల్క్య స్మృతి 1.122 |  |
| E038 | who will tell me the hard truth; how to know a real well wisher | విదుర నీతి 37.14, మహాభారతం ఉద్యోగ పర్వం | asked |
| E044 | what is heavier than the earth; what is faster than wind; mother and father | యక్ష ప్రశ్న 60, మహాభారతం వన పర్వం | asked |
| E049 | what is true friendship; should I stand by a friend in trouble | వాల్మీకి రామాయణం కిష్కింధకాండ 8.8 | asked |
| E002 | what are family bonds really like; are relationships permanent | అధ్యాత్మ రామాయణం అయోధ్యకాండ 4.23 | asked |
| T042 | does it matter if I am married or a monk; who belongs to Shiva | శివానంద లహరి 11 |  |
| N055 | what is the message of the Gita according to Aurobindo; how to work without wanting results | శ్రీ అరబిందో, గీతా వ్యాసాలు, గీత సందేశం, పుటలు 585, 586 |  |
| L039 | my friend forgot his promise, how do I tell him; how to advise someone in power | మారుతి శతకం 9 |  |
| L060 | I don't know enough, can I speak about scripture; how to teach with humility | పోతన భాగవతం 1-19 |  |
| L078 | is the story of Saraswati weeping before Potana garu true; did a king bury Potana garu's Bhagavatam | పోతన గారి గురించిన కథ, కాటుక కంటినీరు చాటువు |  |
| L032 | Telugu work on Kashi, Visvanatha; who wrote it; why is Kashi great; Maharshi Agastya and Vindhya | కాశీఖండం |  |
| L055 | Telugu work on Pandharpur, Panduranga Vitthala; who wrote it; Pundarika who served his parents; Nigama Sarma | పాండురంగ మాహాత్మ్యం |  |

## living: other questions of living

| Record | Question | Place |  |
|---|---|---|---|
| Y025 | is there anything in me that does not change; does awareness end; what stays the same through all my days | పంచదశి 1.7, తత్త్వవివేకం |  |
| Y027 | I am searching for something I already am; the story of the tenth man; what is the difference between hearing and knowing directly | పంచదశి 7.27, తృప్తిదీపం |  |
| Y007 | how can I stay steady when things rise and fall; the wave and the ocean; do gain and loss touch me | అష్టావక్ర గీత 7.2 |  |
| Y051 | where do I start; what are the doors to peace; what if I can do only one thing | యోగ వాసిష్ఠం, ముముక్షు ప్రకరణం, సర్గ 11, శ్లోకం 59 |  |
| U049 | what does the silence after Om mean; what does Om point to | మాండూక్య ఉపనిషత్తు 12 |  |
| N040 | why does everything trouble me; what is the root of all problems | ఉళ్ళదు నార్పదు 26 |  |
| L102 | can I trust how a person looks outside; why do people look good but turn out different | వేమన పద్యం, మేడి పండు చూడ |  |
| L026 | I have no children, is my life wasted; must I have a son to reach heaven | శ్రీకాళహస్తీశ్వర శతకం 28 |  |
| P022 | people keep hurting me, how do I stay steady; what does the earth teach | ఉద్ధవ గీత, భాగవతం 11.7.37 |  |
| P023 | why does waiting for someone hurt so much; how do I get peace when hopes fail | ఉద్ధవ గీత, భాగవతం 11.8.44 |  |
| D021 | what is dharma in simple terms; what are the ten marks of dharma | మనుస్మృతి 6.92 |  |
| E039 | what is the golden rule in Hinduism; how should I treat others | విదుర నీతి 39.57, మహాభారతం ఉద్యోగ పర్వం | asked |
| E037 | what habits hold me back from success; how to beat laziness and procrastination | విదుర నీతి 33.66, మహాభారతం ఉద్యోగ పర్వం | asked |
| E030 | what is the highest dharma in earning a living; can my job be dharma | మహాభారతం శాంతి పర్వం 254.6 | asked |
| E020 | where is ahimsa paramo dharma said; is non violence the highest dharma | మహాభారతం అనుశాసన పర్వం 116.25 |  |
| E062 | why do people come into our life and leave; how to bear separation | వాల్మీకి రామాయణం అయోధ్యకాండ 105.26 | asked |
| E048 | I have lost all motivation, how do I get up again | వాల్మీకి రామాయణం కిష్కింధకాండ 1.121 | asked |
| T011 | what is Lalita Sahasranama; which book is it from; who composed it | లలితా సహస్రనామం పూర్వపీఠిక 41, బ్రహ్మాండ పురాణం ఉత్తరఖండం | asked |
| T010 | how does Lalita Sahasranama begin; how is the goddess first named | లలితా సహస్రనామం 1 |  |
| V045 | what does the Gayatri mantra mean; which Veda is Gayatri from | ఋగ్వేదం 3.62.10, గాయత్రి |  |
| N015 | how does Madhvacharya read tat tvam asi; do all acharyas agree on it | తత్త్వమసి మీద మధ్వాచార్యుల వివరణ |  |
| N073 | something has upset me badly, how do I see it with faith | నవరత్నం 8, వల్లభాచార్యులు |  |
| N066 | have I been born many times before; I am tired of life after life | తిరువాచకం, శివపురాణం 26 నుంచి 31 పాదాలు |  |
| N018 | how do I drop the feeling of mine; what is the highest good for the soul | తిరువాయ్మొళి 1.2.3, నమ్మాళ్వార్ |  |
| N004 | can there be religion without kindness; what is the root of dharma | బసవణ్ణ వచనం 247, దయవిల్లద ధర్మ |  |
| N070 | what is dharma in one line for Goswami Tulsidas; is helping others the best religion | రామచరితమానస్ ఉత్తరకాండ, దోహా 40, 41 మధ్య | asked |
| N057 | why can no one describe Brahman; what is the salt doll story | శ్రీ రామకృష్ణ కథామృతం, విద్యాసాగరుడి ఇంట్లో, 5 ఆగస్టు 1882 | asked |
| N074 | am I divine; what did Swami Vivekananda say about the soul | వివేకానంద, రాజయోగం, పతంజలి సూత్రం 2.25 వివరణ |  |
| N075 | how should we see other religions; what did Swami Vivekananda say in Chicago | వివేకానంద చికాగో స్వాగత ప్రసంగం, 11 సెప్టెంబర్ 1893 |  |
| L028 | will I survive if I don't please powerful people; who will feed me; must I depend on bosses | శ్రీకాళహస్తీశ్వర శతకం 92 |  |
| L016 | what makes a person worthy; is it all right to lie; what is good character | దాశరథీ శతకం 99, భక్త రామదాసు గారు |  |
| L104 | does being good pay; where does victory come from; is kindness worth it | వేంకటేశ శతకం 2 |  |
| L061 | what makes a human life worthwhile; what should a person do every day | పోతన భాగవతం 1-14 |  |
| P090 | why is a human birth special; what is a human life for | భాగవతం 11.9.28 |  |

## stotra: stotras, temples, satakams

| Record | Question | Place |  |
|---|---|---|---|
| S120 | Kanakadhara Stotram; how it came | మాధవీయ శంకర దిగ్విజయం 4.23-30 | asked |
| T009 | Kanakadhara Stotram; who is Lakshmi in it | కనకధారా స్తోత్రం 9, 10, 11 |  |
| P044 | the Mother in all beings; Lakshmi, consciousness | దేవీ మాహాత్మ్యం, 5వ అధ్యాయం |  |
| T002 | Dakshinamurti Stotram, first verse | దక్షిణామూర్తి స్తోత్రం 1, 10 |  |
| S121 | Dakshinamurti Stotram; commentary | మానసోల్లాసం 1.4, 1.8-13, 1.30, సురేశ్వరాచార్యులు గారు |  |
| V021 | Sri Rudram, Namakam; meaning | తైత్తిరీయ సంహిత 4.5.1-11 |  |
| U069 | he lives in every being; all faces are his | శ్వేతాశ్వతర ఉపనిషత్తు 3.11 |  |
| P076 | Srikalahasti temple; in the purana | స్కంద పురాణం, వేంకటాచల మాహాత్మ్యం 30.11-14, 32 |  |
| R001 | Srikalahasti temple; spider, snake, elephant; Vayu | శ్రీకాళహస్తి స్థల పురాణం 3, 28, 29 |  |
| R004 | Kannappa | పెరియ పురాణం, కన్నప్ప నాయనార్ 161-180 |  |
| L022 | devotion without learning | శ్రీకాళహస్తీశ్వర శతకం 13, ధూర్జటి గారు |  |
| R005 | Srikalahasti temple; history | శాసనాలు: రాజరాజ చోళుడు 1008, కృష్ణదేవరాయలు 1516 |  |
| R002 | history of a small village temple; nothing on the internet | ఆంధ్రప్రదేశ్ దేవాదాయ చట్టం 30 of 1987, సెక్షన్లు 1, 43, 46 |  |
| L013 | should I leave prayer for old age; will I remember God when I die | దాశరథీ శతకం 16, భక్త రామదాసు గారు |  |
| L090 | I have family, money and prayers but no peace; can I be happy without peace of mind | త్యాగరాజ కీర్తన, శాంతము లేక సౌఖ్యము లేదు |  |
| U036 | what prayer do teacher and student say together; meaning of saha navavatu | కఠ ఉపనిషత్తు 2.3.19, శాంతి మంత్రం |  |
| N005 | I am poor, I cannot build a temple or give much, what can I offer | బసవణ్ణ వచనం, ఉళ్ళవరు శివాలయ |  |
| N008 | what is the best prayer for the whole world; how should I think of bad people | జ్ఞానేశ్వరి 18వ అధ్యాయం, పసాయదానం 2 | asked |
| N009 | may everyone get what they wish; prayer for all beings | జ్ఞానేశ్వరి 18వ అధ్యాయం, పసాయదానం 3 | asked |
| L029 | Telugu satakam of Srikalahasti, Shiva (Srikalahastiswara); who wrote it | శ్రీకాళహస్తీశ్వర శతకం |  |
| L017 | Telugu satakam of Bhadrachalam, Sri Rama; who wrote it | దాశరథీ శతకం |  |
| L045 | Telugu satakam of Dharmapuri (Telangana), Lakshmi Narasimha; who wrote it | నరసింహ శతకం |  |
| L046 | Telugu satakam of Simhachalam, Varaha Narasimha; who wrote it | సింహాద్రి నారసింహ శతకం |  |
| L005 | Telugu satakam of Srikakulam village in Krishna district, Andhra Maha Vishnu; who wrote it | ఆంధ్రనాయక శతకం |  |
| L003 | why is God silent even about his own temple; can I question or scold God | ఆంధ్రనాయక శతకం 8 |  |
| L082 | Telugu satakam of Shiva as Sarvesvara, sung in the Srisailam region; who wrote it | సర్వేశ్వర శతకం |  |
| L114 | Telugu satakam of Basaveswara, seen as Shiva's Nandi (Virashaiva tradition); who wrote it | వృషాధిప శతకం |  |
| L035 | Telugu satakam of Sri Krishna (no single temple named); who wrote it | కృష్ణ శతకం |  |
| L033 | I feel I have no one; who is mine; a small prayer to Krishna a child can learn | కృష్ణ శతకం 2 |  |
| L040 | Telugu satakam of Hanuman (no single temple named); who wrote it | మారుతి శతకం |  |
| L001 | Telugu satakam of Tirumala, Venkateswara and Alamelumanga; who wrote it | శ్రీ |  |
| L106 | Telugu satakam of Tirumala, Venkateswara (good conduct verses); who wrote it | వేంకటేశ శతకం |  |
| L112 | Telugu satakam of Vontimitta (Kadapa), Kodandarama; who wrote it | ఒంటిమిట్ట రఘువీర శతకం |  |
| L038 | Telugu satakam of Pithapuram, Shiva as Kukkutesvara; who wrote it | కుక్కుటేశ్వర శతకం |  |
| L109 | Telugu satakam of Kashi, Visvanatha; who wrote it | విశ్వనాథ శతకం |  |
| L049 | Telugu satakam of Narayana (Vishnu), no single temple named; who wrote it | నారాయణ శతకం |  |
| L018 | Telugu satakam of Krishna as Devakinandana, no single temple named; who wrote it | దేవకీనందన శతకం |  |
| L103 | Telugu satakam of Vemulavada, Rajarajesvara; who wrote it | వేములవాడ రాజరాజేశ్వర శతకం |  |
| L031 | Telugu satakam of Draksharama, Bhimesvara; who wrote it | దాక్షారామ భీమేశ్వర శతకం |  |
| L075 | I am anxious whether my wish will come true; does God let down those who trust; prayer for marriage | పోతన భాగవతం 10 పూర్వభాగం 1744 | asked |
| L083 | Telugu work on Srikalahasti temple, Shiva; who wrote it; Kannappa story; why the name Kalahasti | శ్రీకాళహస్తి మాహాత్మ్యం |  |
| L012 | Telugu work on Draksharama temple, Bhimesvara; who wrote it; why Maharshi Veda Vyasa left Kashi | భీమేశ్వర పురాణం |  |

## shiva: Shiva in every text

A long store: the question, the name or story, and its record. For "who is Shiva" begin with the topic gods above.

### Shiva in vedas.md

| Record | Question | Name or story |
|---|---|---|
| V002 | Why did the gods put their fierce forms together to make one god; how did he become lord of animals? | ఐతరేయ బ్రాహ్మణం 3.33, 3.34 |
| V003 | What does the Atharvaveda say about Rudra and illness; does he both send disease and take it away? | అథర్వవేదం: ఇంకొన్ని చోట్లు |
| V004 | Who are Bhava and Sharva with a thousand eyes; what do people ask them to free them from? | అథర్వవేదం 4.28, భవ శర్వుల సూక్తం |
| V005 | Is Rudra present in fire, water and plants; who made all these worlds, as the Atharvaveda tells it? | అథర్వవేదం 7.87, అగ్నిలో ఉన్న రుద్రుడు |
| V006 | How do people ask Bhava and Sharva not to harm their family and cattle? | అథర్వవేదం 11.2, భవ శర్వ రుద్ర సూక్తం |
| V007 | Can I bow to Rudra while coming, going, standing or sitting; at what times of day is he greeted? | అథర్వవేదం 11.2.15, 16, నిలబడ్డా కూర్చున్నా నమస్కారం |
| V008 | Who is called Varuna, Rudra and Mahadeva all at once in the Atharvaveda hymn to the sun? | అథర్వవేదం 13.4.4, 'స రుద్రః స మహాదేవః' |
| V009 | Where did the verses of the Nilarudra Upanishad come from? | అథర్వవేదం పైప్పలాద శాఖ, నీలరుద్రం మూలం |
| V010 | Which god guards each direction for the Vratya; who stands in the east, below and above? | అథర్వవేదం 15.5, వ్రాత్య కాండలో ఏడు పేర్లు |
| V011 | Which eight forms of Rudra are given water in the daily tarpana; are their wives and sons included? | బౌధాయన ధర్మసూత్రం, రుద్ర తర్పణం |
| V012 | To which nine names are offerings made in the Shulagava rite? | పారస్కర, హిరణ్యకేశి గృహ్యసూత్రాలు, శూలగవం |
| V013 | What do the shrauta ritual books ask of Rudra; is there a prayer for freedom from fear and medicine for people and animals? | శ్రౌతసూత్రాలు |
| V014 | Which twelve names of Rudra are used in the household offering; is Shiva already one of those names? | ఆశ్వలాయన గృహ్యసూత్రం, శూలగవం |
| V015 | Do the later parts of the Baudhayana Grihya Sutra describe how to worship Shiva, Skanda and Narayana? | బౌధాయన గృహ్య శేష (పరిశిష్ట) సూత్రం, మహాదేవ పూజ |
| V016 | How did the thousand eyed god get eight names from Prajapati in the Kaushitaki Brahmana; which name goes with food or the moon? | కౌషీతకి (శాంఖాయన) బ్రాహ్మణం, ఎనిమిది పేర్లు |
| V017 | Where does the Veda say Rudra is one, without a second; what do the mouse and Ambika have to do with him? | తైత్తిరీయ సంహిత 1.8.6, త్ర్యంబక హోమం |
| V018 | What happened when the gods left Rudra out of the sacrifice; is he also lord of the house site and the north? | తైత్తిరీయ సంహిత: ఇంకొన్ని చోట్లు |
| V019 | Why does Sri Rudram begin by bowing to Rudra's anger and arrow; does he have a body that causes no fear? | శ్రీరుద్రం నమకం, మొదటి అనువాకం |
| V020 | What is the Chamakam asking for; is it about Shiva, and when is it recited? | చమకం |
| V022 | How is Rudra's kind form like a medicine for everyone every day? | శ్రీరుద్రం నమకం, పదో అనువాకం |
| V023 | What are Rudra's two bodies; is Agni the same as Rudra? | తైత్తిరీయ సంహిత 5.7.3, రెండు శరీరాలు |
| V024 | Who was asked to break the three cities of copper, silver and gold; what did Rudra get in return? | తైత్తిరీయ సంహిత 6.2.3, మూడు పురాలు |
| V025 | Which mantra bows to the Rudra who is in fire, water, plants and all the worlds? | 'యో రుద్రో అగ్నౌ యో అప్సు' మంత్రం |
| V026 | Is there anything like Sri Rudram in other branches of the Krishna Yajurveda? | మైత్రాయణీ, కాఠక సంహితల్లో శతరుద్రీయం |
| V027 | Is the Shatarudriya found in the Kapishthala Katha branch, or is that not confirmed? | కపిష్ఠల కఠ సంహితలో శతరుద్రీయం |
| V037 | How do I pray for my village to stay healthy, people and animals both; who is Kapardi? | ఋగ్వేదం 1.114, రుద్ర సూక్తం |
| V038 | I am afraid of God's anger falling on my parents and children; what prayer asks Rudra not to hurt them? | ఋగ్వేదం 1.114, 'మా నో వధీః పితరం' |
| V039 | Who is the god with soothing medicines, lord of songs and sacrifice; what do people ask him for? | ఋగ్వేదం 1.43, రుద్రుడు వైద్యుడు |
| V040 | How many times is Rudra named in the Rigveda; how many full hymns are his? | ఋగ్వేదం: మొత్తం మీద రుద్రుడు |
| V042 | Is there anything stronger than Rudra; what does he carry and wear while protecting the world? | ఋగ్వేదం 2.33, రుద్ర సూక్తం |
| V043 | Which Rigveda verse tells Agni that he is Rudra; what else is Agni called there? | ఋగ్వేదం 2.1.6, 'అగ్నీ, నువ్వే రుద్రుడివి' |
| V046 | Who is the master of all medicines; for what does the verse tell us to worship Rudra with his bow and arrow? | ఋగ్వేదం 5.42.11, మందులకి అధిపతి |
| V047 | How do I ask for healing and to be freed from the sin I have done; who are Soma and Rudra together? | ఋగ్వేదం 6.74, సోమారుద్ర సూక్తం |
| V048 | What does the hymn say of Rudra's weapon and his thousand medicines; how do people ask him to spare their children and grandchildren? | ఋగ్వేదం 7.46, రుద్ర సూక్తం |
| V049 | What does the Tryambaka mantra mean; what does its picture of the ripe cucumber ask for? | ఋగ్వేదం 7.59.12, త్ర్యంబక మంత్రం |
| V050 | Which peace prayer asks Rudra to bring us good along with his Rudras? | ఋగ్వేదం 7.35.6, శాంతి సూక్తం |
| V052 | Does the Rigveda use the word Shiva for Rudra; what did that word mean there? | ఋగ్వేదం 10.92.9, 'శివ' అనే మాట రుద్రుడికి |
| V053 | Who drank poison with Rudra from one cup; who is the long haired sage Keshi? | ఋగ్వేదం 10.136.7, కేశి సూక్తం |
| V054 | Who bends the bow for Rudra; what does the goddess of speech say about herself? | ఋగ్వేదం 10.125.6, వాక్ సూక్తం (దేవీ సూక్తం) |
| V059 | Is Rudra named in the Samaveda; who is the Rudra called king of the sacrifice there? | సామవేదం, రుద్రుడి పేరు ఉన్న మంత్రాలు |
| V060 | Why does Rudra get the leftover share of the sacrifice; who calls him Sharva and who calls him Bhava? | శతపథ బ్రాహ్మణం 1.7.3, మిగిలిన భాగం ఆయనది |
| V061 | Why did Rudra shoot Prajapati with an arrow in the Shatapatha Brahmana; who asked him to do it? | శతపథ బ్రాహ్మణం 1.7.4, ప్రజాపతిని కొట్టడం |
| V062 | Why are these offerings to Rudra called Tryambaka; who is Ambika to him? | శతపథ బ్రాహ్మణం 2.6.2, త్ర్యంబక హవిస్సు |
| V064 | How did Rudra get his name from crying as a newborn; what eight names did Prajapati give him? | శతపథ బ్రాహ్మణం 6.1.3, ఎనిమిది పేర్లు |
| V065 | How was the hundred headed Rudra born from tears; why was the Shatarudriya offering first made? | శతపథ బ్రాహ్మణం 9.1.1, శతరుద్రీయం ఎందుకు |
| V066 | What share is given to Rudra and his sister Ambika; which animal is his? | శుక్ల యజుర్వేదం 3.57, రుద్రుడి భాగం |
| V067 | Is there a Tryambaka mantra for marriage, for finding a husband; what does it ask about leaving one's parents' home? | శుక్ల యజుర్వేదం 3.60, త్ర్యంబక మంత్రం |
| V068 | Which Yajurveda mantra calls someone Shiva by name and asks him not to hurt me? | శుక్ల యజుర్వేదం 3.63, 'శివో నామాసి' |
| V069 | Where in the Shukla Yajurveda are the 66 mantras to Rudra; what do Shambhu, Shankara and Shiva mean? | శుక్ల యజుర్వేదం, శతరుద్రీయం |
| V071 | My mind keeps running far away; how do I pray for good thoughts; is the Shiva Sankalpa hymn about Shiva? | శివసంకల్ప సూక్తం |
| V072 | Which names of Rudra receive separate offerings in chapter 39 of the Shukla Yajurveda? | శుక్ల యజుర్వేదం 39, రుద్రుడి పేర్లకి ఆహుతులు |
| V073 | What does the Ishana mantra say about the lord of all learning and all beings; what are the five Panchabrahma mantras? | తైత్తిరీయ ఆరణ్యకం, పంచబ్రహ్మ మంత్రాలు |
| V074 | What is the Rudra Gayatri asking for; how do I pray to Mahadeva to guide my mind? | తైత్తిరీయ ఆరణ్యకం, రుద్ర గాయత్రి |
| V075 | Which mantra says that all this is Rudra, and that the Purusha too is Rudra? | తైత్తిరీయ ఆరణ్యకం, 'సర్వో వై రుద్రః' |
| V076 | Who is the golden armed one, husband of Ambika and Uma? | తైత్తిరీయ ఆరణ్యకం, 'నమో హిరణ్యబాహవే' |
| V077 | What does the Taittiriya Brahmana call Rudra, and what does it ask him about our animals? | తైత్తిరీయ బ్రాహ్మణం |
| V078 | Which god is called the hunter, and how did a song make him lord of village and wild animals? | సామవేద బ్రాహ్మణం, మార్గీయవ సామం |

### Shiva in upanishads.md

| Record | Question | Name or story |
|---|---|---|
| U001 | Which beads can be used for a japa mala, are rudraksha beads among them; who asked about the mala? | అక్షమాలికా ఉపనిషత్తు |
| U002 | Whom does a seeker worship if he wants to reach Brahma's world? | అమృతనాద ఉపనిషత్తు |
| U005 | What did Shiva on Kailasa say about himself when Bhusunda asked; where do all beings finally go? | భస్మజాబాల ఉపనిషత్తు |
| U006 | Which gods are the rulers among the gods, and who created them; are Rudra and Ishana in that list? | బృహదారణ్యక ఉపనిషత్తు 1.4.11 |
| U011 | Who are the eleven Rudras, as Maharshi Yajnavalkya explains; why are they called Rudras? | బృహదారణ్యక ఉపనిషత్తు 3.9.4 |
| U017 | Which element came from which face of Shiva; is there anything not filled by Shiva and Shakti? | బృహజ్జాబాల ఉపనిషత్తు |
| U018 | If human life is seen as a sacrifice, whose share is the middle part of life; why are the life breaths called Rudras? | ఛాందోగ్య ఉపనిషత్తు 3.16.3 |
| U025 | Why is Shiva called Dakshinamurti, the south facing one; how did Maharshi Markandeya live so long? | దక్షిణామూర్తి ఉపనిషత్తు 19 |
| U026 | Is Ganapati the same as Brahma, Vishnu and Rudra; how is he greeted as the son of Shiva? | గణపతి ఉపనిషత్తు (గణపత్యథర్వశీర్షం) |
| U027 | Where did the Hamsa teaching come from, and who first told it? | హంస ఉపనిషత్తు |
| U029 | What does the Jabala Upanishad say Rudra teaches in Avimukta; which chant does Maharshi Yajnavalkya name for immortality? | జాబాల ఉపనిషత్తు 1, 3 |
| U030 | Where do yogis see Shiva, as the Jabala Darshana Upanishad tells it; what does it say images were made for? | జాబాలదర్శన ఉపనిషత్తు 4.59 |
| U031 | Why is Shiva called Pashupati; who are the pashus, and how does the Lord himself become a bound soul? | జాబాలి ఉపనిషత్తు |
| U032 | How should I picture Shiva when I meditate on him; what does one reach by it? | కైవల్య ఉపనిషత్తు 7 |
| U033 | What do the three lines of vibhuti stand for; which deity belongs to each line? | కాలాగ్నిరుద్ర ఉపనిషత్తు |
| U037 | Is the Katharudra Upanishad about Rudra or about sannyasa; who teaches the knowledge of Brahman in it? | కఠరుద్ర ఉపనిషత్తు |
| U041 | Who told Indra that the mysterious yaksha was Brahman; who is Uma Haimavati? | కేన ఉపనిషత్తు 3.12 (ఉమా హైమవతి) |
| U042 | Who was born from Narayana's forehead with three eyes and a trident? | మహా ఉపనిషత్తు |
| U044 | What are the five mantras of Shiva's five faces, Sadyojata to Ishana; who is saluted as truth itself, whose form is the universe? | మహానారాయణ ఉపనిషత్తు, 17 నుంచి 23 అనువాకాలు |
| U045 | How do Brahma, Vishnu and Rudra relate to the three gunas; are the three really one? | మైత్రాయణి ఉపనిషత్తు (తమస్సు భాగం రుద్రుడు) |
| U046 | Are Shiva, Vishnu, Narayana and Indra all names of the one Self? | మైత్రాయణి ఉపనిషత్తు 6.8 |
| U048 | What is the fourth state beyond waking, dream and deep sleep; can the Self be seen or thought about? | మాండూక్య ఉపనిషత్తు 7, 12 |
| U050 | Which Upanishads are called Shaiva, and which Veda does each belong to; are there fourteen or fifteen? | శైవ ఉపనిషత్తుల జాబితా (పేర్లు, ఏ వేదం) |
| U053 | What does the Narayana Upanishad say about Shiva; was Rudra born from Narayana? | నారాయణ ఉపనిషత్తు 1, 2 |
| U054 | Who saw blue throated Rudra coming down from the sky to the earth? | నీలరుద్ర ఉపనిషత్తు 1 |
| U055 | By which of Shiva's names is Narasimha called? | నృసింహతాపిని ఉపనిషత్తు |
| U056 | Where in my heart is Shiva; where should someone who wants liberation look for him? | పంచబ్రహ్మ ఉపనిషత్తు 35 |
| U057 | Who is the real doer of all sacrifices; who is always watching as witness of everything? | పాశుపతబ్రహ్మ ఉపనిషత్తు |
| U058 | Is prana, the life breath, the same as Rudra, Indra and the sun? | ప్రశ్న ఉపనిషత్తు 2.9 |
| U060 | Which mantra did Shiva chant in Varanasi in this Upanishad; what boon did Rama give him? | రామోత్తరతాపిని ఉపనిషత్తు |
| U061 | Who is the god present in all the gods; what did Maharshi Shuka learn about Rudra and Uma? | రుద్రహృదయ ఉపనిషత్తు 4 |
| U062 | How did rudraksha come into being; are rudraksha beads really Shiva's tears? | రుద్రాక్షజాబాల ఉపనిషత్తు 3 |
| U063 | Are Brahma, Vishnu and Rudra one supreme Brahman; who took the form of Dattatreya? | శాండిల్య ఉపనిషత్తు, మూడో అధ్యాయం |
| U064 | Which god among Brahma, Vishnu and Rudra does the Sharabha Upanishad say to meditate on; what is the Sharabha and Narasimha story? | శరభ ఉపనిషత్తు 7, 30, 31 |
| U065 | Whom did the sage Atreya question on Kailasa; what did he ask about people who cannot reach the yoga of knowledge? | శివోపనిషత్తు |
| U066 | What are the four mahavakyas, and who taught them to Maharshi Shuka? | శుకరహస్య ఉపనిషత్తు |
| U067 | Is there only one Rudra ruling the worlds; who creates, protects and takes back everything? | శ్వేతాశ్వతర ఉపనిషత్తు 3.2 |
| U068 | I am afraid of Rudra's fierce form; does he have a gentle one; how do I pray to be seen by it? | శ్వేతాశ్వతర ఉపనిషత్తు 3.5, 3.6 |
| U070 | What was there before day and night, before being and nonbeing; what does one find by knowing the most subtle Shiva? | శ్వేతాశ్వతర ఉపనిషత్తు 4.14, 4.18 |
| U071 | I am frightened; how do I ask Rudra to protect me always? | శ్వేతాశ్వతర ఉపనిషత్తు 4.21 |
| U072 | What is maya, and who controls it? | శ్వేతాశ్వతర ఉపనిషత్తు 4.10, 6.7 |
| U080 | Is everything in the universe Rudra, even what is born and being born? | మహానారాయణ ఉపనిషత్తు, 24వ అనువాకం |
| U081 | What did Shiva teach his son Kumara about consciousness and being free while alive; what experience of the Self does he describe? | తేజోబిందు ఉపనిషత్తు |
| U082 | What does the name Tryambaka mean in the Tripuratapini Upanishad; where is the Mrityunjaya mantra explained along with Shiva and Shakti? | త్రిపురాతాపిని ఉపనిషత్తు |
| U083 | What did the Sun god tell the brahmin Trishikhi; does one Shiva appear as all these forms? | త్రిశిఖిబ్రాహ్మణ ఉపనిషత్తు |
| U084 | Is my body a temple of Shiva; who taught Brahma the way to liberation? | యోగశిఖ ఉపనిషత్తు |
| U085 | Which form of Shiva is meditated on in the fire, air and space parts of the body? | యోగతత్త్వ ఉపనిషత్తు |

### Shiva in shankara.md

| Record | Question | Name or story |
|---|---|---|
| S034 | Is the world really outside me or inside me; why is the world like a city seen in a mirror or a dream? | దక్షిణామూర్తి స్తోత్రం (దక్షిణామూర్తి అష్టకం) |
| S035 | Whose name is Om; by whose light does everything shine, and who is the Dakshinamurti inside us? | దక్షిణామూర్తి వర్ణమాలా స్తోత్రం |
| S036 | If I am not earth, water, fire or the senses, what am I; what is left after saying not this to everything? | దశశ్లోకీ |
| S037 | What do the letters of Namah Shivaya stand for; how is Shiva described with the letter na? | శివ పంచాక్షర స్తోత్రం |
| S038 | Which Shiva hymn has every line ending in Namah Shivaya; how does the twenty eight verse garland praise Shiva? | శివ పంచాక్షర నక్షత్రమాలా స్తోత్రం |
| S039 | Which prayer asks Shiva's pardon for mistakes from the womb to old age; how do I ask Shiva to forgive my wrongs? | శివ అపరాధ క్షమాపణ స్తోత్రం |
| S040 | Which hymns describe Shiva from hair to feet and from feet to hair; what do Shiva's locks and Ganga look like? | శివ కేశాది పాదాంత, పాదాది కేశాంత వర్ణన స్తోత్రాలు |
| S041 | I am helpless and afraid, how do I call Shiva by his names; who will save me from the forest of worldly sorrow? | శివ నామావళ్యష్టకం |
| S042 | Which hymn repeats that your two feet are my refuge, Samba Sadashiva; why does the poet speak of Shiva's qualities? | సువర్ణమాలా స్తుతి |
| S043 | Can I do puja only in my mind; how should I picture Mrityunjaya sitting in Kailash? | మృత్యుంజయ మానసిక పూజా స్తోత్రం |
| S044 | Who is Kalabhairava, the lord of Kashi; how is Kalabhairava described in his hymn? | కాలభైరవాష్టకం |
| S045 | What does the half woman, half man form of Shiva look like; how do I greet Shiva and the Mother together? | అర్ధనారీశ్వర స్తోత్రం |
| S046 | Which prayer praises Shiva and Parvati together as a couple; how are the embracing pair described in the Uma Maheshwara hymn? | ఉమామహేశ్వర స్తోత్రం |
| S047 | Can Shiva do anything without Shakti; what does the first verse of Soundarya Lahari tell the Mother? | సౌందర్య లహరి |
| S048 | Does Shiva have a beginning or an end; what is the Shiva light that mind and words cannot reach? | శివ భుజంగం |
| S049 | Where is the real Kashi, outside or inside me; who are Bhavani and Shiva inside my own body? | కాశీ పంచకం |
| S050 | I have no time for puja, can my daily work be worship; how are sleep, walking and talking offered to Shiva? | శివ మానస పూజ |
| S051 | Where did this world come from and where will it go in the end; is everything moving and unmoving a form of Shiva? | వేదసార శివ స్తోత్రం |
| S052 | Am I Shiva's servant, his part, or Shiva himself; who met Adi Shankaracharya on the Kashi road dressed as a Chandala? | మనీషా పంచకం |
| S117 | Do I have to become a monk to reach Shiva; who will carry my burdens if I give him my heart? | శివానంద లహరి, ఎవరైనా సరే |
| S118 | Do I get mukti only after death, or here itself; how do worship, singing, good company and meditation give four kinds of mukti? | శివానంద లహరి |
| S119 | What is bhakti, really; how should my mind go to God and stay there, like a needle to a magnet? | శివానంద లహరి, భక్తి అంటే ఏమిటి |

### Shiva in vedanta-yoga.md

| Record | Question | Name or story |
|---|---|---|
| Y032 | What do the Pashupata and Shaiva schools teach about God, the soul and bondage; does God's action depend on our karma? | సర్వదర్శన సంగ్రహం, శైవ అధ్యాయాలు |

### Shiva in epics.md

| Record | Question | Name or story |
|---|---|---|
| E001 | Did Rama worship Shiva before building the bridge; who installed the Shiva of Rameshwaram? | అధ్యాత్మ రామాయణం: రామేశ్వర శివుడి ప్రతిష్ఠ |
| E008 | Are Shiva and Vishnu different; what did Maharshi Markandeya see when he looked at Hari and Hara? | హరివంశం: హరిహర స్తోత్రం |
| E011 | Whom did Ashwatthama pray to before attacking the Pandava camp at night; by which names did he praise Shiva? | మహాభారతం, సౌప్తికపర్వం: అశ్వత్థామ శివ స్తుతి |
| E013 | What did Upamanyu tell Krishna about where Brahma, Vishnu and Rudra came from? | మహాభారతం, అనుశాసనపర్వం: ఉపమన్యుడు కృష్ణుడికి చెప్పిన శివ మహిమ |
| E014 | What did Krishna tell Yudhishthira about Mahadeva; what happened to the sacrifice that left out Shiva's share? | మహాభారతం, సౌప్తికపర్వం: కృష్ణుడు యుధిష్ఠిరుడికి మహాదేవుడి గురించి |
| E015 | How did Shiva's thousand and eight names reach Yudhishthira; who taught them to Krishna? | మహాభారతం, అనుశాసనపర్వం: శివ సహస్రనామం |
| E016 | How did Shiva burn the three cities with one arrow; who drove his chariot, and what was the arrow? | మహాభారతం, కర్ణపర్వం: త్రిపుర దహనం |
| E017 | Why did Arjuna ask Shiva to forgive him; who was the hunter that fought Arjuna? | మహాభారతం, వనపర్వం: కిరాతుడి రూపంలో శివుడు, అర్జునుడు |
| E018 | Did Krishna and Arjuna pray to Shiva together; why did the two of them want to please him? | మహాభారతం, ద్రోణపర్వం: కృష్ణుడు, అర్జునుడు కలిసి చేసిన శివ స్తుతి |
| E021 | What does Krishna say about anyone being above Mahadeva; what are Shiva's two forms? | మహాభారతం, అనుశాసనపర్వం: రుద్రుడి గురించి కృష్ణుడు |
| E022 | Why is Shiva called Shiva; what does he wish for people? | మహాభారతం, అనుశాసనపర్వం: "శివుడు" అన్న పేరు ఎందుకు |
| E025 | Who did Arjuna see on the battlefield, and what did Maharshi Veda Vyasa tell him; is Rudra also Agni, Indra and Vayu? | మహాభారతం, ద్రోణపర్వం: వేదవ్యాస మహర్షి అర్జునుడికి చెప్పిన రుద్రుడి మాట |
| E032 | What did Maharshi Dadhichi tell Daksha about a sacrifice without Rudra; how did Daksha pray after his sacrifice was wrecked? | మహాభారతం, శాంతిపర్వం: దక్షయజ్ఞం |
| E033 | If I follow Shiva, am I also following Vishnu; what did Hari tell Rudra about the two of them? | మహాభారతం, శాంతిపర్వం: హరి, హరుడు ఒకటే |
| E050 | How did Ravana get his name; what happened when he tried to lift Kailasa? | వాల్మీకి రామాయణం: రావణుడు, కైలాసం |
| E052 | How did Kama lose his body; what happened when he disturbed Shiva's penance? | వాల్మీకి రామాయణం: కాముడిని కాల్చిన శివుడు |
| E055 | Why did Shiva carry Ganga on his head; what did he promise Bhagiratha? | వాల్మీకి రామాయణం: గంగని తల మీద మోసిన శివుడు |
| E056 | Who asked Shiva to take the poison in the Ramayana; how did he take it when the gods were afraid? | వాల్మీకి రామాయణం: హాలాహలం |
| E058 | Whose bow was it at Sita's swayamvara; how did Shiva's bow come to Janaka's family? | వాల్మీకి రామాయణం: శివధనుస్సు |
| E064 | What did Shiva say to Rama after Ravana's death; who showed Rama his father Dasharatha again? | వాల్మీకి రామాయణం: రాముడితో మాట్లాడిన మహేశ్వరుడు |
| E065 | What did Rama tell Sita about Mahadeva at the seashore; does Maharshi Valmiki here say Rama worshipped a linga? | వాల్మీకి రామాయణం: సేతువు దగ్గర మహాదేవుడి అనుగ్రహం |

### Shiva in puranas.md

| Record | Question | Name or story |
|---|---|---|
| P001 | On which day is the Shivaratri vow kept; what did Agni tell Vasishtha should be done then? | అగ్నిపురాణం: శివరాత్రి వ్రతం |
| P007 | What did Vishnu say at the end of Daksha's sacrifice; are Brahma, Vishnu and Shiva one self? | భాగవతం 4.2 నుంచి 4.7: దక్షయజ్ఞం |
| P008 | Why did Shiva drink the halahala poison; who begged him to save the three worlds in the Bhagavata? | భాగవతం 8.7: హాలాహలం |
| P011 | What did Shiva tell Maharshi Markandeya; why does he honour people who see no difference between him, Vishnu and Brahma? | భాగవతం 12.10: మార్కండేయ మహర్షి దగ్గరికి వచ్చిన శివుడు |
| P015 | What happened when Shiva saw Vishnu as Mohini; did he regain control of himself? | భాగవతం 8.12: మోహిని |
| P017 | Does the Bhagavata call Shiva a devotee of Vishnu; what does it say of its own place among the Puranas? | భాగవతం 12.13: వైష్ణవుల్లో శంభువు |
| P018 | Who taught the Prachetas a hymn to Vishnu; what kind of person does Shiva say is dear to him? | భాగవతం 4.24: రుద్ర గీతం |
| P019 | How does Maharshi Shuka describe Shiva with Shakti and the three gunas; what are the three kinds of ego? | భాగవతం 10.88: శివుడు, శక్తి, మూడు గుణాలు |
| P027 | How is Mahadeva saluted in the Bhavishya Purana; which names of Shiva are used in that vow? | భవిష్యపురాణం: మహాదేవుడికి నమస్కారం |
| P028 | How is the Shiva who destroyed Daksha's sacrifice described in the Brahma Purana; does he give boons at that holy place? | బ్రహ్మపురాణం: దక్షయజ్ఞం |
| P029 | What is Ekamra Kshetra; who made the Bindu Sarovar lake there, in a place likened to Kashi? | బ్రహ్మపురాణం: ఏకామ్ర క్షేత్రం (భువనేశ్వర్) |
| P030 | Who gave eight names to the crying Nilalohita; how does Brahma praise Shiva in the Nilakantha story? | బ్రహ్మాండపురాణం: ఎనిమిది పేర్లు, నీలకంఠుడి స్తుతి |
| P031 | How did Himalaya praise Shiva; is Shiva himself the creator, protector and destroyer in that hymn? | బ్రహ్మవైవర్తపురాణం: హిమాలయుడు చేసిన శివ స్తోత్రం |
| P032 | What did Shiva say when he praised the Goddess; who gave Gauri to Shiva? | దేవీ భాగవతం: దేవి ముందు శివుడు |
| P033 | Which great vow did Gauri ask Shiva about; where does the Garuda Purana explain how to keep Shivaratri? | గరుడపురాణం: శివరాత్రి వ్రతం |
| P034 | Is the guru the same as Shiva; what did Shiva tell Parvati about the guru? | గురుగీత |
| P038 | Which Purana tells how the Goddess brought Shiva back from penance to love and family life; is Sati's story in it? | కాళికాపురాణం (ఉపపురాణం) |
| P039 | Can I know God through penance, charity and rituals alone; what does Shiva say about devotion in the Ishvara Gita? | కూర్మపురాణం: ఈశ్వర గీత |
| P040 | What does the word linga really mean; if Shiva has no mark, what is his linga? | లింగపురాణం: అలింగుడు శివుడు |
| P041 | What did the linga of light before Brahma and Vishnu look like; did it have a beginning or end? | లింగపురాణం: వెలుగుల లింగం |
| P042 | Is there a list of the Puranas that place Shiva at the centre? | శివుడికి ఎక్కువ చోటు ఇచ్చే పురాణాలు: జాబితా |
| P043 | What eight names did Brahma give the crying child Rudra? | మార్కండేయపురాణం: రుద్రుడి ఎనిమిది పేర్లు |
| P045 | Whom did the gods run to in fear of the Tripura demons; how did they praise the remover of fear? | మత్స్యపురాణం: త్రిపుర భయంతో దేవతల స్తుతి |
| P046 | Is the Shiva linga also Vishnu's form; what does the Narada Purana say about people who separate the two? | నారదపురాణం: హరి, లింగం తేడా లేదు |
| P047 | Do Shiva and Vishnu have one form; what does the Padma Purana say about the difference between them? | పద్మపురాణం, భూమి ఖండం: శివుడు, విష్ణువు ఒకే రూపం |
| P048 | Which six Puranas does the Padma Purana call tamasic; are the Shiva and Linga Puranas in that group? | పద్మపురాణం: 18 పురాణాలని మూడు గుంపులు చేసిన చోటు |
| P049 | How did Vishnu get his Sudarshana discus; why did he praise Shiva with a thousand names? | సౌరపురాణం (ఉపపురాణం): శివ సహస్రనామం |
| P052 | What did Shiva tell Rama about himself; was there ever a time when Shiva was not there? | శివ గీత |
| P056 | What are the eight forms of Shiva called; which part of the Shiva Purana covers his incarnations? | శివపురాణం, శతరుద్ర సంహిత: అష్టమూర్తి |
| P058 | Why is Shiva worshipped both as a linga and as an image; is he formless or with form? | శివపురాణం, విద్యేశ్వర సంహిత: నిష్కలుడు, సకలుడు |
| P059 | Who are the pashus, and who is their lord; does being bound include everyone from Brahma down to the trees? | శివపురాణం, వాయవీయ సంహిత: పశువులు, పతి |
| P060 | In what form did Shiva appear between Brahma and Vishnu; what was the great pillar of fire? | శివపురాణం, విద్యేశ్వర సంహిత: మొదలు చివర లేని అగ్ని స్తంభం |
| P061 | Why does Shiva say he goes by three names, Brahma, Vishnu and Hara; does that divide him? | శివపురాణం, రుద్ర సంహిత: మూడు పేర్లు, నేను ఒక్కడినే |
| P062 | What is the main meaning of Om, according to the Shiva Purana? | శివపురాణం, కైలాస సంహిత: ఓంకారం అర్థం |
| P063 | Why did Shiva agree to marry Sati; does Shiva really give in to his devotees? | శివపురాణం, రుద్ర సంహిత: నేను భక్తుల వశం |
| P064 | What does each sound in the word Shiva mean; what should I do before I worship Shiva? | శివ పురాణం: "శివ" అన్న మాటలో ఏముంది |
| P066 | What is in the Shiva Purana as a whole; which stories and teachings does it cover? | శివపురాణం: ఏడు సంహితలు |
| P067 | What does it mean that only a Rudra can worship Rudra; what did Nandikeshvara teach about the duties of Shiva's devotees? | శివధర్మ శాస్త్రం |
| P068 | What do the Shaiva Upapuranas talk about? | శైవ ఉపపురాణాలు: జాబితా |
| P069 | Which name does Shiva tell Gauri that he himself teaches to beings in Kashi, in the Shivarahasya? | శివరహస్యం |
| P070 | How did Upamanyu call out to Shiva after his penance; who is called an ocean of mercy, loving to devotees? | ఉపమన్యు శివ స్తోత్రం |
| P071 | What is Arunachala really; what happens to those who bow to it with devotion? | స్కందపురాణం, అరుణాచల మాహాత్మ్యం |
| P072 | How does the old Skanda Purana text salute Mahadeva at its start; who is the twenty sixth principle? | స్కందపురాణం పేరుతో ఉన్న పాత పాఠం (1 నుంచి 25 అధ్యాయాలు) |
| P074 | Why is Shiva called Sarva; with which story does the Kedara Khanda begin? | స్కందపురాణం, కేదారఖండం: సర్వుడు అన్న పేరు |
| P075 | What does the Kashi Khanda say Vishveshvara himself teaches in Kashi? | స్కందపురాణం, కాశీఖండం: కాశీలో తారక ఉపదేశం |
| P077 | How does Suta describe the supreme Shiva; is there any second beside him, any change or stain? | స్కందపురాణం, సూత సంహిత: సూత గీత |
| P078 | Who are the Mahapashupatas; did they worship Bhairava and Vishnu together without seeing a difference? | వామనపురాణం: విష్ణువు, భైరవుడు తేడా లేకుండా |
| P079 | What did Rudra tell Maharshi Agastya about Vishnu, Brahma and himself; whom does Rudra call the highest god there? | వరాహపురాణం: రుద్రుడి పుట్టుక, రుద్ర గీత |
| P080 | How did Daksha praise Shiva with a thousand names; what does it mean that his eyes and hands are everywhere? | వాయుపురాణం: దక్షుడు చెప్పిన శివ సహస్రనామం |
| P081 | Why is Shiva called Nilakantha; what does he himself say about the poison in his throat? | వాయుపురాణం: నీలకంఠుడు అన్న పేరు |
| P083 | What are the eight places given to Rudra along with his eight names; who gave them to him? | విష్ణుపురాణం 1.8: రుద్రుడి ఎనిమిది పేర్లు |
| P084 | What did Krishna tell Shankara after the battle with Banasura; did Krishna honour the protection Shiva had promised? | విష్ణుపురాణం 5.33: శంకరుడు, నేను వేరు కాదు |

### Shiva in dharma.md

| Record | Question | Name or story |
|---|---|---|
| D002 | Who first taught hatha yoga; is hatha yoga a step up to raja yoga? | హఠయోగ ప్రదీపిక |
| D003 | What does Shiva say is the only real thing before he teaches yoga; why does the world look so divided? | శివ సంహిత |
| D004 | Who is saluted at the start of the Gheranda Samhita; how many yoga postures did Shiva teach? | ఘేరండ సంహిత |
| D005 | Who is said to be one, yet present in many forms in every heart; whom does Paramarthasara take refuge in? | పరమార్థ సారం |
| D006 | I feel I have no one to turn to, who is there for the helpless; how does Abhinavagupta bow to Bhairava in his heart? | భైరవ స్తవం |
| D007 | What causes the universe to appear; on what does consciousness unfold the world? | ప్రత్యభిజ్ఞా హృదయం |
| D008 | Whom does the Bahurupagarbha Stotra salute at its start; how does it describe Svacchanda Bhairava? | బహురూపగర్భ స్తోత్రం |
| D009 | What is the self, according to the Shiva Sutras; what is Bhairava as an inner flash of light? | శివ సూత్రాలు |
| D010 | By whose opening and closing of the eyes does the world appear and vanish? | స్పంద కారికలు |
| D011 | I cannot meditate or chant by the rules, can Shiva still show himself to me? | శివ స్తోత్రావళి |
| D012 | What are the five things Bhairava does; who removes the pain of those who bow to him? | స్వచ్ఛంద తంత్రం |
| D013 | Is everything Shiva; does the world exist simply by his wish, as Somananda teaches? | శివ దృష్టి |
| D014 | Does God have a form or no form; is his power like him too? | మాలినీ విజయోత్తర తంత్రం |
| D015 | Why do they say Shiva is everywhere and always; what is his form if he has no limits? | తంత్రాలోకం |
| D016 | Who painted the picture of the world without colours, tools or even a wall? | స్తవ చింతామణి |
| D017 | How can I come to know Shiva; why is Shakti called the face of Shiva? | విజ్ఞాన భైరవ తంత్రం |
| D018 | What is the Netra Tantra about; in which form does it worship Shiva as lord of nectar? | నేత్ర తంత్రం |
| D024 | What do the Pashupata Sutras teach; with what prayer to Shiva do they end? | పాశుపత సూత్రాలు |
| D025 | Is Shiva himself Brahman; what does it mean that he is the wall on which the three worlds are painted? | సిద్ధాంత శిఖామణి |
| D026 | How do Virashaivas read the Brahma Sutras; who is the cause of the world in the Srikara Bhashya? | శ్రీకర భాష్యం |
| D027 | Who explained the Brahman of the Brahma Sutras as Shiva; who wrote the Shivarkamani Dipika? | శ్రీకంఠ భాష్యం, శివార్కమణి దీపిక |
| D028 | How did Sanskrit grammar's sounds come from Shiva's drum; how many times did Nataraja sound it? | నందికేశ్వర కాశిక, మహేశ్వర సూత్రాలు |
| D029 | If God is my own self, do I have to prove him or only recognise him? | ఈశ్వర ప్రత్యభిజ్ఞా కారికలు |
| D030 | How did the Tandava dance get its name; who taught Shiva's dance to Bharata? | నాట్య శాస్త్రం, తాండవం |
| D031 | What are the names of Shiva's five faces; where did the Agamas come from, according to the Kamika Agama? | కామిక ఆగమం |
| D032 | What is the Matanga Parameshvara Agama about; which Agama goes deeply into Shiva's nature and liberation? | మతంగ పారమేశ్వర ఆగమం |
| D033 | Can the mind or senses reach Sadashiva; what happens to a freed soul, does it merge like a river in the sea? | రౌరవ ఆగమం |
| D034 | What are Shiva's five acts; does Shiva have a body like ours? | మృగేంద్ర ఆగమం |
| D035 | Does Shiva change when he creates the world; what are the three kinds of Shiva principle in the Vatula Tantra? | వాతుల ఆగమం, వాతుల శుద్ధ తంత్రం |
| D036 | How is a liberated soul different from Shiva; is there any lord above Shiva in Bhoja's Tattvaprakasha? | తత్త్వ ప్రకాశం |
| D037 | Which old manual gives the steps for Shiva worship, initiation and installation; what is the Somashambhu Paddhati? | సోమశంభు పద్ధతి (క్రియా కాండ క్రమావళి) |
| D038 | What are the names of the twenty eight Shaiva Agamas; which of Shiva's faces did they come from? | ఇరవై ఎనిమిది శైవ ఆగమాలు, పేర్లు |
| D039 | What are the Upagamas; how many of them are there? | ఉప ఆగమాలు |
| D040 | Which Agamas do temples follow for worship; is worship at Chidambaram different; do Vishnu temples have their own Agamas? | ఆలయాలు, పూజలు, ఆగమాలు |
| D041 | Which work is said to hold the essence of the sixty four nondual Agamas; whom does the Mantrapitha tradition worship? | భైరవ తంత్రాలు (అరవై నాలుగు అని చెప్పే సంప్రదాయం) |
| D042 | Is what the Karana Agama says known here? | కారణ ఆగమం |
| D043 | Which text tells what fruit comes from each offering to the Shiva linga; what is in the Nishvasa's first part? | నిశ్వాస తత్త్వ సంహిత |
| D044 | Which Agama gives the way to install Dakshinamurti as the guru, with his meditation and mantra? | సుప్రభేద ఆగమం |
| D045 | Why do I know so little while Shiva knows everything; since when has the soul carried its impurity? | కిరణ ఆగమం (కిరణ తంత్రం) |

### Shiva in stotras.md

| Record | Question | Name or story |
|---|---|---|
| T001 | What does the word shivam mean; which other words mean the same as shivam in the old dictionary Amarakosha? | అమరకోశం (నిఘంటువు): "శివం" అంటే |
| T004 | What are the eight forms of Shiva we can see with our eyes; how does Kalidasa's Shakuntala begin? | అభిజ్ఞాన శాకుంతలం |
| T005 | How are Parvati and Shiva joined together; what does Kalidasa pray for at the start of Raghuvamsha? | రఘువంశం |
| T006 | Why is the cloud told to wait at Mahakala's temple in Ujjain till evening; how can its thunder serve Shiva's puja? | మేఘదూతం, మహాకాళుడు |
| T008 | What did Parvati answer when a young man insulted Shiva; he owns nothing and lives in cremation grounds, so how is he lord of all? | కుమారసంభవం |
| T013 | How does Bana's Harshacharita begin; why is Shiva called the first pillar of the three worlds? | హర్ష చరితం |
| T014 | Which Sanskrit poem tells Shiva's plays as Sundareshwara in Madurai; what is Nilakantha Dikshita's Shivalilarnava about? | శివలీలార్ణవం |
| T015 | What is the greatness of the dust of Shiva's feet; who carried that dust on their heads in Bana's Kadambari? | కాదంబరి |
| T016 | Which poem tells how Shiva defeated the demon Andhaka; what is in the sixth canto of Haravijaya? | హర విజయం |
| T017 | Why did Arjuna fight a hunter, and who was he really; how did Arjuna lose to Shiva and still receive his grace? | కిరాతార్జునీయం |
| T018 | How did Shiva burn the three cities; what were his chariot, bow, arrow and charioteer made of? | శ్రీకంఠ చరితం |
| T019 | If Shiva and Vishnu are the same, can I still love only one; what does Bhartrihari say about his own devotion? | వైరాగ్య శతకం |
| T020 | How does Shiva look when he dances the Tandava; what does the first verse of Shiva Tandava Stotra mean? | శివ తాండవ స్తోత్రం |
| T021 | Who worships the Shiva linga; what does the Lingashtakam say the linga does for the sorrow of being born? | లింగాష్టకం |
| T022 | Why do we offer bilva leaves to Shiva; what do the three leaves stand for and what sin do they remove? | బిల్వాష్టకం |
| T023 | I am scared of death, in whom can I take shelter; what does the Chandrashekhara hymn say about Yama? | చంద్రశేఖరాష్టకం |
| T024 | What does the Mahamrityunjaya Stotra say about death and bowing to Rudra; which names of Rudra does it use? | మహామృత్యుంజయ స్తోత్రం |
| T025 | What does the first line of Rudrashtakam mean; how does Goswami Tulsidas greet Shiva as moksha, Brahman and Veda itself? | రుద్రాష్టకం |
| T026 | Who is Kashi Vishwanath and how is he described; whom does the hymn tell us to worship in Kashi? | విశ్వనాథాష్టకం |
| T027 | Poverty is burning me, which Shiva hymn is for that; how is Shiva praised as the one who burns poverty's sorrow? | దారిద్ర్య దహన శివ స్తోత్రం |
| T028 | What does the poet wish his words could do to God's mind, at the start of Stutikusumanjali? | స్తుతి కుసుమాంజలి |
| T029 | Where should I worship Nataraja; why is the dancer of Chidambaram called a sun to the heart's lotus? | నటరాజ స్తోత్రం |
| T030 | What do the six letters of Om Namah Shivaya mean; what does the letter shi stand for; why do yogis meditate on Om? | శివ షడక్షర స్తోత్రం |
| T031 | What does the story of Mahadeva give us; can it purify us and give all four goals of life? | శివ రక్షా స్తోత్రం |
| T032 | How does Haradatta argue that the whole Veda points to Shiva; what does he say of its mantras, explanations and commands? | శ్రుతి సూక్తి మాల |
| T033 | Which Shiva hymn is carved on the stones of a temple by the Narmada; where is Halayudha's hymn found? | హలాయుధ స్తోత్రం |
| T034 | What are the five element lingas; which songs did Muthuswami Dikshitar compose on Shiva as earth, water, fire, air and space? | ముత్తుస్వామి దీక్షితుల పంచభూత లింగ కీర్తనలు |
| T035 | Is what the Malhana Stotra says known here? | మల్హణ స్తోత్రం |
| T039 | There are so many religions and paths, which one is right; do all paths reach the same God, like rivers reaching the sea? | శివ మహిమ్న స్తోత్రం, అన్ని దారులు |
| T048 | God's greatness is beyond me, so how can I ever reach him; how does Appayya Dikshita ask Shiva to bear with his praise? | ఆత్మార్పణ స్తుతి |
| T049 | How does Appayya Dikshita argue that the Brahman of the Upanishads is Shiva? | బ్రహ్మ తర్క స్తవం |
| T050 | Is there any difference between Vishnu and Shiva; which hymn praises both of them together in one verse? | హరిహర అభేద స్తుతి |
| T051 | Which work of Appayya Dikshita argues that Shiva is supreme; what is Shivatattva Viveka about? | శివతత్త్వ వివేకం, శిఖరిణీ మాల |
| T052 | Is what Haradatta's Panchashloki says known here? | పంచశ్లోకి (హరదత్త) |

### Shiva in telugu.md

| Record | Question | Name or story |
|---|---|---|
| L024 | I am not educated, can I still get moksha; what did the spider, snake, elephant and Kannappa study to reach Shiva? | ధూర్జటి శ్రీకాళహస్తీశ్వర శతకము |
| L030 | Which Telugu poem tells the greatness of Shiva at Kalahasti; where is Nakkirar's story told by Dhurjati? | ధూర్జటి శ్రీకాళహస్తీశ్వర మాహాత్మ్యం |
| L041 | To whom did Tikkana dedicate his Mahabharatam; who is Hariharanatha, Shiva and Vishnu in one form? | తిక్కన హరిహరనాథుడు |
| L042 | How does Nannaya's Telugu Mahabharatam begin; is its first verse a prayer to Brahma, Vishnu and Shiva together? | నన్నయ మహాభారతం మొదటి శ్లోకం |
| L050 | Which Telugu book gives the essence of the Shaiva path taught by Mallikarjuna Panditaradhya; what are its short verses about? | మల్లికార్జున పండితారాధ్యుడి శివతత్త్వసారము |
| L052 | Where can I read Basavanna's life and stories of Shiva devotees in Telugu; what is Palkuriki Somanatha's Basava Puranam? | పాల్కురికి సోమనాథ గారి బసవపురాణం |
| L053 | Who was Mallikarjuna Panditaradhya; which Telugu book tells the life of this Shaiva guru? | పండితారాధ్య చరిత్ర |
| L054 | Why is Basavanna called Vrishadhipa; which other books did Palkuriki Somanatha write? | పాల్కురికి సోమనాథ గారి మిగతా రచనలు (వృషాధిప శతకం, అనుభవసారం, చతుర్వేదసారం, బసవోదాహరణం) |
| L074 | Who drank the poison that came when the ocean was churned; did Potana garu tell the halahala story in Telugu poems? | పోతన భాగవతం, హాలాహలం పద్యాలు |
| L079 | Which Telugu poem tells how Virabhadra, the fierce form of Shiva, destroyed Daksha's sacrifice; what does it open with? | పోతన వీరభద్ర విజయం |
| L084 | Which Shiva stories are in Srinatha's Haravilasamu; where can I read about Siriyala, Gauri's wedding and Shiva drinking the poison in Telugu? | శ్రీనాథ మహాకవి గారి హరవిలాసము |
| L085 | What is Srinatha's Kashi Khandamu about; why did Maharshi Veda Vyasa curse Kashi? | శ్రీనాథ మహాకవి గారి కాశీఖండము |
| L086 | Did Srinatha write books on Bhimeshvara and on Shivaratri? | శ్రీనాథ మహాకవి గారి భీమేశ్వర పురాణం, శివరాత్రి మాహాత్మ్యం |
| L091 | What does Tyagaraja Swami ask of Shiva in the song Shambho Mahadeva; does Shiva protect those who take refuge in him? | త్యాగరాజ కృతులు (కోవూరు పంచరత్నం) |
| L092 | What does Yogi Vemana say about stones and the Shiva within us; are there many gods, or one with different names? | వేమన పద్యాలు, శివుడి మీద |
| L115 | Who is Udbhata, and which poem by Tenali Ramakrishna tells his story? | తెనాలి రామకృష్ణుడి ఉద్భటారాధ్య చరిత్రము |
| L116 | Is Nannechoda's Kumarasambhavamu a translation of Kalidasa; to whom did the poet dedicate it? | నన్నెచోడుడి కుమారసంభవము |
| L117 | What is the Sarveshvara Shatakamu, and to which god is it dedicated? | యథావాక్కుల అన్నమయ్య సర్వేశ్వర శతకము |
| L118 | Did Viswanatha Satyanarayana write a book on Shiva? | విశ్వనాథ సత్యనారాయణ శివార్పణము, ఇతర ఆధునిక రచనలు |

### Shiva in regional.md

| Record | Question | Name or story |
|---|---|---|
| R003 | How old is the line of Pashupata teachers; what does the Mathura pillar inscription show about them? | లకులీశుడు, పాశుపత సంప్రదాయం |
| R006 | How does Sambandar's first song describe the Lord of Brahmapuram; who wears an earring, rides a bull and carries the moon? | మొదటి తిరుమురై (సంబందర్ తేవారం) |
| R007 | Is Shiva one or many; does he belong only to the southern land or to people everywhere? | ఎనిమిదవ తిరుమురై (తిరువాచకం, తిరుక్కోవైయార్) |
| R008 | How does the Periya Puranam begin its praise of Shiva; whose stories does that book tell? | పన్నెండవ తిరుమురై (పెరియ పురాణం) |
| R009 | How do we know the world has a cause; why does the world come back after it ends? | మెయ్కండ శాస్త్రాలు పద్నాలుగు: శివజ్ఞాన బోధం |
| R010 | Which god does the opening poem of Purananuru praise; who sings of the mark on his neck that became his ornament? | పుఱనానూఱు మొదటి పద్యం (కడవుళ్ వాళ్త్తు) |
| R011 | How do I get rid of my ego; what happens to those who think of Arunachala in the heart? | భగవాన్ రమణ మహర్షి గారి అరుణాచల అక్షరమణమాలై |
| R012 | What is so great about vibhuti, the sacred ash; what does Sambandar sing about the ash of Madurai's Shiva? | రెండవ తిరుమురై (సంబందర్, తిరునీట్రుప్పదిగం) |
| R013 | Did Shukra teach the asuras that bondage is false and soul and Shiva are one; who says this in the Kanda Puranam? | కంద పురాణం |
| R014 | How does Sambandar call out to Shiva of Chidambaram; which Shiva bathes in ghee, milk and curd? | మూడవ తిరుమురై (సంబందర్ తేవారం) |
| R015 | Which song did Appar sing when he had terrible stomach pain; my pain is not going, how did Appar ask Shiva? | నాలుగవ తిరుమురై (అప్పర్ తేవారం) |
| R016 | What does the Chidambaram temple give people; does Appar say the hall of Tillai gives food and gold? | ఐదవ తిరుమురై (అప్పర్ తేవారం) |
| R017 | Is there a Shiva temple in the Kannagi story; what does Silappadikaram say about Shiva at Puhar's Indra festival? | శిలప్పదికారం |
| R018 | Where does Shiva live if he is so hard to find; what does Appar say about Shiva in the heart and in the Vedas? | ఆరవ తిరుమురై (అప్పర్ తిరుత్తాండగం) |
| R019 | Who called Shiva a madman in a song; what did Sundarar sing about being Shiva's servant? | ఏడవ తిరుమురై (సుందరర్ తేవారం) |
| R020 | What is Tiruppallandu, the song wishing Shiva many long years; why did Sendanar wish long life to the dancer of Tillai? | తొమ్మిదవ తిరుమురై (తిరువిసైప్పా, తిరుప్పల్లాండు) |
| R021 | What does Nataraja's dance mean; who is the figure under Shiva's foot; what are Shiva's five acts? | ఉణ్మై విళక్కం (మెయ్కండ శాస్త్రాల్లో ఒకటి) |
| R022 | When did Karaikkal Ammaiyar's love for Shiva begin; who loved Shiva from the time she learnt to speak? | పదకొండవ తిరుమురై (కారైక్కాల్ అమ్మైయార్, మరికొందరు) |
| R023 | Who was the rich merchant Pattinathar who gave up everything for Shiva; what do his songs say about the body and Shiva's feet? | పట్టినత్తార్ పాటలు |
| R024 | Do the old Sangam poems mention Shiva; who burnt three forts with one arrow in Tamil poems about kings and love? | సంగం పుస్తకాల్లో మాటలు (పుఱనానూఱు 55, కలిత్తొగై) |
| R025 | Which Sangam poem compares a Pandya king to four gods; how is the god with the bull flag and axe described there? | పుఱనానూఱు 56 |
| R026 | What are the sixty four plays of Shiva in Madurai; why did Shiva come among people in disguise? | తిరువిళైయాడల్ పురాణం |
| R027 | Did Shiva walk around his own son Murugan and pray to him; what does this Tiruppugazh song say? | అరుణగిరినాథర్ తిరుప్పుగళ్ |
| R028 | Is God different from love; what does Tirumular mean by love itself is Shiva? | పదవ తిరుమురై (తిరుమూలర్ తిరుమందిరం) |
| R029 | What does Vallalar say he will do to the desire within him by Shiva's grace; how do his songs describe God? | వళ్ళలార్ తిరువరుట్పా |
| R030 | Every religion says God is mine, so whose is he; how does Thayumanavar describe the light that mind and words cannot reach? | తాయుమానవర్ పాటలు |
| R031 | What did Kumaraguruparar write about Shiva; which is easier to reach, Kashi or Chidambaram? | కుమరగురుపరర్ రచనలు |
| R032 | Is it known here where the Kamba Ramayanam speaks of Shiva? | కంబ రామాయణం |
| R033 | Which Kannada book tells the wedding of Shiva and Parvati; what are Harihara's ragales about? | హరిహరుడి గిరిజాకల్యాణం, రగళెలు |
| R034 | Who called Shiva Guheshwara; does Allama Prabhu say there is a difference between me and Shiva? | అల్లమప్రభు వచనాలు |
| R035 | I am poor and cannot build a temple, what can I offer Shiva; what did Basavanna say about the body as a temple? | బసవన్న వచనాలు |
| R036 | Which came first, the Telugu or the Kannada Basava Purana; who brought Basavanna's life story into Kannada? | భీమకవి కన్నడ బసవపురాణం |
| R037 | Was Allama Prabhu Shiva himself in human form; what happened when Mayadevi tried to attract Allama? | చామరసుడి ప్రభులింగలీలె |
| R038 | Who gave us the earth, crops and air; what does Dasimayya ask about people who eat God's gifts and praise others? | దేవర (జేడర) దాసిమయ్య వచనాలు |
| R039 | What does Akka Mahadevi ask of Shiva when caught in desire like a silkworm in its thread; whom did she call her husband? | అక్కమహాదేవి వచనాలు |
| R040 | What does Chennabasavanna say about wearing the linga on the body; what is the six step path he taught? | చెన్నబసవణ్ణ గారి రచనలు |
| R041 | What is Shunyasampadane about; what does shunya mean in the talks of Allama and Basavanna? | శూన్యసంపాదనె |
| R042 | Why did Raghavanka's guru Harihara object to his Harishchandra poem; which devotees' lives did Raghavanka write? | రాఘవాంకుడి కావ్యాలు |
| R043 | How does Jnaneshwar's Amritanubhava begin; are the God and Goddess who are the world's parents really one body? | జ్ఞానేశ్వరుడి అమృతానుభవం (మరాఠీ) |
| R044 | What does the Bengali Annadamangal tell about Shiva; which poem links Shiva's wedding, building Kashi and Annapurna? | భారతచంద్రుడి అన్నదామంగళ్ (బెంగాలీ) |
| R045 | Can I worship Rama and hate Shiva; what did Rama say about Shiva when he worshipped the linga? | తులసీదాస్ రామచరితమానస్ (అవధీ) |
| R046 | I am in trouble, whom should I ask for help; why does Goswami Tulsidas say to ask only Shambhu? | తులసీదాస్ వినయ పత్రిక, శివ స్తుతి |
| R047 | Is everything in the universe also inside my body; what does Gorakhnath mean by samarasa of Shiva and Shakti? | గోరఖ్నాథ్ సిద్ధ సిద్ధాంత పద్ధతి (నాథ సంప్రదాయం) |
| R048 | What does the Sikh Japji say about the guru and Shiva; is the guru also Brahma, Gorakh and Parvati? | సిక్కు గ్రంథం, జపుజీ |
| R049 | Were there Shiva devotees in Maharshi Patanjali's time; who was called a Shivabhagavata in the old grammar book? | పతంజలి మహాభాష్యం లో శివభాగవతుడు |
| R050 | I have no one to turn to, how can I pray to Shiva; which old Javanese prayer to Shiva is still said in Bali? | అర్జునవివాహ (పాత జావా భాష, ఇండోనేషియా) |
| R051 | What is the Marathi Shivalilamrit about; which chapter is called the Rudra chapter, and which puranas is it drawn from? | శ్రీధరుడి శివలీలామృతం (మరాఠీ) |
| R052 | Which poems show Shiva as a farmer and a poor husband; how do Bengali Shivayan songs picture Durga at home? | బెంగాలీ శివాయన్ పాటలు |
| R053 | What is the Swasthani story read in Nepal homes for a month; which vow did Parvati keep to get Shiva as husband? | స్వస్థానీ వ్రత కథ (నేపాల్) |
| R054 | What is the Vrihaspatitattva; is there an old Shaiva philosophy book from Java? | వృహస్పతితత్త్వ (పాత జావా భాష) |
| R055 | What is Narayana Guru's Shiva Shatakam; why did he write a hundred Malayalam verses on Shiva? | నారాయణ గురు శివశతకం (మలయాళం) |
| R056 | Is Shiva shown on Kushan coins; who is the three headed figure with trident and bull on Vima Kadphises' coin? | కుషాణుల నాణేల మీద శివుడు |
| R057 | Are Buddha and Shiva different or one; what does the old Javanese Sutasoma say about their truth? | సుతసోమ (పాత జావా భాష, ఇండోనేషియా) |
| R058 | What does an old Cambodian inscription say about Shiva; who runs the world through eight forms with the moon on his head? | ఖ్మేర్ సంస్కృత శాసనం (కంబోడియా) |
| R059 | Does God see Hindus and Muslims as different; what did Lal Ded say is the real way to God? | లల్ల దేద్ వాఖ్లు (కాశ్మీరీ) |
| R060 | What are Vidyapati's Shiva songs, and where are they sung; did Shiva work as the poet's servant Ugana? | విద్యాపతి శివ పాటలు, నచారీ (మైథిలి) |
| R061 | How did Narsi Mehta become a Krishna devotee; who took him to see Krishna's rasa dance? | నర్సీ మెహతా కథ (గుజరాతీ) |
| R062 | What is the Odia book Rudrasudhanidhi; which is said to be the first prose book in Odia? | రుద్రసుధానిధి (ఒడియా) |
| R063 | Why did the Jain teacher Hemachandra bow before the Somnath linga; does the name of God matter if desire and hatred are gone? | హేమచంద్రుడు సోమనాథ్ లో చెప్పిన శ్లోకం (జైనం) |
| R064 | Did the Greek Megasthenes write about Shiva; was the Dionysus worshipped in India really Shiva? | మెగస్తనీస్ చెప్పిన డయోనిసస్ |
| R065 | What does the Buddhist Karandavyuha Sutra say about Maheshvara's birth; does it say Shiva and Uma will become Buddhas? | కారండవ్యూహ సూత్రం (బౌద్ధం) |

### Shiva in gita-answers.md

| Record | Question | Name or story |
|---|---|---|
| G023 | Do the Rudras appear in Krishna's universal form; which groups of gods look at that form in wonder? | భగవద్గీత 11.6, 11.22: రుద్రులు |
| G049 | Who does Krishna say he is among the Rudras; what is he among Yakshas, Vasus and mountains? | భగవద్గీత 10.23: రుద్రాణాం శంకరశ్చాస్మి |

## gurus: the gurus on a verse

| Record | Question |
|---|---|
| C01 | why does Dakshinamurti sit under a banyan tree; what is the tree |
| C02 | why is the guru young and the disciples old; why are they in silence; when do doubts stop |
| C03 | why does Dakshinamurti face south |
| C04 | how is the Dakshinamurti Stotram different from other stotras |
| C05 | what does the last verse of the Dakshinamurti Stotram say; is hearing enough if I cannot read it |

## lives: the devotees of Shiva, from the Periya Puranam

Some hold violence: read **Careful** in the record first.

| Record | Question | Name |
|---|---|---|
| K01 | Who were the priests of Thillai, Chidambaram; how did Shiva count himself as one of the three thousand; why does the list begin with them? | తిల్లై వాళ్ అందణర్ |
| K02 | Who was Tiruneelakanta Nayanar the potter; why did he and his wife never touch for years; how did they become young again? | తిరునీలకంఠ నాయనార్ |
| K03 | Who was Iyarpagai Nayanar; what happened when a guest asked for his wife; why did he kill relatives who stood in the way? | ఇయర్పగై నాయనార్ |
| K04 | Who was Ilayankudi Mara Nayanar; how did a couple with nothing left feed a guest on a rainy night with seeds from the field? | ఇళయాన్కుడి మార నాయనార్ |
| K05 | Who was Meypporul Nayanar; why did the king protect the enemy who killed him, disguised as a Shiva devotee? | మెయ్ప్పొరుళ్ నాయనార్ |
| K06 | Who was Viranminda Nayanar; why did he call Sundarar and even Shiva outsiders; how did the song about the devotees begin? | విరన్మిండ నాయనార్ |
| K07 | Who was Amarneeti Nayanar; why could all his gold not balance one small loincloth on the scales? | అమర్నీతి నాయనార్ |
| K08 | Who was Eripatha Nayanar, who killed the king's elephant and five men over spilled flowers; who stopped him turning the sword on himself? | ఎరిపత్త నాయనార్ |
| K09 | Who was Enadinatha Nayanar the sword teacher; why did he let his jealous relative, wearing sacred ash, kill him? | ఏనాదినాథ నాయనార్ |
| K10 | Who was Kannappa Nayanar; how did the hunter worship with meat; what happened when he cut out his own eye for Shiva? | కణ్ణప్ప నాయనార్ (భక్త కన్నప్ప) |
| K11 | Who was Kungiliya Kalaya Nayanar; why did he trade his wife's thali for incense; how did he straighten the leaning lingam? | కుంగిలియ కలయ నాయనార్ |
| K12 | Who was Manakkanjara Nayanar; why did he cut off his only daughter's hair on her wedding day? | మానక్కంజార నాయనార్ |
| K13 | Who was Arivattaya Nayanar; what happened when his food offering fell into a crack and he tried to take his own life? | అరివాట్టాయ నాయనార్ |
| K14 | Who was Anaya Nayanar the cowherd; what happened to the animals when he played Shiva's mantra on his flute? | ఆనాయ నాయనార్ |
| K15 | Who was Murthi Nayanar of Madurai, who ground his own elbow when sandalwood was denied; how did an elephant make him king? | మూర్తి నాయనార్ |
| K16 | Who was Muruga Nayanar; how did he serve Shiva with flowers and garlands; how did he become Sambandar's friend? | మురుగ నాయనార్ |
| K17 | Who was Rudra Pasupati Nayanar; how did he chant the Rudram; how did he get his name? | రుద్ర పశుపతి నాయనార్ |
| K18 | Who was Nandanar, Tirunalaippovar, kept outside temples because of caste; what does the story say about his entering fire at Chidambaram? | తిరునాళైప్పోవార్ (నందనార్) నాయనార్ |
| K19 | Who was Tirukkurippu Thonda Nayanar the washerman; what happened when, unable to keep his promise, he tried to strike his head on stone? | తిరుక్కురిప్పు తొండ నాయనార్ |
| K20 | Who was Chandeshvara Nayanar; why did the cowherd boy wound his father's legs with an axe; how did Shiva become his father? | చండేశుర నాయనార్ |
| K21 | Who was Appar, Tirunavukkarasar; how did his sister and a stomach pain bring him back to Shiva; what tortures did he survive? | తిరునావుక్కరసు నాయనార్ (అప్పర్) |
| K22 | Who was Kulachirai Nayanar; how did the king return to Shiva; what does the story say about putting the defeated Jains to death? | కులచ్చిరై నాయనార్ |
| K23 | Who was Perumizhalai Kurumba Nayanar; what does the story say about his giving up his body by yoga before Sundarar left for Kailasa? | పెరుమిళలై క్కురుంబ నాయనార్ |
| K24 | Who was Karaikkal Ammaiyar; how did the mango miracle make her husband leave; why did she give up her beauty and Shiva call her mother? | కారైక్కాల్ అమ్మయార్ |
| K25 | Who was Appudi Adigal; why did he name everything after Appar; what happened when his son died of snakebite before the guest's meal? | అప్పూది అడిగళ్ నాయనార్ |
| K26 | Who was Tiruneelanakka Nayanar; why did he leave his wife for blowing a spider off the lingam; what did Shiva show him? | తిరునీలనక్క నాయనార్ |
| K27 | Who was Naminandi Adigal; how did he light lamps with water; how did he learn not to feel polluted by mixing with everyone? | నమినంది అడిగళ్ నాయనార్ |
| K28 | Who was Tirugnana Sambandar; how did he begin singing as a child; what happened in Madurai, where defeated Jains were put to death? | తిరుజ్ఞాన సంబంధ మూర్తి నాయనార్ |
| K29 | Who was Eyarkon Kalikkama Nayanar, who takes his own life in anger at Sundarar; how were they brought together as friends? | ఏయర్కోన్ కలిక్కామ నాయనార్ |
| K30 | Who was Tirumoolar; how did a yogi enter a dead cowherd's body to comfort his cows; how was the Tirumandiram written? | తిరుమూల నాయనార్ |
| K31 | Who was Dandi Adigal; how did a blind man dig the temple tank; how did he get his sight? | దండి అడిగళ్ నాయనార్ |
| K32 | Who was Murkha Nayanar; why did he gamble to feed Shiva's devotees; did he keep any winnings for himself? | మూర్క్క నాయనార్ |
| K33 | Who was Somasi Mara Nayanar; why did he perform yagas without wanting anything; how did he treat devotees of every caste? | సోమాసి మార నాయనార్ |
| K34 | Who was Sakkiya Nayanar; why did he throw a stone at the Shiva lingam every day while still wearing Buddhist robes? | సాక్కియ నాయనార్ |
| K35 | Who was Sirappuli Nayanar; can a life of simple daily giving, with no great miracle, reach Shiva? | సిరప్పులి నాయనార్ |
| K36 | Who was Siruthonda Nayanar; what happened when Shiva, disguised as an ascetic, had him kill and cook his only son? | సిరుత్తొండ నాయనార్ |
| K37 | Who was Cheraman Perumal Nayanar; why did the king draw a sword on himself; how did he follow Sundarar to Kailasa? | చేరమాన్ పెరుమాళ్ నాయనార్ (కళరిట్రరివార్) |
| K38 | Who was Gananatha Nayanar; how did he train others for temple service and match each person to the right work? | గణనాథ నాయనార్ |
| K39 | Who was Kootruva Nayanar; what did he do when the Chidambaram priests refused to crown him; what crown did Shiva give him? | కూట్రువ నాయనార్ |
| K40 | Who were the poets called Poyyadimai Illada Pulavar; why were they known as poets who are not slaves to falsehood? | పొయ్యడిమై ఇల్లాద పులవర్ |
| K41 | Who was Pugazh Chola Nayanar; what does the story say about the king ending his life in fire over a slain devotee? | పుగళ్ చోళ నాయనార్ |
| K42 | Who was Narasinga Munaiyaraiya Nayanar; why did the king give double gold to a man everyone else looked at with disgust? | నరసింగ మునైయరైయ నాయనార్ |
| K43 | Who was Adipattha Nayanar the fisherman; why did he return even a golden fish to the sea when his family was starving? | అదిపత్త నాయనార్ |
| K44 | Who was Kalikkamba Nayanar; why did he cut off his wife's hand; whose feet was he washing? | కలిక్కంబ నాయనార్ |
| K45 | Who was Kaliya Nayanar the oil seller; what happened when he had no oil and took a knife to give his own blood? | కలియ నాయనార్ |
| K46 | Who was Satti Nayanar, who cut out the tongues of people who insulted Shiva's devotees; how did he get his name? | సత్తి నాయనార్ |
| K47 | Who was Aiyadigal Kadavarkon Nayanar; why did the Pallava king give up his throne and go from temple to temple writing verses? | ఐయడిగళ్ కాడవర్కోన్ నాయనార్ |
| K48 | Who was Kanampulla Nayanar, the grass seller; how did he keep the temple lamp burning; what does the story say about burning his hair? | కణంపుల్ల నాయనార్ |
| K49 | Who was Kari Nayanar; how did the Tamil poet use the wealth kings gave him for his verses with hidden meaning? | కారి నాయనార్ |
| K50 | Who was Ninra Seer Nedumaran, the hunchbacked Pandya king; how were his fever and bent back cured; how did he return to Shiva? | నిన్ర సీర్ నెడుమార నాయనార్ |
| K51 | Who was Vayilar Nayanar of Mylapore; how can I worship God inside my mind, without a temple or offerings? | వాయిలార్ నాయనార్ |
| K52 | Who was Munaiyaduvar Nayanar; why did he fight battles for money; is it not a sin to fight even for serving devotees? | మునైయడువార్ నాయనార్ |
| K53 | Who was Kazharsinga Nayanar; why was his queen's nose cut, and why did the king cut off her hand, over a temple flower? | కళర్సింగ నాయనార్ |
| K54 | Who was Idangazhi Nayanar; why did the king forgive a devotee who stole his grain, and open his stores to all devotees? | ఇడంగళి నాయనార్ |
| K55 | Who was Seruthunai Nayanar; why did he cut off the queen's nose for smelling a flower at the Tiruvarur temple? | సెరుత్తుణై నాయనార్ |
| K56 | Who was Pugazhthunai Nayanar; what happened when, weak with hunger in a famine, he dropped the water pot on Shiva's head? | పుగళ్త్తుణై నాయనార్ |
| K57 | Who was Kotpuli Nayanar; why did he kill his parents, wife, relatives and a baby over Shiva's grain eaten in a famine? | కోట్పులి నాయనార్ |
| K58 | Who are called Pattharai Panivar; what are the signs of a true devotee? | పత్తరాయ్ ప్పణివార్ |
| K59 | Who are called Paramanaiye Paduvar; why do these learned people sing only of Shiva and never praise kings for money? | పరమనైయే పాడువార్ |
| K60 | Who are the devotees who keep their mind on Shiva; my mind keeps wandering, how did they steady theirs through breath? | చిత్తత్తై చ్చివన్ పాలే వైత్తార్ |
| K61 | Why are all people born in Tiruvarur, whatever their caste, honoured as Shiva's own attendants? | తిరువారూర్ పిరందార్ (తిరువారూర్లో పుట్టినవారు) |
| K62 | Who are the priests who touch and worship Shiva's image three times a day; is birth alone enough to be a temple priest? | ముప్పొళుదుం తిరుమేని తీండువార్ |
| K63 | Who are the sages covered in sacred ash; what does vibhuti mean; how is it made and worn? | ముళునీరు పూసియ మునివర్ |
| K64 | Who are the devotees beyond the Tamil lands and beyond this time; does Shiva know devotees nobody has heard of? | అప్పాలుం అడిచ్చార్న్దార్ |
| K65 | Who was Poosalar Nayanar; how did a man with no money build Shiva a temple in his mind; why did Shiva go there first? | పూసలార్ నాయనార్ |
| K66 | Who was Mangaiyarkkarasi, the Pandya queen; how did she stay with a husband who left Shiva, and bring him back without fighting? | మంగైయర్క్కరసియార్ |
| K67 | Who was Nesa Nayanar the weaver; how can I serve God through my ordinary job without leaving it? | నేశ నాయనార్ |
| K68 | Who was Kochengat Chola Nayanar; how did a spider that stung an elephant to death come back as a temple building king? | కోచ్చెంగట్ చోళ నాయనార్ |
| K69 | Who was Tiruneelakanta Yazhpanar; how was a harp player kept outside temples for his caste called in by Shiva; how did he join Sambandar? | తిరునీలకంఠ యాళ్ప్పాణ నాయనార్ |
| K70 | Who was Sadaiya Nayanar, Sundarar's father; how did he become a Nayanar without any miracle of his own? | సడైయ నాయనార్ |
| K71 | Who was Isaignani Ammaiyar, Sundarar's mother; where did Sundarar's love for Tiruvarur come from? | ఇసైజ్ఞాని అమ్మైయార్ |
| K72 | Who was Sundarar; how did Shiva stop his wedding by claiming him as a slave; why did he lose his eyesight? | సుందరమూర్తి నాయనార్ |
| K73 | Who was Manikkavachakar; how did Shiva turn jackals into horses for him; who wrote down his Tiruvachakam songs? | మాణిక్కవాచకర్ |
