# Leaderboards

*Live public rankings. Useful for orientation, but leaderboard position rarely transfers to a specific corpus and task.*

Generated from [`../data/entries.csv`](../data/entries.csv) — do not edit by hand.

## Agentic

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html) | Leaderboard | Agentic | Tool use | text | generation | reference-based | heuristic | offline | — | — | — | 2024 | active | [site](https://gorilla.cs.berkeley.edu/leaderboard.html) |

## Faithfulness

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Galileo Hallucination Index](https://galileo.ai/hallucinationindex) | Leaderboard | Faithfulness | Hallucination | text | generation | reference-free | learned-judge | offline | — | — | — | 2023 | active | [site](https://galileo.ai/hallucinationindex) |
| [LLM-AggreFact Leaderboard](https://huggingface.co/datasets/lytang/LLM-AggreFact) | Leaderboard | Faithfulness | Meta-evaluation | text | generation | reference-based | mixed | offline | — | — | — | 2024 | active | [site](https://huggingface.co/datasets/lytang/LLM-AggreFact) |
| [Vectara Hallucination Leaderboard](https://github.com/vectara/hallucination-leaderboard) | Leaderboard | Faithfulness | Hallucination | text | generation | reference-free | learned-judge | offline | Apache-2.0 | 3311 | 2026-05-11 | 2023 | active | [code](https://github.com/vectara/hallucination-leaderboard) |

<details><summary>Verification notes</summary>

- **LLM-AggreFact Leaderboard** — Hugging Face Space endpoint rejects unauthenticated API checks; dataset page used as the verified link.

</details>

## General LLM

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AlpacaEval](https://github.com/tatsu-lab/alpaca_eval) | Leaderboard | Answer Quality | Model Comparison | text | generation | judge-based | llm-judge | offline | Apache-2.0 | 2013 | 2025-08-09 | 2023 | active | [code](https://github.com/tatsu-lab/alpaca_eval) · [paper](https://arxiv.org/abs/2404.04475) · [site](https://tatsu-lab.github.io/alpaca_eval/) |
| [Arena-Hard](https://github.com/lmarena/arena-hard-auto) | Leaderboard | Answer Quality | Model Comparison | text | generation | judge-based | llm-judge | offline | Apache-2.0 | 1062 | 2025-06-21 | 2024 | active | [code](https://github.com/lmarena/arena-hard-auto) · [paper](https://arxiv.org/abs/2406.11939) |
| [HELM Leaderboards](https://crfm.stanford.edu/helm/) | Leaderboard | General | Robustness; Fairness | any | generation | reference-based | mixed | offline | — | — | — | 2022 | active | [site](https://crfm.stanford.edu/helm/) |
| [LiveBench](https://github.com/LiveBench/LiveBench) | Leaderboard | General | Freshness | text | generation | reference-based | heuristic | offline | — | 1299 | 2026-08-30 | 2024 | active | [code](https://github.com/LiveBench/LiveBench) · [paper](https://arxiv.org/abs/2406.19314) · [site](https://livebench.ai) |
| [LMArena](https://lmarena.ai) | Leaderboard | Answer Quality | Model Comparison | any | generation | reference-free | human | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2403.04132) · [site](https://lmarena.ai) |
| [Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) | Leaderboard | General | Benchmarking | text | generation | reference-based | heuristic | offline | — | — | — | 2023 | active | [site](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) |
| [WildBench](https://github.com/allenai/WildBench) | Leaderboard | Answer Quality | Model Comparison | text | generation | judge-based | llm-judge | offline | Apache-2.0 | 256 | 2024-11-03 | 2024 | active | [code](https://github.com/allenai/WildBench) · [paper](https://arxiv.org/abs/2406.04770) |

## Multimodal & document

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ViDoRe Leaderboard](https://huggingface.co/spaces/vidore/vidore-leaderboard) | Leaderboard | Multimodal | Retrieval | multimodal | retrieval | reference-based | heuristic | offline | — | — | — | 2024 | active | [site](https://huggingface.co/spaces/vidore/vidore-leaderboard) |

## Retrieval & embeddings

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard) | Leaderboard | Retrieval | Embedding quality | multilingual | retrieval | reference-based | heuristic | offline | — | — | — | 2022 | active | [site](https://huggingface.co/spaces/mteb/leaderboard) |
