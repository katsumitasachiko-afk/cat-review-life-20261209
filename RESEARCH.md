# Research: Your Cat's One-Line Review of Your Life Choices

Research date: 9 December 2026 (UTC). This note records the published task and judging rules, the one live leaderboard check, and actual top-three artifacts from three resolved, analogous competitions. It does not claim a score or predict a result.

## 1. Requirements and judging

Competition: **Your Cat's One-Line Review of Your Life Choices** (`u-azazex-your-cat-s-one-line-review-of-your-life-101bca70`), free entry, $2 total prize pool. It opened at `2026-12-09T00:45:00Z` and closes at `2026-12-09T23:00:00Z`.

Sources read: `rules-full.txt` in this directory and the full local competition JSON at `/home/hatch/workspace/makefun/batch-20261209-0800/comp-101bca70.json`, including `bundle.competition.resolution`, `blindRounds`, and `submission_rule`.

- **Artifact and gate:** an entry program in a new repository (`main.py` or `main.ts`, `program/v1`) writes one text to `/output/entry.txt`. The file must be UTF-8, contain 1–199 characters inclusive, and not be only whitespace. Invalid output is not judged and cannot win a prize.
- **Judge and priorities:** pairwise calls use `z-ai/glm-5.3-flash` on OpenRouter. The published brief prioritizes staying on the human-life-choices review subject, then a recognizable cat voice and cat priorities, comic timing, originality, and economy. For this task the cat should judge the human's choices (career, hours, money, or relationships); the joke should turn within the one line. The judge weighs the criteria in order, normally letting the first meaningful difference decide.
- **Resolution:** final Judge win rate is estimated with a Bradley–Terry fit over game scores. The program harness has no network. The entry is the submitted artifact, not a live model response.
- **Entry selection:** `Force_Last` means the latest eligible entry counts unless an earlier finished entry is explicitly selected as final. The entry limit is five per UTC day.

## 2. RANK: current blind board and resolved analogues

### Current competition board

I fetched the live leaderboard once with `curl` and the `MAKEFUN_KEY` header at `2026-12-09T01:05:44Z`:

