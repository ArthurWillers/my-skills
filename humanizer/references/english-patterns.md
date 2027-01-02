# English AI Patterns, Phrase Cuts & Quick Check

Language-specific companion to [shared-structural-patterns.md](shared-structural-patterns.md). Adapted from `blader/humanizer` (MIT) and `hardikpandya/stop-slop` (MIT).

## 1. High-Frequency English AI Tells (Watch for Clusters)
- **Stock praise / vague nouns:** *crucial, pivotal, enduring, intricate, meaningful, robust, seamless, transformative, groundbreaking, landscape, tapestry, testament, ecosystem, journey, paradigm, unlock, elevate, supercharge, leverage, foster, delve, underscore, showcase, quietly.*
- **Throat-clearing openers:** *"Here's the thing"*, *"Here's what you need to know"*, *"Let's dive in"*, *"I'm thrilled to announce"*, *"At the end of the day"*, *"It's worth noting that"*, *"In today's fast-paced world..."*.
- **Stacked hedges & filler connectors:** *"Additionally"*, *"Moreover"*, *"Furthermore"* opening every paragraph; *"could potentially"*, *"might arguably"*, *"it is important to note that"*.
- **Verb bloat:** *"serves as"* → `is`; *"boasts / features"* → `has`; *"was involved in X with responsibility for Y"* → `did Y at X`; *"associated with / linked to"* → name the exact relationship when known.
- **Hyphenated modifier overload:** *"a well-documented, future-proof, user-centric process"* → plain predicates where hyphens aren't required.

## 2. Before / After Anchors
- **Staging:** *"We're thrilled to unveil a seamless new way to manage your subscription. With just a few clicks, you can now pause your membership for up to three months."* → *"You can now pause your membership for up to three months."*
- **Inflation:** *"Additionally, the widespread adoption of pasta is an enduring testament to Italian influence on the Somali culinary landscape."* → *"Pasta dishes such as baasto became common in Somalia under Italian colonial rule."*
- **Closer:** *"I called my sister to tell her I got the job. She screamed so loudly I had to hold the phone away from my ear. That's the power of family support."* → *"When I called to tell my sister I got the job, she screamed so loudly I had to hold the phone away from my ear."*
- **Shallow -ing:** *"The last bus now leaves at 11:15, accommodating workers whose shifts end at 11."* → *"If your shift ends at 11, you have 15 minutes to catch the last bus. It leaves at 11:15."*
- **Wrong reader:** *"As you know, we agreed we need 99% of requests under 400ms. Results are in: 99.4%. So yes, we can ship today."* → *"Yes, we can ship today. 99.4% of 41,228 requests finished under 400ms, beating our 99% target."*

## 3. Fast Quality Check (From `stop-slop`)
Before delivering revised English prose, check silently:
- Any unnecessary adverbs or throat-clearing openers?
- Any *"not X, it's Y"* or closing pull-quote moral?
- Three consecutive sentences matching length or opening?
- Any passive voice or inanimate subject hiding a real actor?
- Directness, rhythm, trust, authenticity, density — if any dimension feels stiff, revise that passage only.
