# Trade-offs

## Selective Domain Adaptation

- **Pros:** 
- **Cons:** While less resource-intensive, it risks incomplete domain adaptation if the selected layers do not fully capture the domain's linguistic intricacies. Hybrid retrieval offers a more robust foundation for general continued pretraining.

## Selected: Hybrid Retrieval and Preprocessing

Provides the highest quality data by leveraging both lexical precision and semantic breadth. Essential for domains where specific terminology is critical.

## Built-in vs learned scoring

The lexical reference scorer is deterministic and dependency-free; learned scorers improve relevance at the cost of latency, cost, and reproducibility.

## Degrade vs fail

Non-critical stages degrade to protect availability; policy and answer assembly fail to protect correctness.
