# Experimental protocol

The study is limited to industrial Safety Data Sheets (SDS). It asks two
questions. Does preserving section boundaries improve retrieval and grounded
answers? Given section-aware chunks, does filtering by the predicted section
help further?

## Core comparisons

| Configuration | Chunking | Retrieval | Section filtering |
|---|---|---|---|
| B0 | Fixed-size | Hybrid | None |
| S0 | Section-aware | Hybrid | None |
| S1 | Section-aware | Hybrid | Deterministic router |
| S2 | Section-aware | Hybrid | Oracle section |

Compare S0 with B0 to isolate chunking and S1 with S0 to isolate routing.
S2 uses the reference section to measure what correct routing could achieve.
Only S2 may use that reference as a retrieval input. Compare the configurations
on the same questions and corpus, holding other settings fixed.

Start with a maximum of **384 tokens** per chunk and **64 tokens** of overlap.
All four configurations combine dense retrieval with BM25 using Reciprocal
Rank Fusion (RRF). RRF combines each chunk's ranks across the two result lists.
The core experiment excludes reranking.

## Development and test separation

Use development questions to refine the deterministic router and select open
settings. Keep test questions, labels and results out of tuning. Before test
evaluation, record the split, parameter values and exact Git revision of the
routing rules. Freeze the rules and apply them unchanged to S1 throughout the
test run. Record any later revision as a separate experiment.

The [router file](../configs/section_router_rules.yaml) is an empty draft.
No rules have been frozen.

## Answer correctness

Use the following predefined scale against the reference answer and the
supporting SDS passage. Record the passage used to justify the score.

| Score | Criterion |
|---|---|
| 0 | The answer is missing, materially wrong, contradicts the SDS or lacks support for its central claim. |
| 1 | The answer gives some correct, supported information but omits a required detail. It contains no material error. |
| 2 | The answer covers all required details accurately and the SDS supports each material claim. |

## Open decisions

Record the split construction, tokenizer, boundary and overlap handling,
dense model, retrieval depth, RRF parameters, evaluation metrics and answer
generation settings here before running the comparisons. None is selected
at initialization.
