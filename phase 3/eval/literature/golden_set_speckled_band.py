"""
Golden eval set for "The Adventure of the Speckled Band" (Arthur Conan
Doyle, public domain, fetched from Project Gutenberg's "The Adventures of
Sherlock Holmes") - this is Phase 3 item #7's new document type: a public-
domain narrative, chosen specifically to be a strong contrast to the SEC
8-K's legal/financial register (dialogue-heavy, non-linear reveal of facts,
character names instead of entities/dollar amounts), to test whether
Phase 1/2's conclusions (e.g. BM25 vs. hybrid retrieval, reranking behavior)
hold outside one financial filing or were specific to its vocabulary.

Same format and question_type taxonomy as phase 1/eval/golden_set.py - see
that file's docstring for the full taxonomy definitions. Every source_quote
below was verified to exist character-for-character in
sample_data/literature/speckled_band.txt before being used here (including
exact curly-quote/apostrophe characters, £ signs, etc. - not reconstructed
from memory). Quotes are deliberately kept to within a single line of that
file wherever possible, to avoid an ambiguous match against however the
chunker's LLM call happens to re-render an original line-wrapped sentence
(collapsed to a space vs. preserved as a literal newline is not guaranteed
either way).

57 questions total, matching the SEC filing golden set's size exactly so
the two are directly comparable - with a question_type distribution that
mirrors it too (lookup: 25, false_premise: 10, temporal: 7, aggregation: 4,
comparison: 4, multi_hop: 4, trap: 2, synthesis: 1), rather than an even
split across types. This mirrors Phase 1's documented finding, which held
here too: lookup/false_premise/temporal scale easily in a narrative with
many discrete facts and date relationships, while comparison and multi_hop
stay structurally scarce - there are only a handful of places in a single
short story where two separate facts combine into a conclusion neither
states alone, or where two numeric/temporal values are worth comparing
directly. Padding those categories to an even count would mean inventing
contrived, lower-quality questions - so, as in Phase 1, fewer were written
for them instead of forcing a uniform count.
"""

