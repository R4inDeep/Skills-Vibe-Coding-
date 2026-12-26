# No-AI-slop reference

Adapted from the no-ai-slop editing idea (petergyang/no-ai-slop, MIT). The goal is writing that sounds like a specific person wrote it for a specific reader, not text generated to sound impressive.

## Two jobs

- **Edit**: rewrite text to remove slop while preserving voice, facts, and intent. Minimum effective edit.
- **Detect**: point at slop with quoted lines and the pattern name. Do not rewrite unless asked.

## Principles

1. **Preserve voice.** Keep the author's register, contractions, humor, asides, and level of formality. The edit should sound more like the author, not more like the editor.
2. **Minimum effective edit.** Fix what is broken. Do not rewrite clean sentences.
3. **Be specific.** Real names, numbers, file paths, and actions beat vague claims. "Cuts p95 from 840ms to 120ms" beats "significantly improves performance".
4. **Active voice.** A person or system does something to something. "The worker retries the job" beats "the job is retried".
5. **Portability test.** If a sentence could appear unchanged in any article about the topic, it says nothing. Replace it with something only true here, or cut it.
6. **Vary rhythm.** Mix short and long sentences. Uniform sentence length and paragraph shapes read as generated.
7. **Stop when the point is made.** No recap, no uplift, no closing line that reframes everything grandly.

## Banned words and phrases

Replace with the concrete thing, or delete.

| Banned | Use instead |
|---|---|
| delve, dive into, dig into | look at, read, examine, debug |
| foster | encourage, create, support |
| leverage, utilize | use |
| facilitate | help, make possible, run |
| empower | let, allow, give |
| streamline | simplify, speed up, cut steps |
| robust | reliable, tested, handles X |
| cutting-edge, state-of-the-art, next-generation | newer, or name the specific feature |
| paradigm shift | change (name it) |
| game changer, game-changing | describe the actual effect |
| tapestry, realm, beacon, symphony | delete or name the thing literally |
| multifaceted, meticulous, intricate, paramount | specific adjectives or none |
| transformative, elevate, embark, supercharge, harness, unlock | start, use, improve (say how) |
| ever-evolving, fast-paced landscape, in today's world | delete |
| seamless, holistic, synergy, ecosystem (when not literal) | delete |
| it's worth noting that, it's important to note | delete the frame, keep the fact |
| needless to say, at the end of the day, ultimately | delete |
| in conclusion, to sum up, in summary | delete the heading and recap |
| comprehensive solution, robust solution, powerful tool | name what it does |

Also cut: "navigate the complexities of", "in the ever-changing world of", "a testament to", "plays a crucial role in", "stands as a", "not only X but also Y" as decoration.

## Slop patterns to remove

1. **Binary contrasts.** "It's not just X, it's Y." "This isn't about X, it's about Y." State Y directly.
2. **Throat-clearing openers.** "Here's the thing." "Let's be honest." "In today's world." Start with the point.
3. **Faux-insight setups.** "What nobody tells you is..." "The dirty secret of..." Just give the information.
4. **Colon reveals.** "And the best part? X." "Here's why: X." Use a normal sentence.
5. **Superficial analysis.** "This means that..." followed by a claim with no mechanism. Show how or why.
6. **Importance puffery.** "Plays a vital role." "This is crucial because..." If everything matters, nothing does.
7. **Interpretive metadiscourse.** "What's interesting here is..." "Notice how..." Let the reader judge.
8. **Weasel attribution.** "Experts say", "studies show", "many developers agree" with no source. Name the source or remove the claim.
9. **Fake-strong verbs.** "Leverages", "harnesses", "unlocks", "drives" where the action is mundane. Use the mundane verb.
10. **Synonym cycling.** Calling the same thing three names to avoid repetition. Repeat the clear term.
11. **Negative listing.** "No setup. No config. No hassle. Just results." State what it does.
12. **Dramatic fragmentation.** "And that changes everything." "That's it. That's the whole point." Fold into a sentence or delete.
13. **Robotic rhythm.** Every paragraph three sentences, every sentence same length, every section same shape. Vary it.
14. **Rhetorical question setups.** "Why does this matter?" "Sound familiar?" Answer directly.
15. **Fake-profound kickers.** Final line that inflates the topic into a life lesson or industry truth. Delete it.
16. **Summary-recap endings.** Restating the section you just wrote. Delete.
17. **Triadic lists everywhere.** Three adjectives, three clauses, three bullets as a tic. Keep lists only when they are genuinely parallel.
18. **Formatting slop.** Bold on every other phrase, bullet for a single sentence, headers over one-line sections, emoji section markers. Use formatting to aid scanning, not to decorate.
19. **Em dash overuse.** One per paragraph is plenty; replace extras with a period, comma, or colon. Prefer plain hyphens in technical docs.
20. **Hedge stacking.** "It might arguably be somewhat useful in many cases." Commit or cut.
21. **Transition filler.** "Moreover", "Furthermore", "Additionally" at the start of every other sentence. Order the ideas so no connector is needed.
22. **CEO speak.** "Drive impact", "move the needle", "circle back", "unlock value". Say the action.

## Pattern collection for detect mode

When detecting, quote the line, name the pattern from the list above, and give a one-line fix direction. Do not rewrite the whole document.

## Edit mode checklist

- [ ] Each sentence carries information or voice; filler removed.
- [ ] Banned words replaced with plain equivalents or deleted.
- [ ] Binary contrasts, colon reveals, faux insight, and rhetorical setups rewritten as direct statements.
- [ ] Summary-recap and fake-profound endings removed.
- [ ] Rhythm varied; no run of same-shape paragraphs.
- [ ] Formatting reduced to what helps scanning; no emoji.
- [ ] Facts, numbers, names, caveats, and the author's voice preserved.
- [ ] Portability test applied to every generic claim.

## Special cases

- **Technical docs:** clarity beats personality. Keep exact identifiers, commands, and error strings verbatim. Remove marketing adjectives.
- **Commit messages:** imperative mood, what and why, one or two sentences. No "This commit does...".
- **Error messages:** what happened, what the user can do. No jokes, no "Oops".
- **UI copy:** short, concrete, no exclamation marks, no "Oops", no "Let's" cheerleading, no emoji.
- **User replies:** lead with the answer or result. Skip commentary on the question.
