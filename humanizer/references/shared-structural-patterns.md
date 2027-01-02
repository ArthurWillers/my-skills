# Shared Structural AI Writing Patterns (Language-Agnostic)

Single authoritative catalog of **structural** AI tells shared by `humanizer` (EN) and `humanizer-pt` (PT-BR). Language-specific word lists live in `humanizer/references/english-patterns.md` and `humanizer-pt/references/padroes-pt-br.md`. Adapted from `blader/humanizer` (MIT) and `hardikpandya/stop-slop` (MIT).

*Remember the false-positive guard: a single isolated match proves nothing — act when patterns cluster in the same passage or hurt clarity.*

## A. Staging Instead of Stating
1. **Binary "Not X, but Y" contrast:** invents a strawman position nobody held (*"Not just a tool, a paradigm shift"* / *"Não é só X, é Y"*). Cut the negative half and state Y directly. Keep only genuine corrections or real trade-offs where both halves inform. Also catch broken *"only X, but also Y"* / *"not only X, but also Y"* hiding a plain list.
2. **One-line closers & dramatic fragments:** a closing verdict repeating the paragraph (*"That's the real win"*, *"Let that sink in"*, *"Ultimately..."*) or a single event stretched across choppy one-word fragments. End on the concrete fact or consequence; stop after cutting a generic moral.
3. **Fake-profound aphorisms:** *"at its core"*, *"the architecture of"*, *"the currency of"*. Keep metaphors that clarify an unfamiliar concept; replace pompous framing with what actually happened.
4. **Staged run-up / throat-clearing:** announcing the next sentence instead of saying it (*"Here's what you need to know"*, *"Let's dive in"*, *"The part nobody tells you?"*). Start directly on the fact.
5. **Arguing with nobody:** dismissing an imaginary objection (*"I'm not saying X doesn't matter"*, *"A tempting approach would be..."*). Keep only real reader trade-offs.

## B. Metronomic Rhythm
6. **Forced triads:** padding two real items with a third synonym to sound complete (*"connection, collaboration, and community"*), or repeating the same 3-beat template across paragraphs (example → imagined benefit → lesson).
7. **Repeated sentence openings & uniform length:** consecutive sentences repeating the same subject/length like a metronome. Combine or vary entry points unless intentional rhetoric.
8. **Universal em-dash connector:** chaining clauses with repeated `—` instead of clear syntax or punctuation. Preserve deliberate pauses, dialogue dashes, ranges (`20–25`), and code/CLI flags. *(Weak alone.)*
9. **Stacked qualifiers / hedges:** *"could potentially arguably suggest"*. Collapse redundancy while preserving genuine uncertainty, legal/safety caveats, and exact modality (`may` stays `may`).
10. **Missing actor / inanimate agency:** passive voice hiding responsibility or abstract nouns acting like people (*"the decision emerges"*). Name who did what unless the actor is genuinely irrelevant/unknown or genre requires impersonal tone.

## C. Inflation & Borrowed Authority
11. **Inflated significance:** turning a routine update (14 min → 11 min) into a historic milestone or sweeping industry shift, or bolting on an imagined scene (*"You feel it on a Tuesday afternoon"*). End on the real result.
12. **Shallow trailing participial clauses:** tacking *"...highlighting / underscoring / reflecting / ensuring..."* onto a fact to smuggle in unearned interpretation. Keep only concrete consequences.
13. **Sales & brochure language:** empty superlatives (*breathtaking, groundbreaking, seamless, next-level*) standing in for concrete facts (numbers, dates, observable behavior).
14. **Borrowed authority:** *"Experts say"* or vague prestige appeals replacing evidence. Cite the specific source and claim, or delete.
15. **Avoiding plain verbs (`is`, `are`, `has`):** replacing simple verbs with *"serves as"*, *"stands as"*, *"boasts"*, *"features"*.

## D. Formatting & Leftovers
16. **Decorative bold & label-echo lists:** bolding every noun or writing `- **Search:** Search now supports...` where plain sentences read faster. Keep bold for genuine definitions, warnings, or scannable comparisons.
17. **Decorative headings & emojis:** emoji-prefixed sections and clever headers that hide what the section contains. Prefer plain sentence-case headings.
18. **Chatbot residue & meta-narration:** leftover greetings/sign-offs (*"Great question!"*, *"Hope this helps!"*), knowledge-cutoff guesses, headings repeated verbatim in sentence one, and self-narration (*"The table below compares..."*, *"The rest of this essay..."*).
19. **Wrong-reader recap:** re-explaining context the reader just supplied before giving the answer. Lead with the answer/decision.