GOLDEN_SET = [
    {
        "question": "What is the name of the young woman who first visits Sherlock Holmes seeking help?",
        "expected_answer": "Helen Stoner",
        "source_quotes": ["My name is Helen Stoner, and I am living with my stepfather,"],
        "question_type": "lookup",
    },
    {
        "question": "What is the name of Helen Stoner's deceased twin sister?",
        "expected_answer": "Julia",
        "source_quotes": ["Julia went there at Christmas two years ago"],
        "question_type": "lookup",
    },
    {
        "question": "What type of snake did Dr. Roylott use to murder his stepdaughter?",
        "expected_answer": "A swamp adder",
        "source_quotes": ["It is a swamp adder!"],
        "question_type": "lookup",
    },
    {
        "question": "What is the name of Helen Stoner's fiancé?",
        "expected_answer": "Percy Armitage",
        "source_quotes": ["Percy Armitage"],
        "question_type": "lookup",
    },
    {
        "question": "Where do Dr. Roylott's pet cheetah and baboon roam?",
        "expected_answer": "They wander freely over the grounds of Stoke Moran and are feared by the villagers.",
        "source_quotes": ["which wander freely over his grounds and are feared by the villagers"],
        "question_type": "lookup",
    },
    {
        "question": "According to the official inquiry, what exactly killed Dr. Roylott?",
        "expected_answer": "The official inquiry concluded he met his fate while indiscreetly playing with a dangerous pet - it did not identify this as a deliberate killing.",
        "source_quotes": [
            "the slow process of official inquiry came to the conclusion that",
            "the doctor met his fate while indiscreetly playing with a dangerous pet.",
        ],
        "question_type": "trap",
    },
    {
        "question": "Julia was poisoned, as confirmed by the doctors who examined her body. What poison did they identify?",
        "expected_answer": "That premise is incorrect - the doctors examined her for poison but found none ('without success'); the true cause (a venomous snakebite) wasn't identified until Holmes's investigation much later.",
        "source_quotes": ["The doctors examined her for it, but without success."],
        "question_type": "false_premise",
    },
    {
        "question": "The ventilator and bell-rope in the bedroom were original features of the centuries-old house. When were they actually installed?",
        "expected_answer": "That premise is incorrect - both were recent additions, installed only a couple of years before the story, not part of the house's original construction.",
        "source_quotes": [
            "it was only put there a couple of years ago.",
            "Done about the same time as the bell-rope?",
        ],
        "question_type": "false_premise",
    },
    {
        "question": "Had Dr. Roylott already died by the time Helen Stoner first visited Sherlock Holmes at Baker Street?",
        "expected_answer": "No - Roylott was still alive then (he visits Holmes's rooms in person later that same morning); he dies at the very end of the story, during Holmes and Watson's overnight vigil at Stoke Moran.",
        "source_quotes": [
            "I am Dr. Grimesby Roylott, of Stoke Moran.",
            "He has died within ten seconds of being bitten.",
        ],
        "question_type": "temporal",
    },
    {
        "question": "Why did the dummy bell-rope let the snake reach whoever was sleeping in that bed, given that beds can normally be moved?",
        "expected_answer": "The bed was clamped to the floor, so it could never be repositioned away from its fixed spot directly beneath the dummy rope - meaning the rope (acting as a bridge for the snake) would always lead to the bed's occupant, regardless of who slept there.",
        "source_quotes": [
            "It was clamped to the floor.",
            "there as a bridge for something passing through the hole and coming to the bed.",
        ],
        "question_type": "multi_hop",
    },
    {
        "question": "How did Holmes deduce there must be a hidden connection between the two bedrooms before he had ever visited the house?",
        "expected_answer": "Helen mentioned she could smell Dr. Roylott's strong Indian cigars from her own room; since no large opening between the rooms had been remarked on at the original inquest, Holmes reasoned it had to be a small one - a ventilator.",
        "source_quotes": [
            "my sister was troubled by the smell of the strong Indian cigars",
            "I deduced a ventilator.",
        ],
        "question_type": "multi_hop",
    },
    {
        "question": "Was the late Mrs. Stoner's total income larger or smaller at the time of her death than it was by the time Helen consulted Holmes?",
        "expected_answer": "Larger at the time of her death - it was 'little short of £1,100' then, but had fallen to 'not more than £750' by the time of the story, due to a fall in agricultural prices.",
        "source_quotes": [
            "little short of £ 1,100, is now, through the",
            "fall in agricultural prices, not more than £ 750.",
        ],
        "question_type": "comparison",
    },
    {
        "question": "Is Dr. Roylott's bedroom larger or smaller than Helen Stoner's?",
        "expected_answer": "Larger - Dr. Roylott's chamber was larger than his stepdaughter's, though just as plainly furnished.",
        "source_quotes": ["chamber was larger than that of his step-daughter,"],
        "question_type": "comparison",
    },
    {
        "question": "How many bedrooms are in the inhabited wing of Stoke Moran, and whose are they?",
        "expected_answer": "Three - Dr. Roylott's, then his stepdaughter who died (Julia's), then Helen's own, in that order along the corridor.",
        "source_quotes": [
            "bedrooms the first is Dr. Roylott’s, the second my sister’s, and",
            "the third my own.",
        ],
        "question_type": "aggregation",
    },
    {
        "question": "List all the physical clues in the bedroom that first convinced Holmes a hidden connection existed between the two rooms.",
        "expected_answer": "Three clues: a dummy bell-rope not connected to any actual bell, a ventilator that opens into the neighboring room instead of to the outside air, and a bed clamped to the floor.",
        "source_quotes": [
            "it’s a dummy",
            "open a ventilator into another room",
            "It was clamped to the floor.",
        ],
        "question_type": "aggregation",
    },
    {
        "question": "Combining what Dr. Roylott claimed about why Helen had to move bedrooms with what Holmes and Helen herself observed about that claim, was Roylott's stated reason actually true?",
        "expected_answer": "No - Roylott claimed repairs to her original room required the move, but Holmes observed there was no pressing need for repairs at that wall, and Helen herself confirms she believed it was an excuse to move her; the real motive was positioning her in the room reachable by the hidden snake-delivery mechanism.",
        "source_quotes": [
            "seem to be any very pressing need for repairs at that end wall.",
            "There were none. I believe that it was an excuse to move me from my",
        ],
        "question_type": "synthesis",
    },
    # --- Expansion to 57 questions (matching the SEC golden set's size) ---
    {
        "question": "What street does Sherlock Holmes live on?",
        "expected_answer": "Baker Street",
        "source_quotes": ["when we were sharing rooms as bachelors in Baker Street."],
        "question_type": "lookup",
    },
    {
        "question": "At what time does Holmes wake Watson at the start of the story?",
        "expected_answer": "A quarter-past seven",
        "source_quotes": ["only a quarter-past seven, I blinked up at him in some surprise, and perhaps"],
        "question_type": "lookup",
    },
    {
        "question": "What is the name of Sherlock Holmes's housekeeper?",
        "expected_answer": "Mrs. Hudson",
        "source_quotes": ["Mrs. Hudson has been knocked up, she retorted upon me, and I on you."],
        "question_type": "lookup",
    },
    {
        "question": "What object in the lady's glove told Holmes she had traveled by train that morning?",
        "expected_answer": "The second half of a return ticket",
        "source_quotes": ["No, but I observe the second half of a return ticket in the palm of your"],
        "question_type": "lookup",
    },
    {
        "question": "How many places was the lady's jacket sleeve spattered with mud, according to Holmes?",
        "expected_answer": "Seven places",
        "source_quotes": ["left arm of your jacket is spattered with mud in no less than seven places."],
        "question_type": "lookup",
    },
    {
        "question": "From which train station did Helen Stoner depart to come see Holmes?",
        "expected_answer": "Leatherhead",
        "source_quotes": ["she. “I started from home before six, reached Leatherhead at twenty past,"],
        "question_type": "lookup",
    },
    {
        "question": "Who is the past client from whom Helen Stoner learned Holmes's address?",
        "expected_answer": "Mrs. Farintosh",
        "source_quotes": ["have heard of you, Mr. Holmes; I have heard of you from Mrs. Farintosh, whom"],
        "question_type": "lookup",
    },
    {
        "question": "What object was at the center of Mrs. Farintosh's earlier case with Holmes?",
        "expected_answer": "An opal tiara",
        "source_quotes": ["concerned with an opal tiara. I think it was before your time, Watson. I can"],
        "question_type": "lookup",
    },
    {
        "question": "What degree did Dr. Roylott obtain before going to India?",
        "expected_answer": "A medical degree",
        "source_quotes": ["from a relative, which enabled him to take a medical degree and went out to"],
        "question_type": "lookup",
    },
    {
        "question": "What was the name of Helen Stoner's mother?",
        "expected_answer": "Mrs. Stoner (the widow of Major-General Stoner)",
        "source_quotes": ["“When Dr. Roylott was in India he married my mother, Mrs. Stoner, the"],
        "question_type": "lookup",
    },
    {
        "question": "How did Helen Stoner's mother die?",
        "expected_answer": "She was killed in a railway accident.",
        "source_quotes": ["England my mother died—she was killed eight years ago in a railway"],
        "question_type": "lookup",
    },
    {
        "question": "What is the name of Percy Armitage's father?",
        "expected_answer": "Mr. Armitage (of Crane Water, near Reading)",
        "source_quotes": ["Armitage—Percy Armitage—the second son of Mr. Armitage, of Crane"],
        "question_type": "lookup",
    },
    {
        "question": "What is the name of the inn where Holmes and Watson stay near Stoke Moran?",
        "expected_answer": "The Crown (Crown Inn)",
        "source_quotes": ["Yes, that is the Crown."],
        "question_type": "lookup",
    },
    {
        "question": "Besides a revolver, what other item does Holmes say they need for the investigation?",
        "expected_answer": "A tooth-brush",
        "source_quotes": ["That and a tooth-brush are, I think, all that we need."],
        "question_type": "lookup",
    },
    {
        "question": "What model of revolver does Holmes recommend Watson bring?",
        "expected_answer": "An Eley's No. 2",
        "source_quotes": ["An Eley’s No. 2 is an excellent argument with"],
        "question_type": "lookup",
    },
    {
        "question": "What object does Dr. Roylott bend during his confrontation with Holmes at Baker Street?",
        "expected_answer": "A steel fire poker",
        "source_quotes": ["poker, and bent it into a curve with his huge brown hands."],
        "question_type": "lookup",
    },
    {
        "question": "What does Holmes do with the bent poker after Dr. Roylott leaves?",
        "expected_answer": "He straightens it back out again.",
        "source_quotes": ["steel poker and, with a sudden effort, straightened it out again."],
        "question_type": "lookup",
    },
    {
        "question": "Which two historical criminal doctors does Holmes compare Dr. Roylott to?",
        "expected_answer": "Palmer and Pritchard",
        "source_quotes": ["Palmer and Pritchard were among the heads of their profession."],
        "question_type": "lookup",
    },
    {
        "question": "What did Helen Stoner see inside Dr. Roylott's safe the one time she looked inside it?",
        "expected_answer": "It was full of papers.",
        "source_quotes": ["Only once, some years ago. I remember that it was full of papers."],
        "question_type": "lookup",
    },
    {
        "question": "What small object does Holmes find on top of the iron safe in Dr. Roylott's room?",
        "expected_answer": "A small saucer of milk",
        "source_quotes": ["“Well, look at this!” He took up a small saucer of milk which stood"],
        "question_type": "lookup",
    },
    {
        "question": "Dr. Roylott would financially benefit if his stepdaughters married, giving him a motive to encourage their marriages. Is that accurate?",
        "expected_answer": "That premise is incorrect - Roylott had the strongest motive to prevent their marriages, since he would lose income from the will, not gain it.",
        "source_quotes": ["not been wasted, since it has proved that he has the very strongest motives for"],
        "question_type": "false_premise",
    },
    {
        "question": "Helen Stoner locked her bedroom door every night purely out of a general habit, unrelated to any specific danger in the house. Why did she lock it?",
        "expected_answer": "That premise is incorrect - she locked it specifically because of Dr. Roylott's dangerous pets (a cheetah and baboon) roaming the grounds, not an unrelated habit.",
        "source_quotes": ["baboon. We had no feeling of security unless our doors were locked."],
        "question_type": "false_premise",
    },
    {
        "question": "Dr. Roylott was well-liked and respected throughout the local village. How did the villagers regard him?",
        "expected_answer": "That premise is incorrect - he was feared, not well-liked; 'the folks would fly at his approach.'",
        "source_quotes": ["the folks would fly at his approach, for he is a man of immense"],
        "question_type": "false_premise",
    },
    {
        "question": "Holmes immediately suspected a trained snake the moment Helen finished describing her sister's death. What was his first theory?",
        "expected_answer": "That premise is incorrect - Holmes's first theory centered on gipsies camping on the property, not a snake; he only reached the snake theory later.",
        "source_quotes": ["of gipsies who are on intimate terms with this old doctor, the fact that we"],
        "question_type": "false_premise",
    },
    {
        "question": "The bell-rope beside the bed was a working bell-pull that could summon the housekeeper. Did it actually function?",
        "expected_answer": "That premise is incorrect - it was a dummy, not even attached to a wire.",
        "source_quotes": ["“No, it is not even attached to a wire. This is very interesting. You can"],
        "question_type": "false_premise",
    },
    {
        "question": "Helen Stoner had the bell-pull installed near her bed at her own request, for convenience. Who actually requested it?",
        "expected_answer": "That premise is incorrect - neither sister requested it; Helen says she never even heard of her sister using it.",
        "source_quotes": ["“No, I never heard of her using it. We used always to get what we wanted"],
        "question_type": "false_premise",
    },
    {
        "question": "When Holmes and Watson entered Dr. Roylott's room after the terrible cry, he was merely asleep. Was he alive?",
        "expected_answer": "That premise is incorrect - he was dead, killed by his own snake; he made 'neither sound nor motion' as they entered.",
        "source_quotes": ["As we entered he made neither sound nor motion."],
        "question_type": "false_premise",
    },
    {
        "question": "Helen Stoner refused to let Holmes and Watson examine the bedrooms, wanting to handle the matter privately. What did she actually offer?",
        "expected_answer": "That premise is incorrect - she actively facilitated their visit, saying she could easily get the housekeeper out of the way.",
        "source_quotes": ["We have a housekeeper now, but she is old and"],
        "question_type": "false_premise",
    },
    {
        "question": "Did Julia's death occur before or after Helen became engaged to Percy Armitage?",
        "expected_answer": "Before - Julia died two years before the story; Helen's own engagement to Percy Armitage began only about a month before the story's events.",
        "source_quotes": [
            "She died just two years ago, and it is of her death that I wish to speak",
            "many years, has done me the honour to ask my hand in marriage. His name is",
        ],
        "question_type": "temporal",
    },
    {
        "question": "Was the ventilator installed before or after Julia's death?",
        "expected_answer": "Before (or around the same time) - Holmes notes 'a curious coincidence of dates: a ventilator is made, a cord is hung, and a lady who sleeps in the bed dies,' implying the alterations preceded her death.",
        "source_quotes": ["Well, there is at least a curious coincidence of dates. A ventilator is"],
        "question_type": "temporal",
    },
    {
        "question": "Is Dr. Roylott present at Stoke Moran while Holmes and Watson examine Helen's bedroom?",
        "expected_answer": "No - he is away in town that day; Helen says it is probable he will be away all day.",
        "source_quotes": ["As it happens, he spoke of coming into town to-day upon some most"],
        "question_type": "temporal",
    },
    {
        "question": "At what hour do Holmes and Watson see the signal light from Miss Stoner's window?",
        "expected_answer": "At eleven o'clock (the stroke of eleven).",
        "source_quotes": ["then, suddenly, just at the stroke of eleven, a single bright light shone out"],
        "question_type": "temporal",
    },
    {
        "question": "Did the repairs to Helen's original bedroom (and her move to the new room) happen before or after she first heard the mysterious whistle in that room?",
        "expected_answer": "Before - the repairs and her move started two days before the story; she only heard the whistle 'last night,' after already having moved.",
        "source_quotes": [
            "Two days ago some repairs were started in the west wing of the building, and my bedroom wall has been pierced,",
            "suddenly heard in the silence of the night the low whistle which had been the",
        ],
        "question_type": "temporal",
    },
    {
        "question": "Did Dr. Roylott visit Sherlock Holmes's Baker Street rooms before or after Helen Stoner's own visit there that same day?",
        "expected_answer": "After - Roylott arrives shortly after Helen leaves, having traced her there; he confirms 'My stepdaughter has been here.'",
        "source_quotes": ["I will do nothing of the kind. My stepdaughter has been here. I have"],
        "question_type": "temporal",
    },
    {
        "question": "List all the animals Dr. Roylott is confirmed to keep as pets.",
        "expected_answer": "A cheetah and a baboon.",
        "source_quotes": [
            "“Ah, yes, of course! Well, a cheetah is just a big cat, and yet a saucer",
            "baboon. We had no feeling of security unless our doors were locked.",
        ],
        "question_type": "aggregation",
    },
    {
        "question": "What three structural features did Helen tell the coroner made her sister's room inaccessible from outside?",
        "expected_answer": "The door (fastened on the inner side), the windows (blocked by iron-barred shutters), and the chimney (barred with four large staples).",
        "source_quotes": [
            "satisfactory cause of death. My evidence showed that the door had been fastened",
            "upon the inner side, and the windows were blocked by old-fashioned shutters",
            "thoroughly examined, with the same result. The chimney is wide, but is barred",
        ],
        "question_type": "aggregation",
    },
    {
        "question": "If only one of the two daughters had married, would that cripple Dr. Roylott's finances less severely than if both had married?",
        "expected_answer": "Yes - if both had married, Roylott would be left with 'a mere pittance'; even one marrying would only 'cripple him to a very serious extent' - serious, but less severe than if both had married.",
        "source_quotes": [
            "this beauty would have had a mere pittance, while even one of them would cripple him to a very serious extent.",
        ],
        "question_type": "comparison",
    },
    {
        "question": "Which happened first - Dr. Roylott's violent encounter with the local blacksmith, or his stepdaughter Julia's death?",
        "expected_answer": "Julia's death came first (two years ago); the blacksmith incident happened much more recently, 'last week.'",
        "source_quotes": [
            "Last week he hurled the local blacksmith over a parapet into a stream,",
            "She died just two years ago, and it is of her death that I wish to speak",
        ],
        "question_type": "comparison",
    },
    {
        "question": "How did Holmes determine Dr. Roylott had a strong financial motive to prevent his stepdaughters' marriages, without anyone stating this motive outright?",
        "expected_answer": "Holmes examined the deceased wife's will and worked out the present value of her investments, discovering the marriage clause would severely cut Roylott's income - inferring a financial motive nobody stated directly.",
        "source_quotes": [
            "“I have seen the will of the deceased wife,” said he. “To",
            "not been wasted, since it has proved that he has the very strongest motives for",
        ],
        "question_type": "multi_hop",
    },
    {
        "question": "How did Holmes conclude the snake had to be trained to return to Dr. Roylott on command, rather than left to attack at random?",
        "expected_answer": "Holmes reasoned the snake had to be recalled before morning light exposed it, and connected this with the saucer of milk found on the safe - concluding Roylott had trained it to return when summoned, using milk as a lure.",
        "source_quotes": [
            "course he must recall the snake before the morning light revealed it to the",
            "He had trained it, probably by the use of the milk which we saw, to return to him when summoned.",
        ],
        "question_type": "multi_hop",
    },
    {
        "question": "Since Dr. Roylott himself died from a snakebite, does that mean he was a victim of the murder plot rather than its perpetrator?",
        "expected_answer": "No - although Roylott died from the very snake he used as his murder weapon, he was the perpetrator of Julia's murder; his own death was an accident (the snake turned on him after Holmes struck at it), not him being victimized by someone else.",
        "source_quotes": [
            "causing it to turn upon its master at the",
            "roused its snakish temper, so that it flew upon the first person it saw.",
        ],
        "question_type": "trap",
    },
]
