# Drafts — The Worst Sentence in a Code Review (≤280 chars)

## Candidate 1
I'm not saying your PR caused the outage, but the outage did start the exact minute it merged.

## Candidate 2
LGTM — I skimmed the first file and the variable names looked confident.

## Candidate 3
This is fine, but could you rewrite it so the next person who reads it hates you slightly less than I do right now?

## Pick
Candidate 1. Specific about real review work (a PR, a merge, an outage with a timestamp), sounds exactly like something a person would actually say in a review, and the "I'm not saying… but" dodge is the fresh angle — a passive-aggressive accusation dressed as innocence. Candidate 2 is a decent joke but leans on the stock "didn't read it" complaint; candidate 3 is generic meanness with no code-review specificity.

## Revision 1
"I'm not saying your PR caused the outage, but the outage did start the exact minute it merged." (96 chars)
Tighten: "did start" → "started" saves a word and sounds more spoken. "the exact minute it merged" is the sting — keep it. New version:
I'm not saying your PR caused the outage, but the outage started the exact minute it merged.

## Revision 2
Final polish: the sentence is one line, names the PR, the merge, and the outage — all three review-specific anchors. Considered adding "and the on-call agrees with me" — rejected, it dilutes the punch and adds a second voice. Keep revision 1 as final.

## Final entry text
I'm not saying your PR caused the outage, but the outage started the exact minute it merged.
