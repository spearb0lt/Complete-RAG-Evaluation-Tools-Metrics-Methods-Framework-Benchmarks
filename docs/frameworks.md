# Frameworks & Libraries

*Code you import to compute scores. RAG-native libraries define RAG metrics directly; general harnesses are broader but need wiring for RAG.*

Generated from [`../data/entries.csv`](../data/entries.csv) — do not edit by hand.

## RAG-native evaluation

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ARES](https://github.com/stanford-futuredata/ARES) | Framework | Faithfulness | Retrieval; Answer Quality | text | end-to-end | hybrid | learned-judge | offline | Apache-2.0 | 732 | 2025-03-28 | 2023 | unmaintained | [code](https://github.com/stanford-futuredata/ARES) · [paper](https://arxiv.org/abs/2311.09476) |
| [Athina Evals](https://github.com/athina-ai/athina-evals) | Library | Answer Quality | Faithfulness; Monitoring | text | end-to-end | hybrid | llm-judge | development | — | 301 | 2025-06-06 | 2023 | unmaintained | [code](https://github.com/athina-ai/athina-evals) · [site](https://athina.ai) |
| [AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG) | Framework | Retrieval | Chunking; Answer Quality | text | end-to-end | reference-based | mixed | development | — | 5056 | 2026-08-29 | 2024 | active | [code](https://github.com/Marker-Inc-Korea/AutoRAG) · [paper](https://arxiv.org/abs/2410.20878) |
| [Azure RAG Evaluator](https://github.com/Azure-Samples/rag-evaluator) | Framework | Answer Quality | Faithfulness; Retrieval | text | end-to-end | hybrid | llm-judge | development | — | 0 | 2026-05-16 | 2025 | active | [code](https://github.com/Azure-Samples/rag-evaluator) |
| [BERGEN](https://github.com/naver/bergen) | Library | Retrieval | Answer Quality; Reproducibility | text | end-to-end | reference-based | mixed | offline | — | 280 | 2026-07-14 | 2024 | active | [code](https://github.com/naver/bergen) · [paper](https://arxiv.org/abs/2407.01102) |
| [ContextCheck](https://github.com/Addepto/contextcheck) | Framework | Retrieval | Hallucination; Regression testing | text | end-to-end | hybrid | llm-judge | ci | MIT | 96 | 2024-12-11 | 2024 | unmaintained | [code](https://github.com/Addepto/contextcheck) |
| [continuous-eval](https://github.com/relari-ai/continuous-eval) | Library | Answer Quality | Retrieval; Faithfulness | text | end-to-end | hybrid | mixed | ci | Apache-2.0 | 516 | 2026-08-10 | 2024 | active | [code](https://github.com/relari-ai/continuous-eval) |
| [DeepEval](https://github.com/confident-ai/deepeval) | Library | Faithfulness | Answer Quality; Safety | text | end-to-end | hybrid | llm-judge | ci | Apache-2.0 | 17971 | 2026-08-30 | 2023 | active | [code](https://github.com/confident-ai/deepeval) · [site](https://deepeval.com) |
| [EncouRAGe](https://github.com/uhh-hcds/encourage) | Framework | Retrieval | Answer Quality; Efficiency | text | end-to-end | hybrid | mixed | offline | Apache-2.0 | 18 | 2026-05-25 | 2025 | active | [code](https://github.com/uhh-hcds/encourage) · [paper](https://arxiv.org/abs/2511.04696) |
| [FlashRAG](https://github.com/RUC-NLPIR/FlashRAG) | Framework | Retrieval | Answer Quality; Reproducibility | text | end-to-end | reference-based | mixed | offline | MIT | 3563 | 2026-08-21 | 2024 | active | [code](https://github.com/RUC-NLPIR/FlashRAG) · [paper](https://arxiv.org/abs/2405.13576) |
| [HCMBench](https://github.com/vectara/HCMBench) | Framework | Faithfulness | Hallucination correction | text | generation | reference-based | mixed | offline | MIT | 3 | 2025-05-07 | 2025 | unmaintained | [code](https://github.com/vectara/HCMBench) · [site](https://www.vectara.com/blog/hcmbench-an-evaluation-toolkit-for-hallucination-correction-models) |
| [open-rag-eval](https://github.com/vectara/open-rag-eval) | Framework | Answer Quality | Grounding; Retrieval | text | end-to-end | reference-free | llm-judge | development | Apache-2.0 | 401 | 2026-06-02 | 2025 | active | [code](https://github.com/vectara/open-rag-eval) |
| [RAG Evaluation Harnesses](https://github.com/RulinShao/RAG-evaluation-harnesses) | Framework | Retrieval | Answer Quality | text | end-to-end | reference-based | heuristic | offline | MIT | 25 | 2025-04-26 | 2024 | unmaintained | [code](https://github.com/RulinShao/RAG-evaluation-harnesses) |
| [RAG Experiment Accelerator](https://github.com/microsoft/rag-experiment-accelerator) | Framework | Retrieval | Answer Quality; Experimentation | text | end-to-end | reference-based | mixed | development | — | 310 | 2026-06-19 | 2023 | active | [code](https://github.com/microsoft/rag-experiment-accelerator) |
| [Ragas](https://github.com/vibrantlabsai/ragas) | Library | Faithfulness | Answer Quality; Retrieval | text | end-to-end | reference-free | llm-judge | development | Apache-2.0 | 15547 | 2026-02-24 | 2023 | active | [code](https://github.com/vibrantlabsai/ragas) · [paper](https://arxiv.org/abs/2309.15217) · [site](https://docs.ragas.io) |
| [RAGChecker](https://github.com/amazon-science/RAGChecker) | Framework | Faithfulness | Retrieval; Answer Quality | text | end-to-end | hybrid | llm-judge | offline | Apache-2.0 | 1110 | 2024-12-13 | 2024 | unmaintained | [code](https://github.com/amazon-science/RAGChecker) · [paper](https://arxiv.org/abs/2408.08067) |
| [RAGEval](https://github.com/OpenBMB/RAGEval) | Framework | Domain coverage | Dataset generation; Retrieval | text | end-to-end | reference-based | mixed | offline | — | 236 | 2025-04-02 | 2024 | unmaintained | [code](https://github.com/OpenBMB/RAGEval) · [paper](https://arxiv.org/abs/2408.01262) |
| [RAGLAB](https://github.com/fate-ubw/RAGLAB) | Framework | Retrieval | Answer Quality; Reproducibility | text | end-to-end | reference-based | mixed | offline | MIT | 314 | 2024-10-18 | 2024 | unmaintained | [code](https://github.com/fate-ubw/RAGLAB) · [paper](https://arxiv.org/abs/2408.11381) |
| [RAGnarok-AI](https://github.com/2501Pr0ject/RAGnarok-AI) | Framework | Agentic | Robustness; Retrieval | text | end-to-end | reference-free | mixed | offline | AGPL-3.0 | 15 | 2026-04-18 | 2024 | active | [code](https://github.com/2501Pr0ject/RAGnarok-AI) |
| [RAGVUE](https://arxiv.org/abs/2601.04196) | Framework | Faithfulness | Retrieval; Answer Quality | text | end-to-end | reference-free | llm-judge | development | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2601.04196) |
| [RefChecker](https://github.com/amazon-science/RefChecker) | Framework | Faithfulness | Claim Verification | text | generation | hybrid | llm-judge | offline | Apache-2.0 | 434 | 2025-05-16 | 2024 | archived | [code](https://github.com/amazon-science/RefChecker) · [paper](https://arxiv.org/abs/2405.14486) |
| [Retrieval-QA-Benchmark](https://github.com/myscale/Retrieval-QA-Benchmark) | Framework | Retrieval | Answer Quality | text | end-to-end | reference-based | mixed | offline | GPL-3.0 | 121 | 2024-04-14 | 2023 | unmaintained | [code](https://github.com/myscale/Retrieval-QA-Benchmark) |
| [Tonic Validate](https://github.com/TonicAI/tonic_validate) | Library | Answer Quality | Retrieval; Faithfulness | text | end-to-end | hybrid | llm-judge | development | MIT | 327 | 2025-07-10 | 2023 | unmaintained | [code](https://github.com/TonicAI/tonic_validate) · [site](https://www.tonic.ai/validate) |
| [TruLens](https://github.com/truera/trulens) | Library | Faithfulness | Answer Quality | text | end-to-end | reference-free | llm-judge | development | MIT | 3530 | 2026-08-28 | 2023 | active | [code](https://github.com/truera/trulens) · [site](https://www.trulens.org) |

<details><summary>Verification notes</summary>

- **HCMBench** — Toolkit, not a paper. An earlier draft of this list attached an unrelated arXiv id.

</details>

## General LLM eval harnesses

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Arthur Bench](https://github.com/arthur-ai/bench) | Tool | Answer Quality | Model Comparison | text | generation | hybrid | mixed | development | MIT | 428 | 2026-03-15 | 2023 | active | [code](https://github.com/arthur-ai/bench) |
| [Deepchecks](https://github.com/deepchecks/deepchecks) | Library | Answer Quality | Monitoring; Robustness | any | end-to-end | hybrid | mixed | ci | — | 4049 | 2025-12-28 | 2021 | active | [code](https://github.com/deepchecks/deepchecks) · [site](https://deepchecks.com) |
| [Evalite](https://github.com/mattpocock/evalite) | Framework | Answer Quality | Experimentation; Benchmarking | text | generation | hybrid | mixed | ci | MIT | 1672 | 2026-04-28 | 2024 | active | [code](https://github.com/mattpocock/evalite) · [site](https://evalite.dev) |
| [EvalScope](https://github.com/modelscope/evalscope) | Framework | Answer Quality | Benchmarking; Monitoring | text | end-to-end | hybrid | mixed | offline | Apache-2.0 | 3334 | 2026-08-30 | 2024 | active | [code](https://github.com/modelscope/evalscope) |
| [Evaluate (Hugging Face)](https://github.com/huggingface/evaluate) | Library | General | Metrics; Datasets | any | generation | reference-based | heuristic | offline | Apache-2.0 | 2480 | 2026-07-06 | 2022 | active | [code](https://github.com/huggingface/evaluate) |
| [Giskard](https://github.com/Giskard-AI/giskard-oss) | Library | Faithfulness | Robustness; Safety | text | end-to-end | hybrid | mixed | ci | Apache-2.0 | 5797 | 2026-08-28 | 2022 | active | [code](https://github.com/Giskard-AI/giskard-oss) · [site](https://www.giskard.ai) |
| [GuideLLM](https://github.com/vllm-project/guidellm) | Tool | Efficiency | Inference; Monitoring | any | generation | n/a | heuristic | production | Apache-2.0 | 1557 | 2026-08-30 | 2024 | active | [code](https://github.com/vllm-project/guidellm) |
| [HELM](https://github.com/stanford-crfm/helm) | Framework | General | Answer Quality; Robustness | text | generation | reference-based | mixed | offline | Apache-2.0 | 2892 | 2026-08-01 | 2022 | active | [code](https://github.com/stanford-crfm/helm) · [paper](https://arxiv.org/abs/2211.09110) · [site](https://crfm.stanford.edu/helm/) |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | Framework | Answer Quality | Safety; Agentic | text | generation | hybrid | mixed | offline | MIT | 2663 | 2026-08-30 | 2024 | active | [code](https://github.com/UKGovernmentBEIS/inspect_ai) · [site](https://inspect.aisi.org.uk) |
| [LightEval](https://github.com/huggingface/lighteval) | Framework | Answer Quality | Benchmarking; Retrieval | text | generation | reference-based | mixed | offline | MIT | 2532 | 2026-08-11 | 2024 | active | [code](https://github.com/huggingface/lighteval) |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | Framework | General | Answer Quality; Reasoning | text | generation | reference-based | heuristic | offline | MIT | 13832 | 2026-08-29 | 2021 | active | [code](https://github.com/EleutherAI/lm-evaluation-harness) |
| [OLMES](https://github.com/allenai/olmes) | Framework | Answer Quality | Reproducibility; Benchmarking | text | generation | reference-based | heuristic | offline | Apache-2.0 | 394 | 2026-03-24 | 2024 | active | [code](https://github.com/allenai/olmes) · [paper](https://arxiv.org/abs/2406.08446) |
| [OpenAI Evals](https://github.com/openai/evals) | Framework | Answer Quality | Retrieval; Generation | text | generation | hybrid | llm-judge | offline | — | 19307 | 2026-04-14 | 2023 | active | [code](https://github.com/openai/evals) |
| [OpenBench](https://github.com/groq/openbench) | Framework | Answer Quality | Benchmarking; Reproducibility | text | generation | reference-based | mixed | offline | MIT | 813 | 2026-08-26 | 2025 | active | [code](https://github.com/groq/openbench) |
| [OpenCompass](https://github.com/open-compass/opencompass) | Platform | Answer Quality | Benchmarking; Reproducibility | text | generation | reference-based | mixed | offline | Apache-2.0 | 7377 | 2026-08-27 | 2023 | active | [code](https://github.com/open-compass/opencompass) · [site](https://opencompass.org.cn) |
| [OpenEvals](https://github.com/langchain-ai/openevals) | Library | Answer Quality | Retrieval; Generation | text | end-to-end | hybrid | llm-judge | ci | MIT | 1182 | 2026-08-20 | 2025 | active | [code](https://github.com/langchain-ai/openevals) |
| [promptfoo](https://github.com/promptfoo/promptfoo) | Tool | Agentic | Retrieval; Safety | text | end-to-end | hybrid | mixed | ci | MIT | 24676 | 2026-08-30 | 2023 | active | [code](https://github.com/promptfoo/promptfoo) · [site](https://promptfoo.dev) |
| [syftr](https://github.com/datarobot/syftr) | Framework | Agentic | RAG optimization; Efficiency | text | end-to-end | hybrid | mixed | development | MIT | 345 | 2026-03-04 | 2025 | active | [code](https://github.com/datarobot/syftr) · [paper](https://arxiv.org/abs/2505.20266) |
| [TextGrad](https://github.com/zou-group/textgrad) | Framework | Answer Quality | Prompt optimization | text | generation | reference-free | llm-judge | development | MIT | 3707 | 2025-07-25 | 2024 | unmaintained | [code](https://github.com/zou-group/textgrad) · [paper](https://arxiv.org/abs/2406.07496) |
| [UpTrain](https://github.com/uptrain-ai/uptrain) | Library | Faithfulness | Monitoring; Answer Quality | text | end-to-end | hybrid | llm-judge | development | Apache-2.0 | 2364 | 2024-08-18 | 2023 | unmaintained | [code](https://github.com/uptrain-ai/uptrain) |

## IR evaluation tooling

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ir_datasets](https://github.com/allenai/ir_datasets) | Library | Retrieval | Datasets | text | retrieval | reference-based | heuristic | offline | Apache-2.0 | 390 | 2026-05-28 | 2021 | active | [code](https://github.com/allenai/ir_datasets) · [paper](https://arxiv.org/abs/2103.02280) · [site](https://ir-datasets.com) |
| [ir_measures](https://github.com/terrierteam/ir_measures) | Library | Retrieval | Ranking quality | text | retrieval | reference-based | heuristic | offline | Apache-2.0 | 102 | 2026-02-17 | 2021 | active | [code](https://github.com/terrierteam/ir_measures) |
| [Pyserini](https://github.com/castorini/pyserini) | Library | Retrieval | Reproducibility | text | retrieval | reference-based | heuristic | offline | Apache-2.0 | 2154 | 2026-08-30 | 2021 | active | [code](https://github.com/castorini/pyserini) · [paper](https://arxiv.org/abs/2102.10073) |
| [PyTerrier](https://github.com/terrier-org/pyterrier) | Framework | Retrieval | Ranking quality; Experimentation | text | retrieval | reference-based | heuristic | offline | MPL-2.0 | 514 | 2026-08-27 | 2020 | active | [code](https://github.com/terrier-org/pyterrier) · [site](https://pyterrier.readthedocs.io) |
| [pytrec_eval](https://github.com/cvangysel/pytrec_eval) | Library | Retrieval | Ranking quality | text | retrieval | reference-based | heuristic | offline | MIT | 351 | 2023-10-10 | 2018 | unmaintained | [code](https://github.com/cvangysel/pytrec_eval) |
| [RankEval](https://github.com/hpclab/rankeval) | Library | Retrieval | Ranking quality | text | retrieval | reference-based | heuristic | offline | MPL-2.0 | 89 | 2020-08-14 | 2017 | unmaintained | [code](https://github.com/hpclab/rankeval) |
| [ranx](https://github.com/AmenRa/ranx) | Library | Retrieval | Ranking quality; Fusion | text | retrieval | reference-based | heuristic | offline | MIT | 693 | 2025-08-07 | 2021 | active | [code](https://github.com/AmenRa/ranx) · [paper](https://link.springer.com/chapter/10.1007/978-3-030-99739-7_30) |
| [rerankers](https://github.com/AnswerDotAI/rerankers) | Library | Retrieval | Reranking | text | retrieval | n/a | heuristic | development | Apache-2.0 | 1631 | 2025-12-20 | 2024 | active | [code](https://github.com/AnswerDotAI/rerankers) · [paper](https://arxiv.org/abs/2408.17344) |
| [trec_eval](https://github.com/usnistgov/trec_eval) | Tool | Retrieval | Ranking quality | text | retrieval | reference-based | heuristic | offline | — | 281 | 2026-07-20 | 1990 | active | [code](https://github.com/usnistgov/trec_eval) |
| [zbench](https://github.com/zeroentropy-ai/zbench) | Framework | Retrieval | Reranking | text | retrieval | reference-based | mixed | offline | — | 66 | 2025-07-24 | 2025 | unmaintained | [code](https://github.com/zeroentropy-ai/zbench) |

<details><summary>Verification notes</summary>

- **ranx** — ECIR 2022; no arXiv preprint. Earlier draft of this list pointed at an unrelated arXiv id.

</details>

## Document parsing & chunking

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Chonkie](https://github.com/feyninc/chonkie) | Library | Chunking | Efficiency | text | indexing | n/a | heuristic | development | MIT | 4711 | 2026-08-26 | 2024 | active | [code](https://github.com/feyninc/chonkie) · [site](https://chonkie.ai) |
| [Chunking Evaluation](https://github.com/brandonstarxel/chunking_evaluation) | Framework | Chunking | Retrieval | text | indexing | reference-based | heuristic | development | MIT | 509 | 2025-12-13 | 2024 | active | [code](https://github.com/brandonstarxel/chunking_evaluation) · [site](https://research.trychroma.com/evaluating-chunking) |
| [Docling](https://github.com/docling-project/docling) | Library | Document parsing | Multimodal | multimodal | indexing | reference-based | heuristic | development | MIT | 65757 | 2026-08-30 | 2024 | active | [code](https://github.com/docling-project/docling) · [paper](https://arxiv.org/abs/2408.09869) |
| [Marker](https://github.com/datalab-to/marker) | Tool | Document parsing | Multimodal | multimodal | indexing | reference-based | heuristic | development | Apache-2.0 | 39393 | 2026-08-27 | 2023 | active | [code](https://github.com/datalab-to/marker) |
| [MinerU](https://github.com/opendatalab/MinerU) | Tool | Document parsing | Multimodal | multimodal | indexing | reference-based | heuristic | development | — | 78808 | 2026-08-30 | 2024 | active | [code](https://github.com/opendatalab/MinerU) · [paper](https://arxiv.org/abs/2409.18839) |
| [Nougat](https://github.com/facebookresearch/nougat) | Tool | Document parsing | Multimodal | multimodal | indexing | reference-based | heuristic | development | MIT | 10066 | 2025-02-21 | 2023 | unmaintained | [code](https://github.com/facebookresearch/nougat) · [paper](https://arxiv.org/abs/2308.13418) |
| [olmOCR](https://github.com/allenai/olmocr) | Tool | Document parsing | Multimodal | multimodal | indexing | reference-based | heuristic | development | Apache-2.0 | 19405 | 2026-03-25 | 2025 | active | [code](https://github.com/allenai/olmocr) · [paper](https://arxiv.org/abs/2502.18443) |
| [Unstructured](https://github.com/Unstructured-IO/unstructured) | Library | Document parsing | Retrieval | multimodal | indexing | n/a | heuristic | development | Apache-2.0 | 15363 | 2026-08-28 | 2022 | active | [code](https://github.com/Unstructured-IO/unstructured) · [site](https://unstructured.io) |

## Synthetic data generation

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [DataMorgana](https://arxiv.org/abs/2501.12789) | Tool | Robustness | Data generation; Agentic | text | data | reference-based | mixed | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2501.12789) |

## Security & red-teaming

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [garak](https://github.com/NVIDIA/garak) | Tool | Safety | Robustness | text | generation | reference-free | heuristic | ci | Apache-2.0 | 9078 | 2026-08-25 | 2023 | active | [code](https://github.com/NVIDIA/garak) · [paper](https://arxiv.org/abs/2406.11036) · [site](https://garak.ai) |
| [Guardrails AI](https://github.com/guardrails-ai/guardrails) | Framework | Safety | Answer Quality | text | generation | reference-free | mixed | production | Apache-2.0 | 7335 | 2026-08-27 | 2023 | active | [code](https://github.com/guardrails-ai/guardrails) · [site](https://www.guardrailsai.com) |
| [LLM Guard](https://github.com/protectai/llm-guard) | Library | Safety | Privacy | text | generation | reference-free | heuristic | production | MIT | 3206 | 2026-07-08 | 2023 | archived | [code](https://github.com/protectai/llm-guard) |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Framework | Safety | Robustness | text | generation | reference-free | mixed | production | — | 7031 | 2026-08-27 | 2023 | active | [code](https://github.com/NVIDIA-NeMo/Guardrails) · [paper](https://arxiv.org/abs/2310.10501) |
| [PurpleLlama](https://github.com/meta-llama/PurpleLlama) | Framework | Safety | Robustness | any | generation | reference-free | mixed | production | — | 4372 | 2026-08-18 | 2023 | active | [code](https://github.com/meta-llama/PurpleLlama) |
| [PyRIT](https://github.com/Azure/PyRIT) | Framework | Safety | Robustness; Agentic | any | generation | reference-free | mixed | ci | MIT | 116 | 2026-03-25 | 2024 | archived | [code](https://github.com/Azure/PyRIT) |
| [Rebuff](https://github.com/protectai/rebuff) | Library | Safety | Robustness | text | generation | reference-free | mixed | production | Apache-2.0 | 1520 | 2024-08-07 | 2023 | archived | [code](https://github.com/protectai/rebuff) |

<details><summary>Verification notes</summary>

- **LLM Guard** — llm-guard.com no longer resolves; use the repository.

</details>

## Domain-specific: medical

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [MedRAG](https://github.com/gzxiong/MedRAG) | Toolkit | Domain-specific | Retrieval; Answer Quality | text | end-to-end | reference-based | heuristic | offline | — | 590 | 2025-05-08 | 2024 | unmaintained | [code](https://github.com/gzxiong/MedRAG) · [paper](https://arxiv.org/abs/2402.13178) |

## Domain-specific: science

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [PaperQA / LitQA](https://github.com/Future-House/paper-qa) | Framework | Domain-specific | Retrieval; Grounding | text | end-to-end | reference-based | mixed | offline | Apache-2.0 | 9125 | 2026-08-26 | 2023 | active | [code](https://github.com/Future-House/paper-qa) · [paper](https://arxiv.org/abs/2312.07559) |

## Graph & structured RAG

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [GraphRAG](https://github.com/microsoft/graphrag) | Framework | Retrieval | Multihop; Summarisation | text | end-to-end | hybrid | llm-judge | development | MIT | 35743 | 2026-08-24 | 2024 | active | [code](https://github.com/microsoft/graphrag) · [paper](https://arxiv.org/abs/2404.16130) |
| [HippoRAG](https://github.com/OSU-NLP-Group/HippoRAG) | Framework | Retrieval | Multihop | text | retrieval | reference-based | heuristic | offline | MIT | 3971 | 2026-08-23 | 2024 | active | [code](https://github.com/OSU-NLP-Group/HippoRAG) · [paper](https://arxiv.org/abs/2405.14831) |
| [LightRAG](https://github.com/HKUDS/LightRAG) | Framework | Retrieval | Efficiency; Multihop | text | end-to-end | hybrid | mixed | development | MIT | 39275 | 2026-08-30 | 2024 | active | [code](https://github.com/HKUDS/LightRAG) · [paper](https://arxiv.org/abs/2410.05779) |

## RAG orchestration with evaluation

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Haystack](https://github.com/deepset-ai/haystack) | Framework | Retrieval | Answer Quality | any | end-to-end | hybrid | mixed | production | Apache-2.0 | 26365 | 2026-08-30 | 2020 | active | [code](https://github.com/deepset-ai/haystack) · [site](https://haystack.deepset.ai) |
| [LangChain](https://github.com/langchain-ai/langchain) | Framework | Agentic | Retrieval | any | end-to-end | n/a | mixed | development | MIT | 145293 | 2026-08-30 | 2022 | active | [code](https://github.com/langchain-ai/langchain) · [site](https://www.langchain.com) |
| [LlamaIndex](https://github.com/run-llama/llama_index) | Framework | Retrieval | Agentic; Answer Quality | any | end-to-end | hybrid | llm-judge | development | MIT | 51923 | 2026-08-29 | 2022 | active | [code](https://github.com/run-llama/llama_index) · [site](https://docs.llamaindex.ai) |
