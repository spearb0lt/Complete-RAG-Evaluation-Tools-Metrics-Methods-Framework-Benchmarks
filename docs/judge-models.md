# Judge & Factuality Models

*Models that do the scoring: hallucination detectors, NLI-based factuality checkers and open-weight judge models. Validate any of these against human labels on your own data before trusting them.*

Generated from [`../data/entries.csv`](../data/entries.csv) — do not edit by hand.

## Factuality models

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AlignScore](https://github.com/yuh-zha/AlignScore) | Model | Faithfulness | Factual consistency | text | generation | reference-free | learned-judge | offline | MIT | 168 | 2024-03-11 | 2023 | active | [code](https://github.com/yuh-zha/AlignScore) · [paper](https://arxiv.org/abs/2305.16739) |
| [FactCC](https://github.com/salesforce/factCC) | Model | Faithfulness | Factual consistency | text | generation | reference-free | learned-judge | offline | BSD-3-Clause | 305 | 2025-05-01 | 2019 | archived | [code](https://github.com/salesforce/factCC) · [paper](https://arxiv.org/abs/1910.12840) |
| [Lynx](https://huggingface.co/PatronusAI/Llama-3-Patronus-Lynx-70B-Instruct) | Model | Faithfulness | Hallucination | text | generation | reference-free | learned-judge | production | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2407.08488) · [site](https://huggingface.co/PatronusAI/Llama-3-Patronus-Lynx-70B-Instruct) |
| [MiniCheck](https://github.com/Liyan06/MiniCheck) | Model | Faithfulness | Factual consistency | text | generation | reference-free | learned-judge | production | Apache-2.0 | 218 | 2025-08-27 | 2024 | active | [code](https://github.com/Liyan06/MiniCheck) · [paper](https://arxiv.org/abs/2404.10774) |
| [QAFactEval](https://github.com/salesforce/QAFactEval) | Model | Faithfulness | Factual consistency | text | generation | reference-free | mixed | offline | BSD-3-Clause | 58 | 2026-06-02 | 2021 | active | [code](https://github.com/salesforce/QAFactEval) · [paper](https://arxiv.org/abs/2112.08542) |
| [QuestEval](https://github.com/ThomasScialom/QuestEval) | Model | Faithfulness | Factual consistency | text | generation | reference-free | mixed | offline | MIT | 106 | 2024-03-04 | 2021 | active | [code](https://github.com/ThomasScialom/QuestEval) · [paper](https://arxiv.org/abs/2103.12693) |
| [SAFE](https://github.com/google-deepmind/long-form-factuality) | Methodology | Faithfulness | Factuality | text | generation | reference-free | mixed | offline | — | 692 | 2026-06-18 | 2024 | active | [code](https://github.com/google-deepmind/long-form-factuality) · [paper](https://arxiv.org/abs/2403.18802) |
| [SummaC](https://github.com/tingofurro/summac) | Model | Faithfulness | Factual consistency | text | generation | reference-free | learned-judge | offline | Apache-2.0 | 109 | 2025-01-30 | 2021 | active | [code](https://github.com/tingofurro/summac) · [paper](https://arxiv.org/abs/2111.09525) |
| [TRUE](https://arxiv.org/abs/2204.04991) | Benchmark | Faithfulness | Meta-evaluation | text | generation | reference-based | mixed | offline | — | — | — | 2022 | active | [paper](https://arxiv.org/abs/2204.04991) |
| [TrueTeacher](https://arxiv.org/abs/2305.11171) | Model | Faithfulness | Factual consistency | multilingual | generation | reference-free | learned-judge | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2305.11171) |
| [Vectara HHEM](https://huggingface.co/vectara/hallucination_evaluation_model) | Model | Faithfulness | Hallucination | text | generation | reference-free | learned-judge | production | — | — | — | 2023 | active | [site](https://huggingface.co/vectara/hallucination_evaluation_model) |

## Open judge models

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Atla Selene](https://huggingface.co/AtlaAI/Selene-1-Mini-Llama-3.1-8B) | Model | Answer Quality | Reproducibility | text | generation | judge-based | llm-judge | production | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2501.17195) · [site](https://huggingface.co/AtlaAI/Selene-1-Mini-Llama-3.1-8B) |
| [Auto-J](https://github.com/GAIR-NLP/auto-j) | Model | Answer Quality | Model Comparison | text | generation | judge-based | llm-judge | offline | — | 253 | 2024-01-18 | 2023 | active | [code](https://github.com/GAIR-NLP/auto-j) · [paper](https://arxiv.org/abs/2310.05470) |
| [CompassJudger](https://github.com/open-compass/CompassJudger) | Model | Answer Quality | Model Comparison | multilingual | generation | judge-based | llm-judge | offline | Apache-2.0 | 121 | 2025-07-15 | 2024 | active | [code](https://github.com/open-compass/CompassJudger) · [paper](https://arxiv.org/abs/2410.16256) |
| [CritiqueLLM](https://github.com/thu-coai/CritiqueLLM) | Model | Answer Quality | Model Comparison | multilingual | generation | judge-based | llm-judge | offline | — | 148 | 2024-07-01 | 2023 | active | [code](https://github.com/thu-coai/CritiqueLLM) · [paper](https://arxiv.org/abs/2311.18702) |
| [GLIDER](https://huggingface.co/PatronusAI/glider) | Model | Answer Quality | Reproducibility | multilingual | generation | judge-based | llm-judge | production | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2412.14140) · [site](https://huggingface.co/PatronusAI/glider) |
| [JudgeLM](https://github.com/baaivision/JudgeLM) | Model | Answer Quality | Model Comparison | text | generation | judge-based | llm-judge | offline | Apache-2.0 | 441 | 2025-02-11 | 2023 | active | [code](https://github.com/baaivision/JudgeLM) · [paper](https://arxiv.org/abs/2310.17631) |
| [PandaLM](https://github.com/WeOpenML/PandaLM) | Model | Answer Quality | Model Comparison | text | generation | judge-based | llm-judge | offline | Apache-2.0 | 925 | 2024-05-22 | 2023 | active | [code](https://github.com/WeOpenML/PandaLM) · [paper](https://arxiv.org/abs/2306.05087) |
| [Prometheus](https://github.com/prometheus-eval/prometheus-eval) | Model | Answer Quality | Reproducibility | text | generation | judge-based | llm-judge | offline | Apache-2.0 | 1107 | 2025-04-25 | 2024 | active | [code](https://github.com/prometheus-eval/prometheus-eval) · [paper](https://arxiv.org/abs/2405.01535) |

<details><summary>Verification notes</summary>

- **Atla Selene** — Selene Mini; a 70B variant is also released.

</details>

## Safety classifiers

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Granite Guardian](https://github.com/ibm-granite/granite-guardian) | Model | Safety | Faithfulness | text | generation | reference-free | learned-judge | production | Apache-2.0 | 171 | 2026-08-26 | 2024 | active | [code](https://github.com/ibm-granite/granite-guardian) · [paper](https://arxiv.org/abs/2412.07724) |
| [Llama Guard](https://github.com/meta-llama/PurpleLlama) | Model | Safety | Content moderation | text | generation | reference-free | learned-judge | production | — | 4372 | 2026-08-18 | 2023 | active | [code](https://github.com/meta-llama/PurpleLlama) · [paper](https://arxiv.org/abs/2312.06674) |
| [ShieldGemma](https://huggingface.co/google/shieldgemma-2b) | Model | Safety | Content moderation | text | generation | reference-free | learned-judge | production | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2407.21772) · [site](https://huggingface.co/google/shieldgemma-2b) |
| [WildGuard](https://github.com/allenai/wildguard) | Model | Safety | Content moderation | text | generation | reference-free | learned-judge | production | — | 138 | 2024-12-02 | 2024 | active | [code](https://github.com/allenai/wildguard) · [paper](https://arxiv.org/abs/2406.18495) |
