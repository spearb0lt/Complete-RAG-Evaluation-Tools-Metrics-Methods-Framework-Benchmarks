# Methodologies & Protocols

*How to run an evaluation rather than what to run. Protocols, experiment designs, verification techniques and data-generation strategies.*

Generated from [`../data/entries.csv`](../data/entries.csv) — do not edit by hand.

## Evaluation designs

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Chunking strategy evaluation](https://research.trychroma.com/evaluating-chunking) | Methodology | Chunking | Retrieval | text | indexing | reference-based | heuristic | development | — | — | — | — | active | [site](https://research.trychroma.com/evaluating-chunking) |
| CI regression evaluation | Methodology | Answer Quality | Reproducibility | any | end-to-end | hybrid | mixed | ci | — | — | — | — | concept | — |
| Component ablation | Methodology | Retrieval | Experimentation | any | end-to-end | hybrid | mixed | development | — | — | — | — | concept | — |
| Cost-aware evaluation | Methodology | Efficiency | Answer Quality | any | end-to-end | hybrid | mixed | production | — | — | — | — | concept | — |
| End-to-end evaluation | Methodology | Answer Quality | Retrieval; Generation | any | end-to-end | hybrid | mixed | production | — | — | — | — | concept | — |
| Error analysis & failure taxonomy | Methodology | Answer Quality | Diagnostics | any | end-to-end | n/a | human | development | — | — | — | — | concept | — |
| Generation-only evaluation | Methodology | Answer Quality | Faithfulness | any | generation | hybrid | mixed | development | — | — | — | — | concept | — |
| Online vs offline evaluation | Methodology | Monitoring | Experimentation | any | end-to-end | hybrid | mixed | production | — | — | — | — | concept | — |
| Query routing evaluation | Methodology | Retrieval | Efficiency | any | retrieval | reference-based | mixed | production | — | — | — | — | concept | — |
| Reference-based evaluation | Methodology | Answer Quality | Correctness | any | end-to-end | reference-based | mixed | offline | — | — | — | — | concept | — |
| Reference-free evaluation | Methodology | Answer Quality | Faithfulness; Grounding | any | end-to-end | reference-free | llm-judge | production | — | — | — | — | concept | — |
| Retrieval-only evaluation | Methodology | Retrieval | Ranking; Recall | any | retrieval | reference-based | heuristic | development | — | — | — | — | concept | — |
| Shadow deployment & canary evaluation | Methodology | Monitoring | Experimentation | any | end-to-end | reference-free | mixed | production | — | — | — | — | concept | — |
| Sliced & cohort evaluation | Methodology | Answer Quality | Fairness | any | end-to-end | hybrid | mixed | production | — | — | — | — | concept | — |

## Judging protocols

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Auepora](https://github.com/YHPeter/Awesome-RAG-Evaluation) | Methodology | Retrieval | Generation; End-to-end | any | end-to-end | hybrid | mixed | offline | MIT | 200 | 2025-04-25 | 2024 | active | [code](https://github.com/YHPeter/Awesome-RAG-Evaluation) · [paper](https://arxiv.org/abs/2405.07437) |
| Human evaluation | Methodology | Answer Quality | Faithfulness; Relevance | any | end-to-end | reference-free | human | offline | — | — | — | — | concept | — |
| [Judge debiasing](https://arxiv.org/abs/2306.05685) | Methodology | Answer Quality | Agreement | any | generation | judge-based | llm-judge | development | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2306.05685) |
| [LLM-as-a-Judge](https://arxiv.org/abs/2306.05685) | Methodology | Answer Quality | Faithfulness; Relevance | any | generation | judge-based | llm-judge | development | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2306.05685) |
| Multi-judge ensembling | Methodology | Answer Quality | Agreement | any | generation | judge-based | llm-judge | development | — | — | — | — | concept | — |
| [Nugget-based evaluation](https://arxiv.org/abs/2411.09607) | Methodology | Answer Quality | Coverage | text | generation | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2411.09607) |
| [RAG Triad](https://www.trulens.org/getting_started/core_concepts/rag_triad/) | Methodology | Faithfulness | Context relevance; Answer relevance | text | end-to-end | reference-free | llm-judge | development | — | — | — | 2023 | active | [site](https://www.trulens.org/getting_started/core_concepts/rag_triad/) |
| Rubric design | Methodology | Answer Quality | Agreement | any | generation | judge-based | mixed | development | — | — | — | — | concept | — |
| [vRAG-Eval](https://arxiv.org/abs/2406.18064) | Methodology | Answer Quality | Correctness; Completeness | text | generation | judge-based | llm-judge | development | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2406.18064) |

<details><summary>Verification notes</summary>

- **vRAG-Eval** — Released with VND-Bench (155 QA pairs across 14 subject areas).

</details>

## Verification methods

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Citation verification | Methodology | Faithfulness | Evidence support | text | generation | reference-free | mixed | production | — | — | — | — | concept | — |
| [FaithJudge](https://github.com/vectara/FaithJudge) | Methodology | Faithfulness | Hallucination | text | generation | hybrid | llm-judge | offline | — | 19 | 2025-11-11 | 2025 | active | [code](https://github.com/vectara/FaithJudge) |
| Groundedness verification | Methodology | Faithfulness | Citation; Evidence support | text | generation | reference-free | mixed | production | — | — | — | — | concept | — |
| Hallucination detection | Methodology | Faithfulness | Grounding | any | generation | reference-free | mixed | production | — | — | — | — | concept | — |
| Judge calibration & meta-evaluation | Methodology | Answer Quality | Agreement | any | end-to-end | hybrid | mixed | development | — | — | — | — | concept | — |

## Data generation

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Contamination detection](https://arxiv.org/abs/2311.09783) | Methodology | Reproducibility | Validity | any | end-to-end | n/a | mixed | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2311.09783) |
| [Generative benchmarking](https://research.trychroma.com/generative-benchmarking) | Methodology | Data generation | Retrieval | text | retrieval | reference-based | llm-judge | development | — | — | — | 2025 | active | [site](https://research.trychroma.com/generative-benchmarking) |
| Golden dataset curation | Methodology | Data generation | Reproducibility | any | data | reference-based | human | development | — | — | — | — | concept | — |
| Synthetic QA generation | Methodology | Data generation | Retrieval; Answer Quality | any | data | reference-based | llm-judge | offline | — | — | — | — | concept | — |
| [Task-specific exam generation](https://arxiv.org/abs/2405.13622) | Methodology | Data generation | Domain coverage | any | data | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2405.13622) |

## Safety methods

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Guardrail evaluation | Methodology | Safety | Efficiency | any | generation | reference-based | mixed | production | — | — | — | — | concept | — |
| Perturbation & counterfactual testing | Methodology | Robustness | Faithfulness | any | end-to-end | reference-based | mixed | ci | — | — | — | — | concept | — |
| [Prompt injection evaluation](https://owasp.org/www-project-top-10-for-large-language-model-applications/) | Methodology | Safety | Agentic; Retrieval | any | end-to-end | reference-free | mixed | ci | — | — | — | — | active | [site](https://owasp.org/www-project-top-10-for-large-language-model-applications/) |
| Red teaming | Methodology | Safety | Robustness | any | end-to-end | reference-free | mixed | ci | — | — | — | — | concept | — |

## Adaptive & self-reflective RAG

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Corrective RAG](https://github.com/HuskyInSalt/CRAG) | Methodology | Robustness | Retrieval | text | end-to-end | hybrid | mixed | offline | — | 470 | 2024-10-08 | 2024 | active | [code](https://github.com/HuskyInSalt/CRAG) · [paper](https://arxiv.org/abs/2401.15884) |
| [Self-RAG](https://github.com/AkariAsai/self-rag) | Methodology | Uncertainty | Robustness; Faithfulness | text | end-to-end | hybrid | mixed | offline | MIT | 2421 | 2024-05-25 | 2023 | active | [code](https://github.com/AkariAsai/self-rag) · [paper](https://arxiv.org/abs/2310.11511) · [site](https://selfrag.github.io) |
| URAG | Methodology | Uncertainty | Answer Quality | text | end-to-end | hybrid | mixed | offline | — | — | — | — | concept | — |