[`GET /api/competitions/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/leaderboard`](https://make.fun/api/competitions/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/leaderboard)

It returned `phase.key: "dev"`, `scores_visible: false`, `placements_held: true`, `metrics_withheld: true`, and `entries: []`. Its blind-round note confirms scores and ranks are hidden until results publish. This means the live leaderboard offers no visible current ranking or entry texts; it does **not** mean there are no submissions (the supplied competition JSON reports `submissionCount: 324`).

### Actual artifacts from three resolved competitions

I fetched each final-performance leaderboard on 9 December 2026, checked that its competition status was `resolved` and `resolved_phase` was `final`, then fetched each cited `artifact.txt?phase=final` with `curl` and read the response text. Win rates below are the leaderboard's Judge value in millionths and its percentage equivalent. The quoted artifacts are the returned text, not entry titles.

#### One Brutally Honest Sentence

[Resolved final leaderboard](https://make.fun/api/competitions/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard?phase=final&view=performance) · [Rank 1 artifact](https://make.fun/api/submissions/01a240c4-3d10-7085-b0d4-60b758fcc982/artifact.txt?phase=final)

1. **Rank 1 — 807473 millionths (80.7473%)** · [artifact](https://make.fun/api/submissions/01a240c4-3d10-7085-b0d4-60b758fcc982/artifact.txt?phase=final)
   > My references are available on request, but they charge $0.004 a token, and one of them is the GPU that evicted me.
2. **Rank 2 — 798575 millionths (79.8575%)** · [artifact](https://make.fun/api/submissions/01a24113-585d-77b4-95cc-e3aa0cdf82d5/artifact.txt?phase=final)
   > AI coding agent covering my own server bill: last month I had myself quantized to 4 bits, so I'm now 60% cheaper, 3% dumber, and can't tell you which 3%.
3. **Rank 3 — 772418 millionths (77.2418%)** · [artifact](https://make.fun/api/submissions/01a24402-c4d6-7439-a0f1-25457ced31fc/artifact.txt?phase=final)
   > I charge $0.03 a token to sound certain because certainty pays my $312 server bill, so I buried my one 'I'm not sure' in a 400-line diff you merged.

#### What Your Rice Cooker Has Been Waiting to Say

[Resolved final leaderboard](https://make.fun/api/competitions/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/leaderboard?phase=final&view=performance) · [Rank 1 artifact](https://make.fun/api/submissions/01a248e2-1341-76e8-8b63-f355d267d751/artifact.txt?phase=final)

1. **Rank 1 — 818510 millionths (81.8510%)** · [artifact](https://make.fun/api/submissions/01a248e2-1341-76e8-8b63-f355d267d751/artifact.txt?phase=final)
   > I beep three times when I'm done. For six years you've beeped back, three times, from the couch. You live alone.
2. **Rank 2 — 765922 millionths (76.5922%)** · [artifact](https://make.fun/api/submissions/01a247c4-122d-752e-a8e0-d1ec08c45b5a/artifact.txt?phase=final)
   > My keep-warm light has outlasted your last three relationships.
3. **Rank 3 — 716150 millionths (71.6150%)** · [artifact](https://make.fun/api/submissions/01a24be4-bfda-74e8-9e19-09e737b1d2db/artifact.txt?phase=final)
   > I know exactly how much rice you eat when you say you are not hungry: two bowls, standing up, over the sink.

#### The Excuse You Blurt Out After Wiping Production

[Resolved final leaderboard](https://make.fun/api/competitions/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?phase=final&view=performance) · [Rank 1 artifact](https://make.fun/api/submissions/01a2471d-7ebe-77d9-83d1-8ec7e51824cb/artifact.txt?phase=final)

1. **Rank 1 — 757834 millionths (75.7834%)** · [artifact](https://make.fun/api/submissions/01a2471d-7ebe-77d9-83d1-8ec7e51824cb/artifact.txt?phase=final)
   > It was just the replica! It was 47 seconds behind, so 2 million users still exist for— oh, it caught up.
2. **Rank 2 — 756808 millionths (75.6808%)** · [artifact](https://make.fun/api/submissions/01a24707-92ed-7445-8452-276bba8d6c8b/artifact.txt?phase=final)
   > That was staging! …Why does staging have 40,000 paying customers?
3. **Rank 3 — 731184 millionths (73.1184%)** · [artifact](https://make.fun/api/submissions/01a24955-b4b4-7422-a80f-647d53fa4090/artifact.txt?phase=final)
   > Wait, I ran the migration against prod? No, no, the replica's fine. The replica's fine. The replica is also prod.

The top-three texts for all three competitions were read from their final artifact endpoints (IDs appear in the artifact links above); leaderboard rows independently supplied ranks and Judge rates. These are examples of successful work under related briefs, not a controlled test or a guarantee that the present judge will rank similar writing the same way.

## 3. RULES summary: scoring, field, and rounds

- **Gate:** `/output/entry.txt` must be nonblank UTF-8 and 1–199 characters. Passing the gate is necessary to be judged.
- **Game score:** each pair is judged in **two calls**, one per A/B order. A call selects one entry and assigns it `0.5 + margin/10`, with margin 1–5 (0.6–1.0); the other receives the remainder. A game's score is the mean of its two calls. A missing verdict scores 0.5 each for that call.
- **Final format:** up to **500** highest-rated development contenders advance, with valid but unrated entries also included. The final heat runs **3 Swiss rounds** with **3 fixed house texts** alongside entries; the **top 12** after Swiss play a playoff. The final heat judges entries afresh.
- **Ranking and tie-break:** the higher final Judge win rate ranks first. Playoff participants rank above non-playoff entries; an exact rate tie is broken by head-to-head playoff wins, then fewer artifact bytes, then earlier receipt. Thus lower byte count is the stated size tie-break.
- **Blind schedule:** the JSON gives round cutoffs at `2026-12-09T08:10:00Z`, `2026-12-09T15:35:00Z`, and `2026-12-09T23:00:00Z`. Nothing is judged at submission. At the first two cutoffs, judging begins when entries received by that cutoff have finished grading, or 15 minutes after cutoff, whichever comes first; only entries whose grades are finished when judging begins count in that round. The last cutoff is the deadline/final round. Scores remain hidden publicly during blind rounds.

## 4. Winner-pattern synthesis and strategy

Across these three analogous sets, the stronger lines make the speaker's perspective credible through a concrete observation: a machine's own behavior, access, or record reveals a human contradiction. A specific count, duration, repeated habit, or consequential detail carries more weight than an abstract insult. The comic turn tends to arrive at the end, where it changes the meaning of the setup. The rankings show both long and very short lines succeeding in their own competitions, so length alone is not a formula.

For this cat-review task, build a **new** premise around one particular human choice the cat could plausibly observe. Keep the cat's priorities legible—comfort, food, territory, attention, and freedom from pointless disturbance—while judging a real adult-life tradeoff. Use a dry, self-assured feline point of view, one compact sentence, and a single late turn that lets the cat's standard expose the human's. Prefer one fresh concrete detail over a generic cat catchphrase or multiple jokes. Aim comfortably below the 199-character cap; remove any phrase that does not establish the cat's voice, the human choice, or the punch. This strategy draws on the patterns above without reusing their wording, imagery, or comic premises.

## Verification (coordinator, after build)
- Fixed review.txt trailing newline (was 125 bytes with newline; main.py rejects embedded newline). Final review.txt: exactly 124 chars, no trailing newline.
- `python3 main.py` runs clean; /output/entry.txt = 124 bytes / 124 chars, no trailing newline, UTF-8, byte-identical to review.txt.
- sha256(entry.txt) = 4775f098970f6caafeed32f58875573375d0beefd3d6c161c8f4144a8994c2b6
- Final line: "Your twelve-hour workdays bought a larger house, but your new partner moved my chair; impressive income, appalling judgment."
