# Product Requirements — Autoplay / Phase 1

## 1. Product vision

Autoplay is an autonomous, model-agnostic creative production studio. Phase 1 validates whether a multi-agent system can originate and develop an emotionally engaging, coherent contemporary psychological-drama novel from a deliberately ordinary premise.

The initial experiment is not optimized for maximum output volume. It is optimized for measurable narrative quality, character differentiation, continuity, and controlled autonomy.

## 2. First experiment

- Genre: contemporary psychological drama.
- Tone: balanced; emotionally meaningful without being relentlessly bleak.
- Audience orientation: thematic depth associated with seinen and relational sensitivity often associated with shoujo; this is a creative direction, not a strict demographic label.
- Setting: ordinary, recognizable, contemporary life.
- Extraordinary premise or speculative elements: none required.
- Pilot: one story, three to four central characters, five chapters.
- Initial chapter target: 1,500–2,500 words, configurable.
- Point of view: third-person limited by default; the creative department may justify another choice in the story proposal.
- Production mode: autonomous drafting and revision within configured budgets and retry limits. Publishing externally is out of scope.

## 3. Goals

1. Produce distinct, psychologically plausible characters.
2. Give characters independent motivations, contradictions, defenses, and evolving relationships.
3. Create causally connected scenes and chapters where ordinary events have emotional consequences.
4. Preserve canon, timeline, character state, and unresolved threads across chapters.
5. Compare model and prompt configurations using repeatable evaluations.
6. Record provenance, token usage, latency, estimated cost, model identifiers, and revision history.
7. Export approved chapters and structured story data for future manga and animation pipelines.

## 4. Non-goals for Phase 1

- Automatic Wattpad publishing or account interaction.
- Manga page generation and anime/video production.
- Training or fine-tuning foundation models.
- Fully autonomous spending without hard limits.
- Claiming that an LLM score is an objective measure of literary quality.

## 5. User and system workflow

1. Creative director proposes multiple story concepts from the experiment brief.
2. A separate selection/evaluation step chooses a concept against explicit criteria.
3. World/story bible and character dossiers are generated.
4. A story planner creates an arc outline and chapter briefs.
5. The writer drafts a chapter using only approved canon and the chapter brief.
6. Independent critics evaluate narrative, characterization, romance/relationships, dialogue, pacing, style, and continuity.
7. A revision planner converts criticism into prioritized, actionable changes.
8. The writer revises within a bounded number of cycles.
9. A continuity gate checks timeline, knowledge, locations, relationships, and unresolved events.
10. Approved artifacts are versioned and exported; canon updates are committed only after approval.

## 6. Autonomy and safety controls

- No external publication, purchases, paid API upgrades, or public communication in Phase 1.
- API spend must have configurable per-run and monthly ceilings.
- Each workflow has maximum retries and a maximum revision count.
- Every model call and state transition is logged without storing secrets.
- Failed or contradictory outputs are quarantined; they must not silently update canon.
- Human intervention is reserved for budget exhaustion, repeated failures, policy/licensing uncertainty, or explicit approval gates.

## 7. Quality gates

A chapter cannot be approved solely because it reaches a numeric score. Hard failures include:
- Contradictions with established canon.
- Unmotivated character behavior that breaks established characterization.
- Missing or materially altered required events.
- Unresolved factual/continuity errors.
- Plagiarism or close imitation concerns.
- Incomplete or malformed output.

Proposed rubric weights are documented in `docs/benchmark.md`. Scores are diagnostic signals and must be calibrated against human review.

## 8. Success criteria for the pilot

- Five chapters produced with traceable versions and costs.
- No unresolved critical continuity defects at release.
- Character identities are distinguishable in a blind scene-attribution test.
- Independent evaluators can explain character motivations using textual evidence.
- Relationship changes are earned by on-page events rather than asserted by narration.
- A human reader judges the story coherent and emotionally engaging enough to continue.
- Results include failure cases and model comparisons, not only the best sample.

## 9. Deliverables

- Story bible and canon records.
- Character dossiers and relationship-state history.
- Five approved chapter manuscripts.
- Chapter summaries, timeline events, and unresolved-thread records.
- Visual-reference briefs suitable for later adaptation.
- Benchmark report with model, prompt, cost, latency, revision, and quality data.
