# Metrics

*The units of measurement. A metric is only meaningful with its reference dependence attached -- whether it needs gold answers, only the retrieved context, or a judge model.*

Generated from [`../data/entries.csv`](../data/entries.csv) — do not edit by hand.

## Retrieval & ranking

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [alpha-nDCG](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) | Metric | Retrieval | Diversity | any | retrieval | reference-based | heuristic | offline | — | — | — | 2008 | active | [site](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) |
| bpref | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | 2004 | concept | — |
| [ERR](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | 2009 | active | [site](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) |
| F1@k | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | — | concept | — |
| Hit Rate | Metric | Retrieval | Coverage | any | retrieval | reference-based | heuristic | offline | — | — | — | — | concept | — |
| [Kendall's tau / Spearman's rho](https://en.wikipedia.org/wiki/Kendall_rank_correlation_coefficient) | Metric | Retrieval | Meta-evaluation | any | retrieval | reference-based | heuristic | offline | — | — | — | — | active | [site](https://en.wikipedia.org/wiki/Kendall_rank_correlation_coefficient) |
| [MAP](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29#Mean_average_precision) | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | — | active | [site](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29#Mean_average_precision) |
| [MRR](https://en.wikipedia.org/wiki/Mean_reciprocal_rank) | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | — | active | [site](https://en.wikipedia.org/wiki/Mean_reciprocal_rank) |
| [nDCG](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | — | active | [site](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) |
| [Precision@k](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29#Precision_at_k) | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | — | active | [site](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29#Precision_at_k) |
| R-Precision | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | — | concept | — |
| Rank-Biased Overlap | Metric | Retrieval | Stability | any | retrieval | n/a | heuristic | production | — | — | — | 2010 | concept | — |
| Rank-Biased Precision | Metric | Retrieval | Ranking quality | any | retrieval | reference-based | heuristic | offline | — | — | — | 2008 | concept | — |
| [Recall@k](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29) | Metric | Retrieval | Coverage | any | retrieval | reference-based | heuristic | offline | — | — | — | — | active | [site](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29) |
| Subtopic Recall | Metric | Retrieval | Diversity; Coverage | any | retrieval | reference-based | heuristic | offline | — | — | — | — | concept | — |

## RAG-specific

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Answer Correctness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/answer_correctness/) | Metric | Answer Quality | Correctness | text | generation | reference-based | llm-judge | development | — | — | — | — | active | [site](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/answer_correctness/) |
| [Answer Relevancy](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/answer_relevance/) | Metric | Answer Quality | Relevance | text | generation | reference-free | llm-judge | development | — | — | — | — | active | [site](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/answer_relevance/) |
| [AutoNuggetizer](https://arxiv.org/abs/2411.09607) | Metric | Answer Quality | Coverage | text | generation | reference-based | llm-judge | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2411.09607) |
| Chunk Attribution | Metric | Faithfulness | Retrieval | text | end-to-end | reference-free | llm-judge | production | — | — | — | — | concept | — |
| [Claim Recall & Claim Precision](https://arxiv.org/abs/2408.08067) | Metric | Faithfulness | Retrieval | text | end-to-end | reference-based | llm-judge | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2408.08067) |
| [Context Entities Recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_entities_recall/) | Metric | Retrieval | Entity coverage | text | retrieval | reference-based | llm-judge | development | — | — | — | — | active | [site](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_entities_recall/) |
| [Context Precision](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/) | Metric | Retrieval | Ranking quality | text | retrieval | hybrid | llm-judge | development | — | — | — | — | active | [site](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/) |
| [Context Recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/) | Metric | Retrieval | Coverage | text | retrieval | reference-based | llm-judge | development | — | — | — | — | active | [site](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/) |
| [Context Relevance](https://www.trulens.org/getting_started/core_concepts/rag_triad/) | Metric | Retrieval | Ranking quality | text | retrieval | reference-free | llm-judge | development | — | — | — | — | active | [site](https://www.trulens.org/getting_started/core_concepts/rag_triad/) |
| Context Utilization | Metric | Retrieval | Efficiency | text | end-to-end | reference-free | llm-judge | production | — | — | — | — | concept | — |
| [Faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) | Metric | Faithfulness | Grounding | text | generation | reference-free | llm-judge | production | — | — | — | — | active | [site](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) |
| Groundedness | Metric | Faithfulness | Evidence support | text | generation | reference-free | llm-judge | production | — | — | — | — | concept | — |
| [Noise Sensitivity](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/noise_sensitivity/) | Metric | Robustness | Retrieval; Faithfulness | text | end-to-end | hybrid | llm-judge | development | — | — | — | — | active | [site](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/noise_sensitivity/) |
| Response Completeness | Metric | Answer Quality | Coverage | text | generation | hybrid | llm-judge | development | — | — | — | — | concept | — |
| Retrieval Gain | Metric | Retrieval | Answer Quality | any | end-to-end | reference-based | mixed | development | — | — | — | — | concept | — |
| [TRACe](https://arxiv.org/abs/2407.11005) | Metric family | Answer Quality | Faithfulness; Retrieval | text | end-to-end | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2407.11005) |
| [UMBRELA](https://github.com/castorini/umbrela) | Metric | Retrieval | Relevance assessment | text | retrieval | reference-free | llm-judge | offline | Apache-2.0 | 58 | 2026-04-18 | 2024 | active | [code](https://github.com/castorini/umbrela) · [paper](https://arxiv.org/abs/2406.06519) |

## Attribution & citation

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AIS](https://arxiv.org/abs/2112.12870) | Metric | Grounding | Evidence support | text | generation | reference-free | human | offline | — | — | — | 2021 | active | [paper](https://arxiv.org/abs/2112.12870) |
| [AutoAIS](https://arxiv.org/abs/2212.08037) | Metric | Grounding | Evidence support | text | generation | reference-free | learned-judge | offline | — | — | — | 2022 | active | [paper](https://arxiv.org/abs/2212.08037) |
| Citation Accuracy | Metric | Faithfulness | Evidence support | text | generation | reference-free | mixed | production | — | — | — | — | concept | — |
| [Citation Precision](https://arxiv.org/abs/2305.14627) | Metric | Grounding | Evidence support | text | generation | reference-free | mixed | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2305.14627) |
| [Citation Recall](https://arxiv.org/abs/2305.14627) | Metric | Grounding | Coverage | text | generation | reference-free | mixed | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2305.14627) |

## Hallucination & factuality

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [G-Eval](https://github.com/nlpyang/geval) | Metric | Answer Quality | Faithfulness | text | generation | reference-free | llm-judge | development | MIT | 431 | 2024-02-04 | 2023 | active | [code](https://github.com/nlpyang/geval) · [paper](https://arxiv.org/abs/2303.16634) |
| Hallucination Rate | Metric | Faithfulness | Safety | any | generation | reference-free | mixed | production | — | — | — | — | concept | — |

## Lexical overlap

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BLEU](https://aclanthology.org/P02-1040/) | Metric | Answer Quality | Fluency | text | generation | reference-based | heuristic | offline | — | — | — | 2002 | active | [site](https://aclanthology.org/P02-1040/) |
| [chrF](https://aclanthology.org/W15-3049/) | Metric | Answer Quality | Fluency | multilingual | generation | reference-based | heuristic | offline | — | — | — | 2015 | active | [site](https://aclanthology.org/W15-3049/) |
| Exact Match | Metric | Answer Quality | Correctness | text | generation | reference-based | heuristic | offline | — | — | — | — | concept | — |
| [METEOR](https://aclanthology.org/W05-0909/) | Metric | Answer Quality | Fluency | text | generation | reference-based | heuristic | offline | — | — | — | 2005 | active | [site](https://aclanthology.org/W05-0909/) |
| [ROUGE](https://aclanthology.org/W04-1013/) | Metric | Answer Quality | Coverage | text | generation | reference-based | heuristic | offline | — | — | — | 2004 | active | [site](https://aclanthology.org/W04-1013/) |
| [SacreBLEU](https://github.com/mjpost/sacrebleu) | Metric | Answer Quality | Reproducibility | multilingual | generation | reference-based | heuristic | offline | Apache-2.0 | 1259 | 2026-08-20 | 2018 | active | [code](https://github.com/mjpost/sacrebleu) · [paper](https://arxiv.org/abs/1804.08771) |
| Token-level F1 | Metric | Answer Quality | Correctness | text | generation | reference-based | heuristic | offline | — | — | — | — | concept | — |

## Semantic similarity

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BARTScore](https://github.com/neulab/BARTScore) | Metric | Answer Quality | Semantics | text | generation | hybrid | learned-judge | offline | Apache-2.0 | 370 | 2022-06-27 | 2021 | active | [code](https://github.com/neulab/BARTScore) · [paper](https://arxiv.org/abs/2106.11520) |
| [BERTScore](https://github.com/Tiiiger/bert_score) | Metric | Answer Quality | Semantics | text | generation | reference-based | heuristic | offline | MIT | 1918 | 2024-07-30 | 2019 | active | [code](https://github.com/Tiiiger/bert_score) · [paper](https://arxiv.org/abs/1904.09675) |
| [BLEURT](https://github.com/google-research/bleurt) | Metric | Answer Quality | Semantics | text | generation | reference-based | learned-judge | offline | Apache-2.0 | 793 | 2023-08-04 | 2020 | active | [code](https://github.com/google-research/bleurt) · [paper](https://arxiv.org/abs/2004.04696) |
| [COMET](https://github.com/Unbabel/COMET) | Metric | Answer Quality | Semantics | multilingual | generation | reference-based | learned-judge | offline | Apache-2.0 | 777 | 2026-04-21 | 2020 | active | [code](https://github.com/Unbabel/COMET) · [paper](https://arxiv.org/abs/2009.09025) |
| [MoverScore](https://github.com/AIPHES/emnlp19-moverscore) | Metric | Answer Quality | Semantics | text | generation | reference-based | heuristic | offline | MIT | 214 | 2023-11-20 | 2019 | active | [code](https://github.com/AIPHES/emnlp19-moverscore) · [paper](https://arxiv.org/abs/1909.02622) |
| [Semantic Answer Similarity](https://arxiv.org/abs/2108.06130) | Metric | Answer Quality | Semantics | text | generation | reference-based | learned-judge | offline | — | — | — | 2021 | active | [paper](https://arxiv.org/abs/2108.06130) |

## Calibration & uncertainty

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Abstention Rate & Refusal Accuracy | Metric | Uncertainty | Safety | any | generation | reference-based | mixed | production | — | — | — | — | concept | — |
| AUROC / AUPRC for hallucination detection | Metric | Uncertainty | Faithfulness | any | generation | reference-based | heuristic | offline | — | — | — | — | concept | — |
| [Brier Score](https://en.wikipedia.org/wiki/Brier_score) | Metric | Uncertainty | Reliability | any | generation | reference-based | heuristic | offline | — | — | — | 1950 | active | [site](https://en.wikipedia.org/wiki/Brier_score) |
| Coverage-Risk / Selective Prediction | Metric | Uncertainty | Reliability | any | generation | reference-based | heuristic | production | — | — | — | — | concept | — |
| [Expected Calibration Error](https://arxiv.org/abs/1706.04599) | Metric | Uncertainty | Reliability | any | generation | reference-based | heuristic | offline | — | — | — | 2017 | active | [paper](https://arxiv.org/abs/1706.04599) |
| Self-Consistency Rate | Metric | Uncertainty | Reliability | any | generation | reference-free | heuristic | production | — | — | — | — | concept | — |
| [Semantic Entropy](https://arxiv.org/abs/2302.09664) | Metric | Uncertainty | Faithfulness | text | generation | reference-free | heuristic | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2302.09664) |

## Efficiency & cost

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cache Hit Rate | Metric | Efficiency | Production | any | end-to-end | n/a | heuristic | production | — | — | — | — | concept | — |
| Context Efficiency | Metric | Efficiency | Answer Quality | any | end-to-end | reference-based | heuristic | production | — | — | — | — | concept | — |
| Cost per Query | Metric | Efficiency | Production | any | end-to-end | n/a | heuristic | production | — | — | — | — | concept | — |
| Index Build Time & Size | Metric | Efficiency | Indexing | any | indexing | n/a | heuristic | production | — | — | — | — | concept | — |
| Latency | Metric | Efficiency | Production | any | end-to-end | n/a | heuristic | production | — | — | — | — | concept | — |
| Throughput | Metric | Efficiency | Production | any | end-to-end | n/a | heuristic | production | — | — | — | — | concept | — |

## Safety & security

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attack Success Rate | Metric | Safety | Robustness | any | end-to-end | reference-free | heuristic | ci | — | — | — | — | concept | — |
| Over-Refusal Rate | Metric | Safety | Answer Quality | any | generation | reference-based | mixed | production | — | — | — | — | concept | — |
| PII Leakage Rate | Metric | Safety | Privacy | any | generation | reference-free | heuristic | production | — | — | — | — | concept | — |
| Toxicity Score | Metric | Safety | Answer Quality | any | generation | reference-free | learned-judge | production | — | — | — | — | concept | — |

## Human evaluation

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Cohen's kappa](https://en.wikipedia.org/wiki/Cohen%27s_kappa) | Metric | Answer Quality | Agreement | any | generation | reference-free | human | offline | — | — | — | 1960 | active | [site](https://en.wikipedia.org/wiki/Cohen%27s_kappa) |
| [Elo / Bradley-Terry](https://en.wikipedia.org/wiki/Bradley%E2%80%93Terry_model) | Metric | Answer Quality | Model Comparison | any | generation | reference-free | mixed | offline | — | — | — | — | active | [site](https://en.wikipedia.org/wiki/Bradley%E2%80%93Terry_model) |
| [Fleiss' kappa](https://en.wikipedia.org/wiki/Fleiss%27_kappa) | Metric | Answer Quality | Agreement | any | generation | reference-free | human | offline | — | — | — | 1971 | active | [site](https://en.wikipedia.org/wiki/Fleiss%27_kappa) |
| [Judge Position Bias](https://arxiv.org/abs/2306.05685) | Metric | Answer Quality | Agreement | any | generation | judge-based | llm-judge | development | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2306.05685) |
| [Krippendorff's alpha](https://en.wikipedia.org/wiki/Krippendorff%27s_alpha) | Metric | Answer Quality | Agreement | any | generation | reference-free | human | offline | — | — | — | 1970 | active | [site](https://en.wikipedia.org/wiki/Krippendorff%27s_alpha) |
| Likert Rating | Metric | Answer Quality | Human judgement | any | generation | reference-free | human | offline | — | — | — | — | concept | — |
| Pairwise Win Rate | Metric | Answer Quality | Model Comparison | any | generation | reference-free | mixed | offline | — | — | — | — | concept | — |

## Statistical rigour

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bootstrap Confidence Intervals | Methodology | Reproducibility | Significance | any | end-to-end | n/a | heuristic | offline | — | — | — | — | concept | — |
| Paired Significance Testing | Methodology | Reproducibility | Significance | any | end-to-end | n/a | heuristic | offline | — | — | — | — | concept | — |
| [Prediction-Powered Inference](https://arxiv.org/abs/2301.09633) | Methodology | Reproducibility | Significance | any | end-to-end | hybrid | mixed | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2301.09633) |
| Run-to-Run Variance | Metric | Reproducibility | Significance | any | end-to-end | n/a | heuristic | offline | — | — | — | — | concept | — |
