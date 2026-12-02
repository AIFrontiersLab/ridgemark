# Data flow

1. Source Data Ingestion: Raw domain documents are indexed into both a lexical index (BM25) and a dense vector index.
2. Query Generation: Domain-specific queries or keywords are generated to retrieve relevant chunks.
3. Hybrid Retrieval: Candidates are retrieved from both indices.
4. Score Fusion & Deduplication: Scores are normalized and fused. Diversity constraints are applied to select a non-redundant, high-quality subset.
5. Pretraining: The curated dataset is used to continue pretraining the base LLM.
6. Evaluation: Model is tested on domain-specific tasks and general benchmarks.

```mermaid
flowchart LR
    client([Client]) --> api[HTTP / CLI adapter]
    api --> bus[[Message bus]]
    bus --> orch{{Orchestrator}}
    orch --> s0["Intake<br/><i>ingest</i>"]
    s0 --> s1["Corpus Retrieval<br/><i>retrieve</i>"]
    s1 --> s2["Signal Enricher<br/><i>enrich</i>"]
    s2 --> s3["Ranking Cache<br/><i>cache</i>"]
    s3 --> s4["Relevance Scorer<br/><i>score</i>"]
    s4 --> s5["Graceful Fallback<br/><i>fallback</i>"]
    s5 --> s6["Access Policy<br/><i>policy</i>"]
    s6 --> s7["Token Budget Governor<br/><i>budget</i>"]
    s7 --> s8["Approval Gate<br/><i>approval</i>"]
    s8 --> s9["Audit Recorder<br/><i>audit</i>"]
    s9 --> s10["Answer Assembly<br/><i>answer</i>"]
    s10 --> out([Outcome: answer or abstain])
    orch -.-> obs[(Metrics / traces / audit)]
    orch -.-> store[(Run repository)]
```

The `PipelineContext` is the only mutable object in a run. Stages read the request,
mutate candidates, and append decisions. Nothing else carries run state.
