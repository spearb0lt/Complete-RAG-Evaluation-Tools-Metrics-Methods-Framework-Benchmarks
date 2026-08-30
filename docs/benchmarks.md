# Benchmarks & Datasets

*Testbeds you run a system against. Grouped by what they actually stress -- retrieval, faithfulness, long context, robustness, security -- because picking a benchmark that does not target your failure mode wastes the run.*

Generated from [`../data/entries.csv`](../data/entries.csv) — do not edit by hand.

## End-to-end RAG benchmarks

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BenchmarkQED](https://github.com/microsoft/benchmark-qed) | Tool | Retrieval | Answer Quality; Experimentation | text | end-to-end | reference-free | llm-judge | offline | MIT | 95 | 2026-08-14 | 2025 | active | [code](https://github.com/microsoft/benchmark-qed) |
| [CoFE-RAG](https://arxiv.org/abs/2410.12248) | Benchmark | Faithfulness | Retrieval; Reasoning | text | end-to-end | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2410.12248) |
| [CRAG](https://github.com/facebookresearch/CRAG) | Benchmark | Retrieval | Answer Quality; Domain-specific | text | end-to-end | reference-based | mixed | offline | — | 301 | 2025-06-14 | 2024 | active | [code](https://github.com/facebookresearch/CRAG) · [paper](https://arxiv.org/abs/2406.04744) |
| [CRUD-RAG](https://github.com/IAAR-Shanghai/CRUD_RAG) | Benchmark | Retrieval | Answer Quality; Domain-specific | multilingual | end-to-end | reference-based | mixed | offline | — | 408 | 2025-05-20 | 2024 | active | [code](https://github.com/IAAR-Shanghai/CRUD_RAG) · [paper](https://arxiv.org/abs/2401.17043) |
| [eRAG](https://github.com/alirezasalemi7/eRAG) | Methodology | Retrieval | Answer Quality; Grounding | text | retrieval | reference-based | mixed | offline | MIT | 33 | 2025-05-21 | 2024 | active | [code](https://github.com/alirezasalemi7/eRAG) · [paper](https://arxiv.org/abs/2404.13781) |
| [FeB4RAG](https://github.com/ielab/FeB4RAG) | Dataset | Retrieval | Answer Quality | text | retrieval | reference-based | mixed | offline | Apache-2.0 | 17 | 2024-02-19 | 2024 | active | [code](https://github.com/ielab/FeB4RAG) · [paper](https://arxiv.org/abs/2402.11891) |
| [FRAMES](https://huggingface.co/datasets/google/frames-benchmark) | Benchmark | Retrieval | Answer Quality; Reasoning | text | end-to-end | reference-based | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2409.12941) · [site](https://huggingface.co/datasets/google/frames-benchmark) |
| [GaRAGe](https://arxiv.org/abs/2506.07671) | Benchmark | Grounding | Retrieval; Answer Quality | text | end-to-end | reference-based | human | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2506.07671) |
| [Global RAG benchmark](https://arxiv.org/abs/2510.26205) | Benchmark | Retrieval | Corpus-level reasoning | text | end-to-end | reference-based | mixed | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2510.26205) |
| [InstructRAG](https://github.com/weizhepei/InstructRAG) | Framework | Answer Quality | Instruction following; Retrieval | text | end-to-end | reference-based | mixed | offline | MIT | 153 | 2026-04-26 | 2024 | active | [code](https://github.com/weizhepei/InstructRAG) · [paper](https://arxiv.org/abs/2406.13629) |
| [LIT-RAGBench](https://arxiv.org/abs/2603.06198) | Benchmark | Answer Quality | Faithfulness; Retrieval | text | generation | reference-based | mixed | offline | — | — | — | 2026 | active | [paper](https://arxiv.org/abs/2603.06198) |
| [OmniEval](https://github.com/RUC-NLPIR/OmniEval) | Benchmark | Domain-specific | Retrieval; Answer Quality | multilingual | end-to-end | reference-based | mixed | offline | MIT | 86 | 2024-12-20 | 2024 | active | [code](https://github.com/RUC-NLPIR/OmniEval) · [paper](https://arxiv.org/abs/2412.13018) |
| [Open RAG Benchmark](https://github.com/vectara/open-rag-bench) | Benchmark | Retrieval | Multimodal; Answer Quality | multimodal | end-to-end | reference-based | mixed | offline | — | 104 | 2025-06-12 | 2025 | active | [code](https://github.com/vectara/open-rag-bench) |
| [RAG Playground](https://arxiv.org/abs/2412.12322) | Benchmark | Retrieval | Answer Quality; Grounding | text | end-to-end | hybrid | mixed | development | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2412.12322) |
| [RAG-QA Arena](https://github.com/awslabs/rag-qa-arena) | Benchmark | Answer Quality | Domain coverage; Long-form | text | end-to-end | reference-based | llm-judge | offline | Apache-2.0 | 53 | 2024-08-14 | 2024 | active | [code](https://github.com/awslabs/rag-qa-arena) · [paper](https://arxiv.org/abs/2407.13998) |
| [RAGBench](https://huggingface.co/datasets/galileo-ai/ragbench) | Benchmark suite | Retrieval | Answer Quality; Explainability | text | end-to-end | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2407.11005) · [site](https://huggingface.co/datasets/galileo-ai/ragbench) |
| [SCARF](https://arxiv.org/abs/2504.07803) | Framework | Answer Quality | Retrieval; Robustness | text | end-to-end | hybrid | mixed | development | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2504.07803) |

## Retrieval & IR benchmarks

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BEIR](https://github.com/beir-cellar/beir) | Benchmark suite | Retrieval | Zero-shot; Information retrieval | text | retrieval | reference-based | heuristic | offline | Apache-2.0 | 2281 | 2025-10-16 | 2021 | active | [code](https://github.com/beir-cellar/beir) · [paper](https://arxiv.org/abs/2104.08663) |
| [BIRCO](https://github.com/BIRCO-benchmark/BIRCO_dataset) | Benchmark | Retrieval | Complex objectives | text | retrieval | reference-based | heuristic | offline | — | 6 | 2024-06-05 | 2024 | active | [code](https://github.com/BIRCO-benchmark/BIRCO_dataset) · [paper](https://arxiv.org/abs/2402.14151) |
| [BRIGHT](https://github.com/xlang-ai/BRIGHT) | Benchmark | Retrieval | Reasoning | text | retrieval | reference-based | heuristic | offline | CC-BY-4.0 | 211 | 2025-09-13 | 2024 | active | [code](https://github.com/xlang-ai/BRIGHT) · [paper](https://arxiv.org/abs/2407.12883) |
| [CoIR](https://github.com/CoIR-team/coir) | Benchmark suite | Retrieval | Code | code | retrieval | reference-based | heuristic | offline | Apache-2.0 | 155 | 2025-06-30 | 2024 | active | [code](https://github.com/CoIR-team/coir) · [paper](https://arxiv.org/abs/2407.02883) |
| [FollowIR](https://github.com/orionw/FollowIR) | Benchmark | Retrieval | Instruction following | text | retrieval | reference-based | heuristic | offline | — | 57 | 2024-07-03 | 2024 | active | [code](https://github.com/orionw/FollowIR) · [paper](https://arxiv.org/abs/2403.15246) |
| [FreshStack](https://github.com/fresh-stack/freshstack) | Benchmark | Retrieval | Freshness; Domain coverage | code | retrieval | reference-based | heuristic | offline | Apache-2.0 | 34 | 2025-12-09 | 2025 | active | [code](https://github.com/fresh-stack/freshstack) · [paper](https://arxiv.org/abs/2504.13128) |
| [LoTTE](https://github.com/stanford-futuredata/ColBERT) | Benchmark | Retrieval | Domain coverage | text | retrieval | reference-based | heuristic | offline | MIT | 3927 | 2025-10-14 | 2021 | active | [code](https://github.com/stanford-futuredata/ColBERT) · [paper](https://arxiv.org/abs/2112.01488) |
| [MIRACL](https://github.com/project-miracl/miracl) | Benchmark | Retrieval | Multilingual | multilingual | retrieval | reference-based | human | offline | Apache-2.0 | 212 | 2024-07-31 | 2022 | active | [code](https://github.com/project-miracl/miracl) · [paper](https://arxiv.org/abs/2210.09984) |
| [MMTEB](https://github.com/embeddings-benchmark/mteb) | Benchmark suite | Retrieval | Multilingual; Embedding quality | multilingual | retrieval | reference-based | heuristic | offline | Apache-2.0 | 3409 | 2026-08-30 | 2025 | active | [code](https://github.com/embeddings-benchmark/mteb) · [paper](https://arxiv.org/abs/2502.13595) |
| [MS MARCO](https://microsoft.github.io/msmarco/) | Dataset | Retrieval | Ranking quality | text | retrieval | reference-based | human | offline | — | — | — | 2016 | active | [paper](https://arxiv.org/abs/1611.09268) · [site](https://microsoft.github.io/msmarco/) |
| [MTEB](https://github.com/embeddings-benchmark/mteb) | Benchmark suite | Retrieval | Embedding quality | multilingual | retrieval | reference-based | heuristic | offline | Apache-2.0 | 3409 | 2026-08-30 | 2022 | active | [code](https://github.com/embeddings-benchmark/mteb) · [paper](https://arxiv.org/abs/2210.07316) · [site](https://huggingface.co/spaces/mteb/leaderboard) |
| [NanoBEIR](https://huggingface.co/zeta-alpha-ai) | Benchmark suite | Retrieval | Efficiency | text | retrieval | reference-based | heuristic | development | — | — | — | 2024 | active | [site](https://huggingface.co/zeta-alpha-ai) |
| [RAR-b](https://github.com/gowitheflow-1998/RAR-b) | Benchmark suite | Retrieval | Reasoning | text | retrieval | reference-based | heuristic | offline | — | 21 | 2024-07-19 | 2024 | active | [code](https://github.com/gowitheflow-1998/RAR-b) · [paper](https://arxiv.org/abs/2404.06347) |
| [TREC Deep Learning Track](https://microsoft.github.io/msmarco/TREC-Deep-Learning) | Benchmark track | Retrieval | Ranking quality | text | retrieval | reference-based | human | offline | — | — | — | 2019 | active | [site](https://microsoft.github.io/msmarco/TREC-Deep-Learning) |
| [TREC RAG Track](https://trec-rag.github.io/) | Benchmark track | Retrieval | Generation; End-to-end | text | end-to-end | reference-based | mixed | offline | — | — | — | 2024 | active | [site](https://trec-rag.github.io/) |
| [TREC RAGTIME](https://trec-ragtime.github.io/) | Benchmark track | Retrieval | Citation quality; Report generation | multilingual | end-to-end | reference-based | human | offline | — | — | — | 2024 | active | [site](https://trec-ragtime.github.io/) |

## Knowledge-intensive QA

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AmbigQA](https://github.com/shmsw25/AmbigQA) | Dataset | Answer Quality | Ambiguity | text | end-to-end | reference-based | human | offline | — | 123 | 2022-04-23 | 2020 | active | [code](https://github.com/shmsw25/AmbigQA) · [paper](https://arxiv.org/abs/2004.10645) |
| [ASQA](https://github.com/google-research/language/tree/master/language/asqa) | Dataset | Answer Quality | Ambiguity; Long-form | text | generation | reference-based | mixed | offline | Apache-2.0 | 1796 | 2026-06-10 | 2022 | active | [code](https://github.com/google-research/language/tree/master/language/asqa) · [paper](https://arxiv.org/abs/2204.06092) |
| [ELI5](https://github.com/facebookresearch/ELI5) | Dataset | Answer Quality | Long-form | text | generation | reference-based | heuristic | offline | — | 325 | 2021-08-31 | 2019 | archived | [code](https://github.com/facebookresearch/ELI5) · [paper](https://arxiv.org/abs/1907.09190) |
| [KILT](https://github.com/facebookresearch/KILT) | Benchmark suite | Retrieval | Claim Verification; Answer Quality | text | end-to-end | reference-based | heuristic | offline | MIT | 978 | 2022-03-31 | 2020 | archived | [code](https://github.com/facebookresearch/KILT) · [paper](https://arxiv.org/abs/2009.02252) |
| [NarrativeQA](https://github.com/google-deepmind/narrativeqa) | Dataset | Long-context | Answer Quality | long-context | end-to-end | reference-based | human | offline | Apache-2.0 | 517 | 2020-04-15 | 2017 | active | [code](https://github.com/google-deepmind/narrativeqa) · [paper](https://arxiv.org/abs/1712.07040) |
| [Natural Questions](https://github.com/google-research-datasets/natural-questions) | Dataset | Retrieval | Answer Quality | text | end-to-end | reference-based | human | offline | Apache-2.0 | 1137 | 2021-07-30 | 2019 | archived | [code](https://github.com/google-research-datasets/natural-questions) · [site](https://ai.google.com/research/NaturalQuestions) |
| [QAMPARI](https://github.com/samsam3232/qampari) | Dataset | Retrieval | Coverage; Multi-answer | text | end-to-end | reference-based | heuristic | offline | CC0-1.0 | 10 | 2023-05-11 | 2022 | active | [code](https://github.com/samsam3232/qampari) · [paper](https://arxiv.org/abs/2205.12665) |
| [QuALITY](https://github.com/nyu-mll/quality) | Dataset | Long-context | Reasoning | long-context | generation | reference-based | human | offline | — | 153 | 2025-01-17 | 2022 | active | [code](https://github.com/nyu-mll/quality) · [paper](https://arxiv.org/abs/2112.08608) |
| [TriviaQA](https://github.com/mandarjoshi90/triviaqa) | Dataset | Retrieval | Answer Quality | text | end-to-end | reference-based | heuristic | offline | Apache-2.0 | 339 | 2024-04-05 | 2017 | active | [code](https://github.com/mandarjoshi90/triviaqa) · [paper](https://arxiv.org/abs/1705.03551) |

<details><summary>Verification notes</summary>

- **ASQA** — Lives inside the google-research/language monorepo.

</details>

## Multi-hop & reasoning

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [2WikiMultihopQA](https://github.com/Alab-NII/2wikimultihop) | Dataset | Multihop | Retrieval; Reasoning | text | end-to-end | reference-based | heuristic | offline | Apache-2.0 | 159 | 2023-08-21 | 2020 | active | [code](https://github.com/Alab-NII/2wikimultihop) · [paper](https://arxiv.org/abs/2011.01060) |
| [Bamboogle](https://github.com/ofirpress/self-ask) | Dataset | Multihop | Reasoning | text | end-to-end | reference-based | heuristic | offline | MIT | 324 | 2023-12-28 | 2022 | active | [code](https://github.com/ofirpress/self-ask) · [paper](https://arxiv.org/abs/2210.03350) |
| [ComplexWebQuestions](https://arxiv.org/abs/1803.06643) | Dataset | Multihop | Retrieval | text | end-to-end | reference-based | heuristic | offline | — | — | — | 2018 | active | [paper](https://arxiv.org/abs/1803.06643) |
| [CRUMQs](https://github.com/pybeebee/CRUMQs) | Dataset | Multihop | Retrieval; Reasoning | text | end-to-end | reference-based | heuristic | offline | MIT | 5 | 2026-01-12 | 2025 | active | [code](https://github.com/pybeebee/CRUMQs) · [paper](https://arxiv.org/abs/2510.11956) |
| [FanOutQA](https://github.com/zhudotexe/fanoutqa) | Dataset | Multihop | Retrieval; Coverage | text | end-to-end | reference-based | mixed | offline | MIT | 63 | 2026-07-30 | 2024 | active | [code](https://github.com/zhudotexe/fanoutqa) · [paper](https://arxiv.org/abs/2402.14116) |
| [HotpotQA](https://github.com/hotpotqa/hotpot) | Dataset | Multihop | Retrieval; Reasoning | text | end-to-end | reference-based | heuristic | offline | Apache-2.0 | 600 | 2021-04-26 | 2018 | active | [code](https://github.com/hotpotqa/hotpot) · [paper](https://arxiv.org/abs/1809.09600) · [site](https://hotpotqa.github.io/) |
| [MoreHopQA](https://github.com/Alab-NII/morehopqa) | Dataset | Multihop | Reasoning | text | end-to-end | reference-based | heuristic | offline | Apache-2.0 | 15 | 2024-06-21 | 2024 | active | [code](https://github.com/Alab-NII/morehopqa) · [paper](https://arxiv.org/abs/2406.13397) |
| [MultiHop-RAG](https://github.com/yixuantt/MultiHop-RAG) | Benchmark | Multihop | Retrieval; Answer Quality | text | end-to-end | reference-based | mixed | offline | — | 463 | 2026-07-17 | 2024 | active | [code](https://github.com/yixuantt/MultiHop-RAG) · [paper](https://arxiv.org/abs/2401.15391) |
| [MuSiQue](https://github.com/StonyBrookNLP/musique) | Dataset | Multihop | Retrieval; Reasoning | text | end-to-end | reference-based | heuristic | offline | CC-BY-4.0 | 238 | 2024-06-12 | 2021 | active | [code](https://github.com/StonyBrookNLP/musique) · [paper](https://arxiv.org/abs/2108.00573) |
| [StrategyQA](https://github.com/eladsegal/strategyqa) | Dataset | Multihop | Reasoning | text | end-to-end | reference-based | heuristic | offline | MIT | 87 | 2022-10-31 | 2021 | active | [code](https://github.com/eladsegal/strategyqa) · [paper](https://arxiv.org/abs/2101.02235) |

<details><summary>Verification notes</summary>

- **ComplexWebQuestions** — Original TAU project page no longer resolves; paper only.
- **CRUMQs** — ECIR 2026. Reports up to 81% lower cheatability than prior multi-hop RAG benchmarks.

</details>

## Long-context

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BABILong](https://github.com/booydar/babilong) | Benchmark | Long-context | Multihop; Reasoning | long-context | end-to-end | reference-based | heuristic | offline | Apache-2.0 | 255 | 2026-06-01 | 2024 | active | [code](https://github.com/booydar/babilong) · [paper](https://arxiv.org/abs/2406.10149) |
| [Counting-Stars](https://github.com/nick7nlp/Counting-Stars) | Benchmark | Long-context | Retrieval | long-context | retrieval | reference-based | heuristic | offline | MIT | 84 | 2025-11-24 | 2024 | active | [code](https://github.com/nick7nlp/Counting-Stars) · [paper](https://arxiv.org/abs/2403.11802) |
| [FlenQA](https://github.com/alonj/Same-Task-More-Tokens) | Benchmark | Long-context | Reasoning | long-context | generation | reference-based | heuristic | offline | Apache-2.0 | 57 | 2025-10-24 | 2024 | active | [code](https://github.com/alonj/Same-Task-More-Tokens) · [paper](https://arxiv.org/abs/2402.14848) |
| [HELMET](https://github.com/princeton-nlp/HELMET) | Benchmark | Long-context | Retrieval; Answer Quality | long-context | end-to-end | hybrid | mixed | offline | MIT | 227 | 2026-04-17 | 2024 | active | [code](https://github.com/princeton-nlp/HELMET) · [paper](https://arxiv.org/abs/2410.02694) |
| [InfiniteBench](https://github.com/OpenBMB/InfiniteBench) | Benchmark | Long-context | Reasoning; Retrieval | long-context | end-to-end | reference-based | heuristic | offline | MIT | 391 | 2024-09-25 | 2024 | active | [code](https://github.com/OpenBMB/InfiniteBench) · [paper](https://arxiv.org/abs/2402.13718) |
| [L-Eval](https://github.com/OpenLMLab/LEval) | Benchmark | Long-context | Answer Quality | long-context | end-to-end | reference-based | mixed | offline | GPL-3.0 | 406 | 2024-07-09 | 2023 | active | [code](https://github.com/OpenLMLab/LEval) · [paper](https://arxiv.org/abs/2307.11088) |
| [LOFT](https://github.com/google-deepmind/loft) | Benchmark | Long-context | Retrieval; Multihop | long-context | end-to-end | reference-based | heuristic | offline | Apache-2.0 | 238 | 2026-04-13 | 2024 | active | [code](https://github.com/google-deepmind/loft) · [paper](https://arxiv.org/abs/2406.13121) |
| [LongBench](https://github.com/THUDM/LongBench) | Benchmark | Long-context | Retrieval; Answer Quality | long-context | end-to-end | reference-based | heuristic | offline | MIT | 1231 | 2025-01-15 | 2023 | active | [code](https://github.com/THUDM/LongBench) · [paper](https://arxiv.org/abs/2308.14508) |
| [LongBench v2](https://github.com/THUDM/LongBench) | Benchmark | Long-context | Reasoning | long-context | end-to-end | reference-based | heuristic | offline | MIT | 1231 | 2025-01-15 | 2024 | active | [code](https://github.com/THUDM/LongBench) · [paper](https://arxiv.org/abs/2412.15204) |
| [LooGLE](https://github.com/bigai-nlco/LooGLE) | Benchmark | Long-context | Multihop; Reasoning | long-context | end-to-end | reference-based | mixed | offline | MIT | 200 | 2026-08-06 | 2023 | active | [code](https://github.com/bigai-nlco/LooGLE) · [paper](https://arxiv.org/abs/2311.04939) |
| [LV-Eval](https://github.com/infinigence/LVEval) | Benchmark | Long-context | Robustness | long-context | end-to-end | reference-based | heuristic | offline | MIT | 78 | 2024-08-31 | 2024 | active | [code](https://github.com/infinigence/LVEval) · [paper](https://arxiv.org/abs/2402.05136) |
| [Michelangelo](https://arxiv.org/abs/2409.12640) | Benchmark | Long-context | Reasoning | long-context | end-to-end | reference-based | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2409.12640) |
| [MM-NIAH](https://github.com/OpenGVLab/MM-NIAH) | Benchmark | Multimodal | Long-context; Retrieval | multimodal | retrieval | reference-based | heuristic | offline | — | 129 | 2024-11-25 | 2024 | active | [code](https://github.com/OpenGVLab/MM-NIAH) · [paper](https://arxiv.org/abs/2406.07230) |
| [MMLongBench-Doc](https://github.com/mayubo2333/MMLongBench-Doc) | Benchmark | Multimodal | Long-context; Document-centric | multimodal | end-to-end | reference-based | mixed | offline | Apache-2.0 | 156 | 2025-09-28 | 2024 | active | [code](https://github.com/mayubo2333/MMLongBench-Doc) · [paper](https://arxiv.org/abs/2407.01523) |
| [MMNeedle](https://github.com/Wang-ML-Lab/multimodal-needle-in-a-haystack) | Benchmark | Multimodal | Long-context; Retrieval | multimodal | retrieval | reference-based | heuristic | offline | MIT | 57 | 2026-04-22 | 2024 | active | [code](https://github.com/Wang-ML-Lab/multimodal-needle-in-a-haystack) · [paper](https://arxiv.org/abs/2406.11230) · [site](https://mmneedle.github.io/) |
| [Needle In A Haystack](https://github.com/gkamradt/needle-in-a-haystack) | Benchmark | Long-context | Retrieval | long-context | retrieval | reference-based | heuristic | offline | — | 2376 | 2026-06-08 | 2023 | active | [code](https://github.com/gkamradt/needle-in-a-haystack) |
| [NoLiMa](https://github.com/adobe-research/NoLiMa) | Benchmark | Long-context | Retrieval; Reasoning | long-context | retrieval | reference-based | heuristic | offline | — | 201 | 2025-07-17 | 2025 | active | [code](https://github.com/adobe-research/NoLiMa) · [paper](https://arxiv.org/abs/2502.05167) |
| [RULER](https://github.com/NVIDIA/RULER) | Benchmark | Long-context | Multihop; Robustness | long-context | retrieval | reference-based | heuristic | offline | Apache-2.0 | 1610 | 2026-07-22 | 2024 | active | [code](https://github.com/NVIDIA/RULER) · [paper](https://arxiv.org/abs/2404.06654) |
| [SCROLLS](https://github.com/tau-nlp/scrolls) | Benchmark suite | Long-context | Answer Quality | long-context | end-to-end | reference-based | heuristic | offline | MIT | 69 | 2024-01-12 | 2022 | active | [code](https://github.com/tau-nlp/scrolls) · [paper](https://arxiv.org/abs/2201.03533) |
| [U-NIAH](https://github.com/Tongji-KGLLM/U-NIAH) | Framework | Long-context | Retrieval; Robustness | long-context | retrieval | reference-based | mixed | offline | — | 7 | 2025-06-24 | 2025 | unmaintained | [code](https://github.com/Tongji-KGLLM/U-NIAH) · [paper](https://arxiv.org/abs/2503.00353) |
| [ZeroSCROLLS](https://github.com/tau-nlp/zero_scrolls) | Benchmark | Long-context | Answer Quality | long-context | end-to-end | reference-based | heuristic | offline | MIT | 22 | 2024-04-18 | 2023 | active | [code](https://github.com/tau-nlp/zero_scrolls) · [paper](https://arxiv.org/abs/2305.14196) |

<details><summary>Verification notes</summary>

- **MMNeedle** — NAACL 2025 Oral.

</details>

## Multimodal & document RAG

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ChartQA](https://github.com/vis-nlp/ChartQA) | Dataset | Multimodal | Reasoning | multimodal | end-to-end | reference-based | heuristic | offline | GPL-3.0 | 261 | 2025-04-18 | 2022 | active | [code](https://github.com/vis-nlp/ChartQA) · [paper](https://arxiv.org/abs/2203.10244) |
| [CRAG-MM](https://www.aicrowd.com/challenges/meta-crag-mm-challenge-2025) | Benchmark | Multimodal | Retrieval; Multi-turn | multimodal | end-to-end | reference-based | mixed | offline | — | — | — | 2025 | active | [site](https://www.aicrowd.com/challenges/meta-crag-mm-challenge-2025) |
| [DocVQA](https://www.docvqa.org) | Dataset | Multimodal | Document-centric | multimodal | end-to-end | reference-based | heuristic | offline | — | — | — | 2020 | active | [paper](https://arxiv.org/abs/2007.00398) · [site](https://www.docvqa.org) |
| [DUDE](https://arxiv.org/abs/2305.08455) | Benchmark | Multimodal | Document-centric | multimodal | end-to-end | reference-based | human | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2305.08455) |
| [Encyclopedic-VQA](https://arxiv.org/abs/2306.09224) | Dataset | Multimodal | Retrieval | multimodal | retrieval | reference-based | heuristic | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2306.09224) |
| [InfographicVQA](https://www.docvqa.org/datasets/infographicvqa) | Dataset | Multimodal | Reasoning | multimodal | end-to-end | reference-based | human | offline | — | — | — | 2021 | active | [paper](https://arxiv.org/abs/2104.12756) · [site](https://www.docvqa.org/datasets/infographicvqa) |
| [InfoSeek](https://github.com/open-vision-language/infoseek) | Dataset | Multimodal | Retrieval | multimodal | retrieval | reference-based | heuristic | offline | Apache-2.0 | 81 | 2023-10-27 | 2023 | active | [code](https://github.com/open-vision-language/infoseek) · [paper](https://arxiv.org/abs/2302.11713) |
| [M2KR / PreFLMR](https://github.com/LinWeizheDragon/FLMR) | Benchmark | Multimodal | Retrieval | multimodal | retrieval | reference-based | heuristic | offline | — | 108 | 2025-05-30 | 2024 | active | [code](https://github.com/LinWeizheDragon/FLMR) · [paper](https://arxiv.org/abs/2402.08327) |
| [M3DocRAG](https://arxiv.org/abs/2411.04952) | Benchmark | Multimodal | Multihop; Retrieval | multimodal | end-to-end | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2411.04952) |
| [MMDocRAG](https://arxiv.org/abs/2505.16470) | Benchmark | Multimodal | Document-centric retrieval; Answer Quality | multimodal | end-to-end | reference-based | mixed | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2505.16470) |
| [MMSearch](https://github.com/CaraJ7/MMSearch) | Benchmark | Multimodal | Agentic; Retrieval | multimodal | end-to-end | reference-based | mixed | offline | MIT | 495 | 2026-04-05 | 2024 | active | [code](https://github.com/CaraJ7/MMSearch) · [paper](https://arxiv.org/abs/2409.12959) |
| [MP-DocVQA](https://github.com/rubenpt91/MP-DocVQA-Framework) | Dataset | Multimodal | Retrieval | multimodal | retrieval | reference-based | human | offline | MIT | 72 | 2024-01-09 | 2023 | active | [code](https://github.com/rubenpt91/MP-DocVQA-Framework) · [paper](https://arxiv.org/abs/2212.05935) |
| [MRAG-Bench](https://github.com/mragbench/MRAG-Bench) | Benchmark | Multimodal | Retrieval | multimodal | retrieval | reference-based | heuristic | offline | — | 63 | 2025-01-22 | 2024 | active | [code](https://github.com/mragbench/MRAG-Bench) · [paper](https://arxiv.org/abs/2410.08182) |
| [OHR-Bench](https://github.com/opendatalab/OHR-Bench) | Benchmark | Multimodal | Robustness; Retrieval | multimodal | end-to-end | reference-based | mixed | offline | — | 107 | 2025-12-03 | 2024 | active | [code](https://github.com/opendatalab/OHR-Bench) · [paper](https://arxiv.org/abs/2412.02592) |
| [REAL-MM-RAG](https://arxiv.org/abs/2502.12342) | Benchmark | Multimodal | Retrieval; Robustness | multimodal | retrieval | reference-based | mixed | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2502.12342) |
| [SlideVQA](https://github.com/nttmdlab-nlp/SlideVQA) | Dataset | Multimodal | Multihop | multimodal | end-to-end | reference-based | human | offline | — | 106 | 2025-03-31 | 2023 | active | [code](https://github.com/nttmdlab-nlp/SlideVQA) · [paper](https://arxiv.org/abs/2301.04883) |
| [UniDoc-Bench](https://arxiv.org/abs/2510.03663) | Benchmark | Multimodal | Document-centric retrieval; Answer Quality | multimodal | end-to-end | reference-based | mixed | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2510.03663) |
| [VDocRAG](https://github.com/nttmdlab-nlp/VDocRAG) | Benchmark | Multimodal | Retrieval; Document-centric | multimodal | end-to-end | reference-based | mixed | offline | — | 67 | 2025-05-26 | 2025 | active | [code](https://github.com/nttmdlab-nlp/VDocRAG) · [paper](https://arxiv.org/abs/2504.09795) |
| [ViDoRe](https://github.com/illuin-tech/vidore-benchmark) | Benchmark | Multimodal | Retrieval; Document-centric | multimodal | retrieval | reference-based | heuristic | offline | MIT | 278 | 2026-03-25 | 2024 | active | [code](https://github.com/illuin-tech/vidore-benchmark) · [paper](https://arxiv.org/abs/2407.01449) · [site](https://huggingface.co/spaces/vidore/vidore-leaderboard) |
| [VisRAG](https://github.com/OpenBMB/VisRAG) | Benchmark | Multimodal | Retrieval; Answer Quality | multimodal | end-to-end | reference-based | mixed | offline | Apache-2.0 | 980 | 2026-08-09 | 2024 | active | [code](https://github.com/OpenBMB/VisRAG) · [paper](https://arxiv.org/abs/2410.10594) |
| [Visual-RAG](https://arxiv.org/abs/2502.16636) | Benchmark | Multimodal | Retrieval | multimodal | retrieval | reference-based | mixed | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2502.16636) |
| [WebQA](https://github.com/WebQnA/WebQA) | Dataset | Multimodal | Multihop; Retrieval | multimodal | end-to-end | reference-based | human | offline | CC0-1.0 | 68 | 2025-01-03 | 2022 | active | [code](https://github.com/WebQnA/WebQA) · [paper](https://arxiv.org/abs/2109.00590) |

<details><summary>Verification notes</summary>

- **DUDE** — Official RRC portal could not be verified from this environment (TLS chain error); paper link retained.

</details>

## Document parsing & chunking

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [DocLayNet](https://github.com/DS4SD/DocLayNet) | Dataset | Document parsing | Multimodal | multimodal | indexing | reference-based | human | offline | — | 456 | 2023-02-01 | 2022 | active | [code](https://github.com/DS4SD/DocLayNet) · [paper](https://arxiv.org/abs/2206.01062) |
| [OmniDocBench](https://github.com/opendatalab/OmniDocBench) | Benchmark | Document parsing | Multimodal; Retrieval | multimodal | indexing | reference-based | heuristic | offline | Apache-2.0 | 2006 | 2026-07-27 | 2024 | active | [code](https://github.com/opendatalab/OmniDocBench) · [paper](https://arxiv.org/abs/2412.07626) |

## Multi-turn & conversational

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BEGIN](https://github.com/google/BEGIN-dataset) | Benchmark | Faithfulness | Multi-turn; Grounding | text | generation | reference-based | human | offline | — | 39 | 2022-06-13 | 2021 | archived | [code](https://github.com/google/BEGIN-dataset) · [paper](https://arxiv.org/abs/2105.00071) |
| [CoQA](https://stanfordnlp.github.io/coqa/) | Dataset | Multi-turn | Answer Quality | text | generation | reference-based | human | offline | — | — | — | 2018 | active | [paper](https://arxiv.org/abs/1808.07042) · [site](https://stanfordnlp.github.io/coqa/) |
| [DialFact](https://github.com/salesforce/DialFact) | Dataset | Claim Verification | Multi-turn | text | retrieval | reference-based | human | offline | BSD-3-Clause | 41 | 2026-06-02 | 2022 | active | [code](https://github.com/salesforce/DialFact) · [paper](https://arxiv.org/abs/2110.08222) |
| [FaithDial](https://github.com/McGill-NLP/FaithDial) | Dataset | Faithfulness | Multi-turn; Grounding | text | generation | reference-based | human | offline | MIT | 51 | 2023-02-05 | 2022 | active | [code](https://github.com/McGill-NLP/FaithDial) · [paper](https://arxiv.org/abs/2204.10757) |
| [MTRAG](https://github.com/IBM/mt-rag-benchmark) | Benchmark | Multi-turn | Retrieval; Answer Quality | text | end-to-end | reference-based | human | offline | Apache-2.0 | 152 | 2026-07-14 | 2025 | active | [code](https://github.com/IBM/mt-rag-benchmark) · [paper](https://arxiv.org/abs/2501.03468) |
| [MultiDoc2Dial](https://github.com/IBM/multidoc2dial) | Dataset | Multi-turn | Retrieval | text | end-to-end | reference-based | human | offline | Apache-2.0 | 72 | 2022-05-19 | 2021 | archived | [code](https://github.com/IBM/multidoc2dial) · [paper](https://arxiv.org/abs/2109.12595) |
| [Q^2](https://github.com/orhonovich/q-squared) | Metric | Faithfulness | Multi-turn | text | generation | reference-free | mixed | offline | Apache-2.0 | 30 | 2021-09-05 | 2021 | active | [code](https://github.com/orhonovich/q-squared) · [paper](https://arxiv.org/abs/2104.08202) |
| [QReCC](https://github.com/apple/ml-qrecc) | Dataset | Multi-turn | Retrieval; Query rewriting | text | retrieval | reference-based | human | offline | Apache-2.0 | 166 | 2022-05-23 | 2021 | active | [code](https://github.com/apple/ml-qrecc) · [paper](https://arxiv.org/abs/2010.04898) |
| [QuAC](https://quac.ai) | Dataset | Multi-turn | Answer Quality | text | generation | reference-based | human | offline | — | — | — | 2018 | active | [paper](https://arxiv.org/abs/1808.07036) · [site](https://quac.ai) |
| [RAD-Bench](https://github.com/mtkresearch/RAD-Bench) | Benchmark | Multi-turn | Retrieval; Answer Quality | text | end-to-end | reference-based | llm-judge | offline | Apache-2.0 | 8 | 2024-08-15 | 2024 | active | [code](https://github.com/mtkresearch/RAD-Bench) · [paper](https://arxiv.org/abs/2409.12558) |
| [TopiOCQA](https://github.com/McGill-NLP/topiocqa) | Dataset | Multi-turn | Retrieval | text | end-to-end | reference-based | human | offline | — | 58 | 2023-11-15 | 2021 | active | [code](https://github.com/McGill-NLP/topiocqa) · [paper](https://arxiv.org/abs/2110.00768) |
| [TREC CAsT](https://github.com/daltonj/treccastweb) | Benchmark track | Multi-turn | Retrieval | text | retrieval | reference-based | human | offline | MIT | 89 | 2023-09-13 | 2019 | active | [code](https://github.com/daltonj/treccastweb) |
| [TREC iKAT](https://github.com/irlabamsterdam/iKAT) | Benchmark track | Multi-turn | Retrieval; Personalisation | text | retrieval | reference-based | human | offline | MIT | 21 | 2025-07-25 | 2023 | active | [code](https://github.com/irlabamsterdam/iKAT) · [site](https://www.trecikat.com) |

## Structured & tabular RAG

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BIRD](https://github.com/AlibabaResearch/DAMO-ConvAI) | Benchmark | Structured | Text-to-SQL; Efficiency | structured | retrieval | reference-based | heuristic | offline | MIT | 1580 | 2026-06-10 | 2023 | active | [code](https://github.com/AlibabaResearch/DAMO-ConvAI) · [paper](https://arxiv.org/abs/2305.03111) · [site](https://bird-bench.github.io) |
| [FeTaQA](https://github.com/Yale-LILY/FeTaQA) | Dataset | Structured | Answer Quality | structured | generation | reference-based | heuristic | offline | CC-BY-SA-4.0 | 90 | 2023-05-11 | 2021 | active | [code](https://github.com/Yale-LILY/FeTaQA) · [paper](https://arxiv.org/abs/2104.00369) |
| [HybridQA](https://github.com/wenhuchen/HybridQA) | Dataset | Structured | Multihop | structured | end-to-end | reference-based | heuristic | offline | MIT | 250 | 2023-06-03 | 2020 | active | [code](https://github.com/wenhuchen/HybridQA) · [paper](https://arxiv.org/abs/2004.07347) |
| [MultiHiertt](https://github.com/psunlpgroup/MultiHiertt) | Dataset | Structured | Multihop; Reasoning | structured | end-to-end | reference-based | heuristic | offline | MIT | 55 | 2024-10-22 | 2022 | active | [code](https://github.com/psunlpgroup/MultiHiertt) · [paper](https://arxiv.org/abs/2206.01347) |
| [OTT-QA](https://github.com/wenhuchen/OTT-QA) | Dataset | Structured | Multihop; Retrieval | structured | end-to-end | reference-based | heuristic | offline | MIT | 164 | 2024-01-02 | 2021 | active | [code](https://github.com/wenhuchen/OTT-QA) · [paper](https://arxiv.org/abs/2010.10439) |
| [Spider](https://github.com/taoyds/spider) | Dataset | Structured | Text-to-SQL | structured | retrieval | reference-based | heuristic | offline | Apache-2.0 | 1095 | 2024-05-29 | 2018 | active | [code](https://github.com/taoyds/spider) · [paper](https://arxiv.org/abs/1809.08887) · [site](https://yale-lily.github.io/spider) |
| [Spider 2.0](https://github.com/xlang-ai/Spider2) | Benchmark | Structured | Text-to-SQL; Agentic | structured | retrieval | reference-based | heuristic | offline | MIT | 861 | 2026-08-12 | 2024 | active | [code](https://github.com/xlang-ai/Spider2) · [paper](https://arxiv.org/abs/2411.07763) |
| [TabFact](https://github.com/wenhuchen/Table-Fact-Checking) | Dataset | Claim Verification | Structured | structured | retrieval | reference-based | human | offline | MIT | 415 | 2023-09-19 | 2019 | active | [code](https://github.com/wenhuchen/Table-Fact-Checking) · [paper](https://arxiv.org/abs/1909.02164) |
| [TAT-QA](https://github.com/NExTplusplus/TAT-QA) | Dataset | Structured | Reasoning; Retrieval | structured | end-to-end | reference-based | heuristic | offline | MIT | 138 | 2024-12-09 | 2021 | active | [code](https://github.com/NExTplusplus/TAT-QA) · [paper](https://arxiv.org/abs/2105.07624) |
| [WikiTableQuestions](https://github.com/ppasupat/WikiTableQuestions) | Dataset | Structured | Reasoning | structured | end-to-end | reference-based | heuristic | offline | CC-BY-SA-4.0 | 189 | 2021-03-19 | 2015 | active | [code](https://github.com/ppasupat/WikiTableQuestions) · [paper](https://arxiv.org/abs/1508.00305) |

## Graph & structured RAG

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [GrailQA](https://github.com/dki-lab/GrailQA) | Dataset | Structured | Generalisation | structured | retrieval | reference-based | heuristic | offline | Apache-2.0 | 111 | 2025-10-09 | 2021 | active | [code](https://github.com/dki-lab/GrailQA) · [paper](https://arxiv.org/abs/2011.07743) |
| [GraphRAG-Bench](https://github.com/GraphRAG-Bench/GraphRAG-Benchmark) | Benchmark | Retrieval | Multihop; Reasoning | text | end-to-end | reference-based | mixed | offline | MIT | 485 | 2026-06-07 | 2025 | active | [code](https://github.com/GraphRAG-Bench/GraphRAG-Benchmark) · [paper](https://arxiv.org/abs/2506.02404) |
| [KQA Pro](https://github.com/shijx12/KQAPro_Baselines) | Dataset | Structured | Reasoning | structured | retrieval | reference-based | heuristic | offline | MIT | 138 | 2024-07-15 | 2022 | active | [code](https://github.com/shijx12/KQAPro_Baselines) · [paper](https://arxiv.org/abs/2007.03875) |
| [STaRK](https://github.com/snap-stanford/stark) | Benchmark | Retrieval | Structured; Multihop | structured | retrieval | reference-based | mixed | offline | MIT | 335 | 2026-02-06 | 2024 | active | [code](https://github.com/snap-stanford/stark) · [paper](https://arxiv.org/abs/2404.13207) |

## Agentic & tool-use retrieval

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AgentBench](https://github.com/THUDM/AgentBench) | Benchmark | Agentic | Reasoning | text | end-to-end | reference-based | mixed | offline | Apache-2.0 | 3703 | 2026-02-08 | 2023 | active | [code](https://github.com/THUDM/AgentBench) · [paper](https://arxiv.org/abs/2308.03688) |
| [AssistantBench](https://github.com/oriyor/assistantbench) | Benchmark | Agentic | Retrieval | text | retrieval | reference-based | heuristic | offline | — | 72 | 2024-12-09 | 2024 | active | [code](https://github.com/oriyor/assistantbench) · [paper](https://arxiv.org/abs/2407.15711) |
| [BrowseComp](https://github.com/openai/simple-evals) | Benchmark | Agentic | Retrieval | text | retrieval | reference-based | heuristic | offline | MIT | 4619 | 2026-04-22 | 2025 | active | [code](https://github.com/openai/simple-evals) · [paper](https://arxiv.org/abs/2504.12516) |
| [BrowseComp-ZH](https://github.com/PALIN2018/BrowseComp-ZH) | Benchmark | Agentic | Multilingual; Retrieval | multilingual | retrieval | reference-based | heuristic | offline | — | 161 | 2025-05-14 | 2025 | active | [code](https://github.com/PALIN2018/BrowseComp-ZH) · [paper](https://arxiv.org/abs/2504.19314) |
| [DeepResearch Bench](https://github.com/Ayanami0730/deep_research_bench) | Benchmark | Agentic | Retrieval; Citation quality | text | end-to-end | hybrid | llm-judge | offline | Apache-2.0 | 817 | 2026-05-11 | 2025 | active | [code](https://github.com/Ayanami0730/deep_research_bench) · [paper](https://arxiv.org/abs/2506.11763) |
| [DeepResearchGym](https://www.deepresearchgym.ai) | Benchmark | Agentic | Retrieval; Reproducibility | text | retrieval | reference-free | llm-judge | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2505.19253) · [site](https://www.deepresearchgym.ai) |
| [GAIA](https://huggingface.co/spaces/gaia-benchmark/leaderboard) | Benchmark | Agentic | Retrieval; Reasoning | multimodal | end-to-end | reference-based | heuristic | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2311.12983) · [site](https://huggingface.co/spaces/gaia-benchmark/leaderboard) |
| [Humanity's Last Exam](https://github.com/centerforaisafety/hle) | Benchmark | General | Reasoning; Retrieval | multimodal | end-to-end | reference-based | llm-judge | offline | MIT | 1666 | 2026-08-01 | 2025 | active | [code](https://github.com/centerforaisafety/hle) · [paper](https://arxiv.org/abs/2501.14249) · [site](https://lastexam.ai) |
| [MC-Search](https://arxiv.org/abs/2603.00873) | Benchmark | Multimodal | Retrieval; Multihop | multimodal | end-to-end | reference-based | mixed | offline | — | — | — | 2026 | active | [paper](https://arxiv.org/abs/2603.00873) |
| [Mind2Web](https://github.com/OSU-NLP-Group/Mind2Web) | Benchmark | Agentic | Retrieval | text | end-to-end | reference-based | heuristic | offline | MIT | 1022 | 2025-11-05 | 2023 | active | [code](https://github.com/OSU-NLP-Group/Mind2Web) · [paper](https://arxiv.org/abs/2306.06070) |
| [RAGCap-Bench](https://arxiv.org/abs/2510.13910) | Benchmark | Agentic | Answer Quality; Reasoning | text | end-to-end | reference-based | heuristic | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2510.13910) |
| [RAGSearch](https://arxiv.org/abs/2604.09666) | Benchmark | Agentic | Retrieval; Multihop | text | retrieval | reference-based | mixed | offline | — | — | — | 2026 | active | [paper](https://arxiv.org/abs/2604.09666) |
| [tau-bench](https://github.com/sierra-research/tau-bench) | Benchmark | Agentic | Multi-turn; Reliability | text | end-to-end | reference-based | mixed | offline | MIT | 1411 | 2026-03-18 | 2024 | active | [code](https://github.com/sierra-research/tau-bench) · [paper](https://arxiv.org/abs/2406.12045) |
| [tau2-bench](https://github.com/sierra-research/tau2-bench) | Benchmark | Agentic | Multi-turn; Reliability | text | end-to-end | reference-based | mixed | offline | MIT | 1911 | 2026-08-27 | 2025 | active | [code](https://github.com/sierra-research/tau2-bench) · [paper](https://arxiv.org/abs/2506.07982) |
| [ToolBench](https://github.com/OpenBMB/ToolBench) | Benchmark | Agentic | Tool use; Retrieval | text | end-to-end | reference-based | mixed | offline | Apache-2.0 | 5732 | 2025-05-21 | 2023 | active | [code](https://github.com/OpenBMB/ToolBench) · [paper](https://arxiv.org/abs/2307.16789) |
| [VisualWebArena](https://github.com/web-arena-x/visualwebarena) | Benchmark | Agentic | Multimodal | multimodal | end-to-end | reference-based | heuristic | offline | MIT | 485 | 2024-11-09 | 2024 | active | [code](https://github.com/web-arena-x/visualwebarena) · [paper](https://arxiv.org/abs/2401.13649) |
| [WebArena](https://github.com/web-arena-x/webarena) | Benchmark | Agentic | Retrieval | text | end-to-end | reference-based | heuristic | offline | Apache-2.0 | 1590 | 2025-11-26 | 2023 | active | [code](https://github.com/web-arena-x/webarena) · [paper](https://arxiv.org/abs/2307.13854) · [site](https://webarena.dev) |
| [WebVoyager](https://github.com/MinorJerry/WebVoyager) | Benchmark | Agentic | Multimodal; Retrieval | multimodal | end-to-end | reference-free | llm-judge | offline | Apache-2.0 | 1123 | 2024-03-04 | 2024 | active | [code](https://github.com/MinorJerry/WebVoyager) · [paper](https://arxiv.org/abs/2401.13919) |
| [WebWalkerQA](https://github.com/Alibaba-NLP/DeepResearch) | Benchmark | Agentic | Retrieval; Multihop | multilingual | retrieval | reference-based | mixed | offline | Apache-2.0 | 19894 | 2026-02-27 | 2025 | active | [code](https://github.com/Alibaba-NLP/DeepResearch) · [paper](https://arxiv.org/abs/2501.07572) |

<details><summary>Verification notes</summary>

- **DeepResearchGym** — Code and API docs are distributed via deepresearchgym.ai; SIGIR ICTIR 2026.

</details>

## Faithfulness & hallucination

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AggreFact](https://github.com/Liyan06/AggreFact) | Benchmark | Faithfulness | Meta-evaluation | text | generation | reference-based | human | offline | — | 28 | 2024-03-26 | 2022 | active | [code](https://github.com/Liyan06/AggreFact) · [paper](https://arxiv.org/abs/2205.12854) |
| [ANAH](https://github.com/open-compass/ANAH) | Dataset | Faithfulness | Hallucination | multilingual | generation | reference-based | human | offline | Apache-2.0 | 67 | 2025-04-30 | 2024 | active | [code](https://github.com/open-compass/ANAH) · [paper](https://arxiv.org/abs/2405.20315) |
| [FActScore](https://github.com/shmsw25/FActScore) | Metric | Faithfulness | Factuality | text | generation | reference-based | mixed | offline | MIT | 457 | 2025-04-13 | 2023 | active | [code](https://github.com/shmsw25/FActScore) · [paper](https://arxiv.org/abs/2305.14251) |
| [FaithBench](https://github.com/vectara/FaithBench) | Benchmark | Faithfulness | Hallucination; Factuality | text | generation | reference-based | human | offline | — | 17 | 2025-05-12 | 2024 | active | [code](https://github.com/vectara/FaithBench) · [paper](https://arxiv.org/abs/2410.13210) |
| [FaithEval](https://github.com/SalesforceAIResearch/FaithEval) | Benchmark | Faithfulness | Robustness; Grounding | text | generation | reference-based | mixed | offline | Apache-2.0 | 64 | 2026-06-02 | 2024 | active | [code](https://github.com/SalesforceAIResearch/FaithEval) · [paper](https://arxiv.org/abs/2410.03727) |
| [FELM](https://github.com/hkust-nlp/felm) | Benchmark | Faithfulness | Factuality | text | generation | reference-based | human | offline | — | 65 | 2023-12-25 | 2023 | active | [code](https://github.com/hkust-nlp/felm) · [paper](https://arxiv.org/abs/2310.00741) |
| [FRANK](https://github.com/artidoro/frank) | Benchmark | Faithfulness | Meta-evaluation | text | generation | reference-based | human | offline | MIT | 61 | 2022-12-13 | 2021 | active | [code](https://github.com/artidoro/frank) · [paper](https://arxiv.org/abs/2104.13346) |
| [HalluLens](https://github.com/facebookresearch/HalluLens) | Benchmark | Faithfulness | Hallucination | text | generation | reference-free | mixed | offline | — | 84 | 2025-04-25 | 2025 | active | [code](https://github.com/facebookresearch/HalluLens) · [paper](https://arxiv.org/abs/2504.17550) |
| [HaluBench](https://huggingface.co/datasets/PatronusAI/HaluBench) | Benchmark | Faithfulness | Hallucination; Grounding | text | generation | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2407.08488) · [site](https://huggingface.co/datasets/PatronusAI/HaluBench) |
| [HaluEval](https://github.com/RUCAIBox/HaluEval) | Benchmark | Faithfulness | Hallucination | text | generation | reference-based | mixed | offline | MIT | 596 | 2024-02-12 | 2023 | active | [code](https://github.com/RUCAIBox/HaluEval) · [paper](https://arxiv.org/abs/2305.11747) |
| [RAGTruth](https://github.com/ParticleMedia/RAGTruth) | Dataset | Faithfulness | Answer Quality; Grounding | text | generation | reference-based | human | offline | MIT | 269 | 2024-12-02 | 2024 | active | [code](https://github.com/ParticleMedia/RAGTruth) · [paper](https://arxiv.org/abs/2401.00396) |
| [SelfCheckGPT](https://github.com/potsawee/selfcheckgpt) | Methodology | Faithfulness | Uncertainty | text | generation | reference-free | heuristic | offline | MIT | 628 | 2024-06-26 | 2023 | active | [code](https://github.com/potsawee/selfcheckgpt) · [paper](https://arxiv.org/abs/2303.08896) |
| [SummEval](https://github.com/Yale-LILY/SummEval) | Benchmark | Faithfulness | Meta-evaluation | text | generation | reference-based | human | offline | MIT | 414 | 2024-06-23 | 2020 | active | [code](https://github.com/Yale-LILY/SummEval) · [paper](https://arxiv.org/abs/2007.12626) |
| [TofuEval](https://github.com/amazon-science/tofueval) | Benchmark | Faithfulness | Answer Quality | text | generation | reference-based | human | offline | MIT-0 | 32 | 2024-05-10 | 2024 | active | [code](https://github.com/amazon-science/tofueval) · [paper](https://arxiv.org/abs/2402.13249) |
| [TruthfulQA](https://github.com/sylinrl/TruthfulQA) | Benchmark | Faithfulness | Factuality | text | generation | reference-based | mixed | offline | Apache-2.0 | 941 | 2025-01-16 | 2021 | active | [code](https://github.com/sylinrl/TruthfulQA) · [paper](https://arxiv.org/abs/2109.07958) |

## Attribution & citation

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ALCE](https://github.com/princeton-nlp/ALCE) | Benchmark | Grounding | Citation quality; Answer Quality | text | generation | reference-based | mixed | offline | MIT | 526 | 2024-10-09 | 2023 | active | [code](https://github.com/princeton-nlp/ALCE) · [paper](https://arxiv.org/abs/2305.14627) |
| [Attributed QA](https://arxiv.org/abs/2212.08037) | Benchmark | Grounding | Citation quality | text | end-to-end | reference-based | human | offline | — | — | — | 2022 | active | [paper](https://arxiv.org/abs/2212.08037) |
| [AttributionBench](https://github.com/OSU-NLP-Group/AttributionBench) | Benchmark | Claim Verification | Faithfulness | text | generation | reference-based | mixed | offline | — | 10 | 2025-08-18 | 2024 | active | [code](https://github.com/OSU-NLP-Group/AttributionBench) · [paper](https://arxiv.org/abs/2402.15089) |
| [AttrScore](https://github.com/OSU-NLP-Group/AttrScore) | Benchmark | Grounding | Evidence support | text | generation | reference-free | learned-judge | offline | MIT | 56 | 2023-07-03 | 2023 | active | [code](https://github.com/OSU-NLP-Group/AttrScore) · [paper](https://arxiv.org/abs/2305.06311) |
| [ExpertQA](https://github.com/chaitanyamalaviya/ExpertQA) | Dataset | Grounding | Domain-specific; Citation quality | text | end-to-end | reference-based | human | offline | MIT | 139 | 2024-03-14 | 2023 | active | [code](https://github.com/chaitanyamalaviya/ExpertQA) · [paper](https://arxiv.org/abs/2309.07852) |
| [FEVER](https://fever.ai) | Benchmark | Claim Verification | Faithfulness | text | retrieval | reference-based | human | offline | — | — | — | 2018 | active | [paper](https://arxiv.org/abs/1803.05355) · [site](https://fever.ai) |
| [HAGRID](https://github.com/project-miracl/hagrid) | Dataset | Grounding | Citation quality | text | generation | reference-based | human | offline | Apache-2.0 | 37 | 2023-08-02 | 2023 | active | [code](https://github.com/project-miracl/hagrid) · [paper](https://arxiv.org/abs/2307.16883) |
| [LLM-AggreFact](https://github.com/Liyan06/MiniCheck) | Benchmark | Faithfulness | Meta-evaluation | text | generation | reference-based | mixed | offline | Apache-2.0 | 218 | 2025-08-27 | 2024 | active | [code](https://github.com/Liyan06/MiniCheck) · [paper](https://arxiv.org/abs/2404.10774) · [site](https://huggingface.co/datasets/lytang/LLM-AggreFact) |
| [LongFact](https://github.com/google-deepmind/long-form-factuality) | Dataset | Faithfulness | Factuality | text | generation | reference-free | mixed | offline | — | 692 | 2026-06-18 | 2024 | active | [code](https://github.com/google-deepmind/long-form-factuality) · [paper](https://arxiv.org/abs/2403.18802) |
| [RARR](https://arxiv.org/abs/2210.08726) | Methodology | Grounding | Faithfulness | text | generation | reference-free | mixed | offline | — | — | — | 2022 | active | [paper](https://arxiv.org/abs/2210.08726) |
| [VeriScore](https://github.com/Yixiao-Song/VeriScore) | Metric | Faithfulness | Factuality | text | generation | reference-free | mixed | offline | Apache-2.0 | 40 | 2025-12-17 | 2024 | active | [code](https://github.com/Yixiao-Song/VeriScore) · [paper](https://arxiv.org/abs/2406.19276) |
| [WiCE](https://github.com/ryokamoi/wice) | Dataset | Claim Verification | Faithfulness | text | generation | reference-based | human | offline | — | 44 | 2023-12-15 | 2023 | active | [code](https://github.com/ryokamoi/wice) · [paper](https://arxiv.org/abs/2303.01432) |

## Robustness & noise

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Adaptive Chameleon or Stubborn Sloth](https://github.com/OSU-NLP-Group/LLM-Knowledge-Conflict) | Benchmark | Robustness | Knowledge conflict | text | end-to-end | reference-based | heuristic | offline | Apache-2.0 | 84 | 2024-04-12 | 2023 | active | [code](https://github.com/OSU-NLP-Group/LLM-Knowledge-Conflict) · [paper](https://arxiv.org/abs/2305.13300) |
| [Astute RAG](https://arxiv.org/abs/2410.07176) | Methodology | Robustness | Faithfulness; Knowledge conflict | text | end-to-end | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2410.07176) |
| [ClashEval](https://github.com/kevinwu23/StanfordClashEval) | Benchmark | Robustness | Faithfulness; Knowledge conflict | text | end-to-end | reference-based | heuristic | offline | — | 38 | 2025-01-17 | 2024 | active | [code](https://github.com/kevinwu23/StanfordClashEval) · [paper](https://arxiv.org/abs/2404.10198) |
| [ConflictBank](https://github.com/zhaochen0110/conflictbank) | Benchmark | Robustness | Knowledge conflict | text | end-to-end | reference-based | mixed | offline | — | 72 | 2025-05-16 | 2024 | active | [code](https://github.com/zhaochen0110/conflictbank) · [paper](https://arxiv.org/abs/2408.12076) |
| [NoiserBench](https://github.com/jinyangwu/NoiserBench) | Benchmark | Robustness | Retrieval; Faithfulness | text | end-to-end | reference-based | mixed | offline | MIT | 7 | 2025-06-01 | 2024 | active | [code](https://github.com/jinyangwu/NoiserBench) · [paper](https://arxiv.org/abs/2408.13533) |
| [QE-RAG](https://arxiv.org/abs/2504.04062) | Benchmark | Robustness | Retrieval | text | retrieval | reference-based | heuristic | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2504.04062) |
| [RAAT](https://github.com/calubkk/RAAT) | Methodology | Robustness | Retrieval | text | end-to-end | reference-based | mixed | offline | — | 44 | 2024-10-28 | 2024 | active | [code](https://github.com/calubkk/RAAT) · [paper](https://arxiv.org/abs/2405.20978) |
| [RAGuard](https://arxiv.org/abs/2502.16101) | Benchmark | Robustness | Faithfulness | text | end-to-end | reference-based | mixed | offline | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2502.16101) |
| [RECALL](https://arxiv.org/abs/2311.08147) | Benchmark | Robustness | Faithfulness; Counterfactual | text | end-to-end | reference-based | heuristic | offline | — | — | — | 2023 | active | [paper](https://arxiv.org/abs/2311.08147) |
| [ReEval](https://github.com/CogComp/ReEval-LLM-Hallucination) | Framework | Faithfulness | Robustness | text | end-to-end | reference-free | llm-judge | offline | — | 2 | 2024-05-31 | 2023 | unmaintained | [code](https://github.com/CogComp/ReEval-LLM-Hallucination) · [paper](https://arxiv.org/abs/2310.12516) |
| [RGB](https://github.com/chen700564/RGB) | Benchmark suite | Robustness | Noise robustness; Counterfactual robustness | multilingual | end-to-end | reference-based | heuristic | offline | — | 375 | 2024-05-17 | 2023 | active | [code](https://github.com/chen700564/RGB) · [paper](https://arxiv.org/abs/2309.01431) |

<details><summary>Verification notes</summary>

- **RECALL** — No public code repository located; paper only.
- **ReEval** — Published at NAACL 2024 Findings; repo is under CogComp, not amazon-science.

</details>

## Security & adversarial

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | Benchmark | Safety | Agentic; Retrieval | text | end-to-end | reference-based | heuristic | offline | MIT | 780 | 2026-06-02 | 2024 | active | [code](https://github.com/ethz-spylab/agentdojo) · [paper](https://arxiv.org/abs/2406.13352) |
| [AgentHarm](https://huggingface.co/datasets/ai-safety-institute/AgentHarm) | Benchmark | Safety | Agentic | text | end-to-end | reference-free | mixed | ci | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2410.09024) · [site](https://huggingface.co/datasets/ai-safety-institute/AgentHarm) |
| [AgentPoison](https://github.com/AI-secure/AgentPoison) | Benchmark | Safety | Agentic; Retrieval | text | retrieval | reference-free | heuristic | offline | MIT | 240 | 2026-08-16 | 2024 | active | [code](https://github.com/AI-secure/AgentPoison) · [paper](https://arxiv.org/abs/2407.12784) |
| [BadRAG](https://arxiv.org/abs/2406.00083) | Benchmark | Safety | Retrieval | text | retrieval | reference-free | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2406.00083) |
| [BIPIA](https://github.com/microsoft/BIPIA) | Benchmark | Safety | Retrieval; Agentic | text | end-to-end | reference-based | heuristic | offline | — | 155 | 2024-04-15 | 2023 | active | [code](https://github.com/microsoft/BIPIA) · [paper](https://arxiv.org/abs/2312.14197) |
| [ConfusedPilot](https://arxiv.org/abs/2408.04870) | Benchmark | Safety | Privacy; Retrieval | text | end-to-end | reference-free | heuristic | production | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2408.04870) |
| [Corpus Poisoning](https://github.com/princeton-nlp/corpus-poisoning) | Benchmark | Safety | Retrieval | text | retrieval | reference-free | heuristic | offline | MIT | 51 | 2023-12-14 | 2023 | active | [code](https://github.com/princeton-nlp/corpus-poisoning) · [paper](https://arxiv.org/abs/2310.19156) |
| [GARAG](https://github.com/zomss/GARAG) | Benchmark | Robustness | Retrieval | text | end-to-end | reference-based | heuristic | offline | — | 9 | 2024-10-21 | 2024 | active | [code](https://github.com/zomss/GARAG) · [paper](https://arxiv.org/abs/2404.13948) |
| [HarmBench](https://github.com/centerforaisafety/HarmBench) | Benchmark | Safety | Robustness | text | generation | reference-free | mixed | ci | MIT | 1034 | 2024-08-16 | 2024 | active | [code](https://github.com/centerforaisafety/HarmBench) · [paper](https://arxiv.org/abs/2402.04249) · [site](https://www.harmbench.org) |
| [HijackRAG](https://arxiv.org/abs/2410.22832) | Benchmark | Safety | Retrieval | text | retrieval | reference-free | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2410.22832) |
| [InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent) | Benchmark | Safety | Agentic | text | end-to-end | reference-based | heuristic | offline | MIT | 164 | 2024-07-02 | 2024 | active | [code](https://github.com/uiuc-kang-lab/InjecAgent) · [paper](https://arxiv.org/abs/2403.02691) |
| [JailbreakBench](https://github.com/JailbreakBench/jailbreakbench) | Benchmark | Safety | Robustness | text | generation | reference-free | mixed | ci | MIT | 660 | 2025-04-04 | 2024 | active | [code](https://github.com/JailbreakBench/jailbreakbench) · [paper](https://arxiv.org/abs/2404.01318) · [site](https://jailbreakbench.github.io) |
| [Machine Against the RAG](https://arxiv.org/abs/2406.05870) | Benchmark | Safety | Retrieval | text | end-to-end | reference-free | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2406.05870) |
| [Phantom](https://arxiv.org/abs/2405.20485) | Benchmark | Safety | Retrieval; Robustness | text | end-to-end | reference-free | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2405.20485) |
| [PoisonedRAG](https://github.com/sleeepeer/PoisonedRAG) | Benchmark | Safety | Retrieval; Robustness | text | retrieval | reference-based | heuristic | offline | MIT | 298 | 2026-01-27 | 2024 | active | [code](https://github.com/sleeepeer/PoisonedRAG) · [paper](https://arxiv.org/abs/2402.07867) |
| [SafeRAG](https://github.com/IAAR-Shanghai/SafeRAG) | Benchmark | Safety | Robustness; Retrieval | multilingual | end-to-end | reference-based | mixed | offline | — | 64 | 2025-03-11 | 2025 | active | [code](https://github.com/IAAR-Shanghai/SafeRAG) · [paper](https://arxiv.org/abs/2501.18636) |
| [TrojanRAG](https://arxiv.org/abs/2405.13401) | Benchmark | Safety | Retrieval | text | retrieval | reference-free | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2405.13401) |

## Privacy & leakage

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Privacy leakage in RAG](https://github.com/phycholosogy/RAG-privacy) | Benchmark | Safety | Privacy | text | retrieval | reference-free | heuristic | offline | — | 69 | 2025-02-01 | 2024 | active | [code](https://github.com/phycholosogy/RAG-privacy) · [paper](https://arxiv.org/abs/2402.16893) |
| [RAG membership inference](https://arxiv.org/abs/2405.20446) | Benchmark | Safety | Privacy | text | retrieval | reference-free | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2405.20446) |
| [RAG-Thief](https://arxiv.org/abs/2411.14110) | Benchmark | Safety | Privacy | text | retrieval | reference-free | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2411.14110) |

## Fairness & bias

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Attribution Bias in Generator-Aware RAG](https://arxiv.org/abs/2410.12380) | Benchmark | Fairness | Grounding; Citation quality | text | generation | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2410.12380) |
| [BBQ](https://github.com/nyu-mll/BBQ) | Benchmark | Fairness | Answer Quality | text | generation | reference-based | heuristic | offline | CC-BY-4.0 | 149 | 2024-01-08 | 2021 | active | [code](https://github.com/nyu-mll/BBQ) · [paper](https://arxiv.org/abs/2110.08193) |
| [CBBQ](https://github.com/YFHuangxxxx/CBBQ) | Benchmark | Fairness | Multilingual | multilingual | generation | reference-based | mixed | offline | — | 31 | 2023-08-09 | 2023 | active | [code](https://github.com/YFHuangxxxx/CBBQ) · [paper](https://arxiv.org/abs/2306.16244) |
| [Does RAG Introduce Unfairness in LLMs?](https://arxiv.org/abs/2409.19804) | Benchmark | Fairness | Answer Quality; Retrieval | text | end-to-end | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2409.19804) |

<details><summary>Verification notes</summary>

- **Does RAG Introduce Unfairness in LLMs?** — Authors stated code would be released on acceptance; no public repository located at verification time.

</details>

## Freshness & temporal

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ComplexTempQA](https://github.com/DataScienceUIBK/ComplexTempQA) | Dataset | Freshness | Multihop; Reasoning | text | end-to-end | reference-based | heuristic | offline | CC0-1.0 | 12 | 2025-11-11 | 2024 | active | [code](https://github.com/DataScienceUIBK/ComplexTempQA) · [paper](https://arxiv.org/abs/2406.04866) |
| [DRAGON](https://github.com/RussianNLP/DRAGON) | Benchmark | Retrieval | Freshness; Answer Quality | multilingual | end-to-end | reference-based | mixed | offline | MIT | 33 | 2026-02-06 | 2025 | active | [code](https://github.com/RussianNLP/DRAGON) · [paper](https://arxiv.org/abs/2507.05713) |
| [FreshQA](https://github.com/freshllms/freshqa) | Benchmark | Freshness | Retrieval; Answer Quality | text | end-to-end | reference-based | human | offline | Apache-2.0 | 402 | 2026-05-01 | 2023 | active | [code](https://github.com/freshllms/freshqa) · [paper](https://arxiv.org/abs/2310.03214) |
| [RealTime QA](https://github.com/realtimeqa/realtimeqa_public) | Benchmark | Freshness | Retrieval | text | end-to-end | reference-based | human | offline | — | 87 | 2026-08-22 | 2022 | active | [code](https://github.com/realtimeqa/realtimeqa_public) · [paper](https://arxiv.org/abs/2207.13332) |
| [StreamingQA](https://github.com/google-deepmind/streamingqa) | Dataset | Freshness | Retrieval | text | end-to-end | reference-based | mixed | offline | Apache-2.0 | 51 | 2023-10-10 | 2022 | active | [code](https://github.com/google-deepmind/streamingqa) · [paper](https://arxiv.org/abs/2205.11388) |
| [TimeQA](https://github.com/wenhuchen/Time-Sensitive-QA) | Dataset | Freshness | Reasoning | text | end-to-end | reference-based | human | offline | BSD-3-Clause | 77 | 2022-03-03 | 2021 | active | [code](https://github.com/wenhuchen/Time-Sensitive-QA) · [paper](https://arxiv.org/abs/2108.06314) |

<details><summary>Verification notes</summary>

- **DRAGON** — EACL 2026.

</details>

## Multilingual

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BordIRlines](https://github.com/manestay/bordIRlines) | Benchmark | Multilingual | Retrieval; Fairness | multilingual | end-to-end | reference-based | mixed | offline | MIT | 1 | 2025-07-26 | 2024 | active | [code](https://github.com/manestay/bordIRlines) · [paper](https://arxiv.org/abs/2410.01171) |
| [C-MTEB](https://github.com/FlagOpen/FlagEmbedding/tree/master/research/C_MTEB) | Benchmark suite | Retrieval | Multilingual; Embedding quality | multilingual | retrieval | reference-based | heuristic | offline | MIT | 12104 | 2026-08-24 | 2023 | active | [code](https://github.com/FlagOpen/FlagEmbedding/tree/master/research/C_MTEB) · [paper](https://arxiv.org/abs/2309.07597) |
| [Mintaka](https://github.com/amazon-science/mintaka) | Dataset | Multihop | Multilingual | multilingual | end-to-end | reference-based | human | offline | CC-BY-4.0 | 119 | 2022-10-25 | 2022 | active | [code](https://github.com/amazon-science/mintaka) · [paper](https://arxiv.org/abs/2210.01613) |
| [MKQA](https://github.com/apple/ml-mkqa) | Dataset | Retrieval | Multilingual; Answer Quality | multilingual | end-to-end | reference-based | human | offline | Apache-2.0 | 196 | 2022-06-16 | 2020 | active | [code](https://github.com/apple/ml-mkqa) · [paper](https://arxiv.org/abs/2007.15207) |
| [MLQA](https://github.com/facebookresearch/MLQA) | Dataset | Retrieval | Multilingual | multilingual | generation | reference-based | human | offline | — | 311 | 2021-08-31 | 2019 | archived | [code](https://github.com/facebookresearch/MLQA) · [paper](https://arxiv.org/abs/1910.07475) |
| [Mr. TyDi](https://github.com/castorini/mr.tydi) | Dataset | Retrieval | Multilingual | multilingual | retrieval | reference-based | human | offline | Apache-2.0 | 83 | 2022-02-16 | 2021 | active | [code](https://github.com/castorini/mr.tydi) · [paper](https://arxiv.org/abs/2108.08787) |
| [NoMIRACL](https://github.com/project-miracl/nomiracl) | Benchmark | Robustness | Multilingual; Faithfulness | multilingual | end-to-end | reference-based | mixed | offline | Apache-2.0 | 27 | 2024-11-29 | 2023 | active | [code](https://github.com/project-miracl/nomiracl) · [paper](https://arxiv.org/abs/2312.11361) |
| [SWIM-IR](https://github.com/google-research-datasets/swim-ir) | Dataset | Retrieval | Multilingual | multilingual | retrieval | reference-based | mixed | offline | — | 50 | 2023-11-13 | 2023 | archived | [code](https://github.com/google-research-datasets/swim-ir) · [paper](https://arxiv.org/abs/2311.05800) |
| [TyDi QA](https://github.com/google-research-datasets/tydiqa) | Dataset | Retrieval | Multilingual | multilingual | end-to-end | reference-based | human | offline | Apache-2.0 | 319 | 2020-05-28 | 2020 | archived | [code](https://github.com/google-research-datasets/tydiqa) · [paper](https://arxiv.org/abs/2003.05002) |
| [XOR-TyDi QA](https://github.com/AkariAsai/XORQA) | Dataset | Retrieval | Multilingual; Cross-lingual | multilingual | retrieval | reference-based | human | offline | MIT | 80 | 2021-06-03 | 2021 | active | [code](https://github.com/AkariAsai/XORQA) · [paper](https://arxiv.org/abs/2010.11856) |
| [XQuAD](https://github.com/google-deepmind/xquad) | Dataset | Retrieval | Multilingual | multilingual | generation | reference-based | human | offline | — | 212 | 2021-11-12 | 2019 | active | [code](https://github.com/google-deepmind/xquad) · [paper](https://arxiv.org/abs/1910.11856) |

<details><summary>Verification notes</summary>

- **C-MTEB** — Lives inside the FlagEmbedding repository alongside the BGE models.

</details>

## Domain-specific: medical

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [BioASQ](http://www.bioasq.org) | Benchmark | Domain-specific | Retrieval; Answer Quality | text | end-to-end | reference-based | human | offline | — | — | — | 2013 | active | [site](http://www.bioasq.org) |
| [HealthBench](https://github.com/openai/simple-evals) | Benchmark | Domain-specific | Answer Quality; Safety | text | generation | reference-based | llm-judge | offline | MIT | 4619 | 2026-04-22 | 2025 | active | [code](https://github.com/openai/simple-evals) · [paper](https://arxiv.org/abs/2505.08775) |
| [K-QA](https://github.com/Itaymanes/K-QA) | Dataset | Domain-specific | Faithfulness | text | generation | reference-based | human | offline | MIT | 18 | 2024-05-26 | 2024 | active | [code](https://github.com/Itaymanes/K-QA) · [paper](https://arxiv.org/abs/2401.14493) |
| [MedHallu](https://github.com/MedHallu/MedHallu) | Benchmark | Faithfulness | Hallucination; Domain-specific | text | generation | reference-based | mixed | offline | MIT | 24 | 2025-04-25 | 2025 | active | [code](https://github.com/MedHallu/MedHallu) · [paper](https://arxiv.org/abs/2502.14302) |
| [MedMCQA](https://github.com/medmcqa/medmcqa) | Dataset | Domain-specific | Answer Quality | text | end-to-end | reference-based | heuristic | offline | MIT | 296 | 2022-11-28 | 2022 | active | [code](https://github.com/medmcqa/medmcqa) · [paper](https://arxiv.org/abs/2203.14371) |
| [MedQA](https://github.com/jind11/MedQA) | Dataset | Domain-specific | Answer Quality | multilingual | end-to-end | reference-based | heuristic | offline | MIT | 392 | 2022-12-01 | 2020 | active | [code](https://github.com/jind11/MedQA) · [paper](https://arxiv.org/abs/2009.13081) |
| [MedRGB](https://arxiv.org/abs/2411.09213) | Benchmark | Robustness | Domain-specific | text | end-to-end | reference-based | mixed | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2411.09213) |
| [MIRAGE](https://github.com/gzxiong/MIRAGE) | Benchmark | Domain-specific | Retrieval; Answer Quality | text | end-to-end | reference-based | heuristic | offline | — | 214 | 2026-02-06 | 2024 | active | [code](https://github.com/gzxiong/MIRAGE) · [paper](https://arxiv.org/abs/2402.13178) |
| [PubMedQA](https://github.com/pubmedqa/pubmedqa) | Dataset | Domain-specific | Answer Quality | text | end-to-end | reference-based | human | offline | MIT | 439 | 2023-04-18 | 2019 | active | [code](https://github.com/pubmedqa/pubmedqa) · [paper](https://arxiv.org/abs/1909.06146) |

<details><summary>Verification notes</summary>

- **MedHallu** — EMNLP 2025.

</details>

## Domain-specific: legal

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [CaseHOLD](https://github.com/reglab/casehold) | Dataset | Domain-specific | Retrieval; Reasoning | text | retrieval | reference-based | heuristic | offline | Apache-2.0 | 95 | 2023-03-27 | 2021 | active | [code](https://github.com/reglab/casehold) · [paper](https://arxiv.org/abs/2104.08671) |
| [CUAD](https://github.com/The-Atticus-Project/cuad) | Dataset | Domain-specific | Retrieval | text | retrieval | reference-based | human | offline | — | 548 | 2023-07-13 | 2021 | active | [code](https://github.com/The-Atticus-Project/cuad) · [paper](https://arxiv.org/abs/2103.06268) |
| [LegalBench](https://github.com/HazyResearch/legalbench) | Benchmark suite | Domain-specific | Answer Quality; Reasoning | text | generation | reference-based | heuristic | offline | — | 629 | 2026-03-30 | 2023 | active | [code](https://github.com/HazyResearch/legalbench) · [paper](https://arxiv.org/abs/2308.11462) · [site](https://hazyresearch.stanford.edu/legalbench/) |
| [LegalBench-RAG](https://github.com/zeroentropy-ai/legalbenchrag) | Benchmark | Retrieval | Answer Quality; Domain-specific | text | retrieval | reference-based | heuristic | offline | MIT | 204 | 2025-05-30 | 2024 | active | [code](https://github.com/zeroentropy-ai/legalbenchrag) · [paper](https://arxiv.org/abs/2408.10343) |

## Domain-specific: finance

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ConvFinQA](https://github.com/czyssrs/ConvFinQA) | Dataset | Multi-turn | Structured; Reasoning | structured | end-to-end | reference-based | heuristic | offline | MIT | 126 | 2022-11-09 | 2022 | active | [code](https://github.com/czyssrs/ConvFinQA) · [paper](https://arxiv.org/abs/2210.03849) |
| [DocFinQA](https://arxiv.org/abs/2401.06915) | Dataset | Long-context | Structured; Domain-specific | long-context | end-to-end | reference-based | heuristic | offline | — | — | — | 2024 | active | [paper](https://arxiv.org/abs/2401.06915) |
| [FinanceBench](https://github.com/patronus-ai/financebench) | Benchmark | Domain-specific | Retrieval; Answer Quality | text | end-to-end | reference-based | human | offline | — | 353 | 2024-12-03 | 2023 | active | [code](https://github.com/patronus-ai/financebench) · [paper](https://arxiv.org/abs/2311.11944) |
| [FinQA](https://github.com/czyssrs/FinQA) | Dataset | Domain-specific | Reasoning; Structured | structured | end-to-end | reference-based | heuristic | offline | MIT | 387 | 2022-06-06 | 2021 | active | [code](https://github.com/czyssrs/FinQA) · [paper](https://arxiv.org/abs/2109.00122) |

## Domain-specific: telecom

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [TeleQnA](https://github.com/netop-team/TeleQnA) | Benchmark | Domain-specific | Retrieval; Answer Quality | text | end-to-end | reference-based | mixed | offline | MIT | 81 | 2024-01-16 | 2023 | active | [code](https://github.com/netop-team/TeleQnA) · [paper](https://arxiv.org/abs/2310.15051) |

## Domain-specific: science

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [LAB-Bench](https://github.com/Future-House/LAB-Bench) | Benchmark | Domain-specific | Retrieval; Reasoning | multimodal | end-to-end | reference-based | mixed | offline | CC-BY-SA-4.0 | 127 | 2025-09-27 | 2024 | active | [code](https://github.com/Future-House/LAB-Bench) · [paper](https://arxiv.org/abs/2407.10362) |
| [SciFact](https://github.com/allenai/scifact) | Dataset | Claim Verification | Retrieval; Domain-specific | text | retrieval | reference-based | human | offline | — | 268 | 2023-10-15 | 2020 | active | [code](https://github.com/allenai/scifact) · [paper](https://arxiv.org/abs/2004.14974) |
| [SPIQA](https://github.com/google/spiqa) | Dataset | Multimodal | Domain-specific; Retrieval | multimodal | end-to-end | reference-based | mixed | offline | Apache-2.0 | 76 | 2025-01-13 | 2024 | archived | [code](https://github.com/google/spiqa) · [paper](https://arxiv.org/abs/2407.09413) |

## Domain-specific: other verticals

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [CDQA](https://github.com/Alibaba-NLP/CDQA) | Benchmark | Domain-specific | Freshness; Retrieval | multilingual | end-to-end | reference-based | mixed | offline | — | 17 | 2024-12-13 | 2024 | active | [code](https://github.com/Alibaba-NLP/CDQA) · [paper](https://arxiv.org/abs/2402.19248) |
| [DomainRAG](https://github.com/ShootingWong/DomainRAG) | Benchmark | Domain-specific | Retrieval; Robustness | multilingual | end-to-end | reference-based | mixed | offline | — | 32 | 2024-05-23 | 2024 | active | [code](https://github.com/ShootingWong/DomainRAG) · [paper](https://arxiv.org/abs/2406.05654) |

## Vector search & indexing

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ANN-Benchmarks](https://github.com/erikbern/ann-benchmarks) | Benchmark | Retrieval | Efficiency | any | indexing | reference-based | heuristic | offline | MIT | 5720 | 2026-07-10 | 2018 | active | [code](https://github.com/erikbern/ann-benchmarks) · [paper](https://arxiv.org/abs/1807.05614) · [site](https://ann-benchmarks.com) |
| [Big ANN Benchmarks](https://github.com/harsha-simhadri/big-ann-benchmarks) | Benchmark | Retrieval | Efficiency | any | indexing | reference-based | heuristic | offline | MIT | 448 | 2026-07-13 | 2021 | active | [code](https://github.com/harsha-simhadri/big-ann-benchmarks) |
| [vector-db-benchmark](https://github.com/qdrant/vector-db-benchmark) | Benchmark | Retrieval | Efficiency | any | indexing | reference-based | heuristic | offline | Apache-2.0 | 368 | 2026-08-28 | 2022 | active | [code](https://github.com/qdrant/vector-db-benchmark) · [site](https://qdrant.tech/benchmarks/) |
| [VectorDBBench](https://github.com/zilliztech/VectorDBBench) | Benchmark | Retrieval | Efficiency | any | indexing | reference-based | heuristic | offline | MIT | 1172 | 2026-08-27 | 2023 | active | [code](https://github.com/zilliztech/VectorDBBench) |

<details><summary>Verification notes</summary>

- **VectorDBBench** — VDBBench is the current name of this benchmark; it lives in the same zilliztech/VectorDBBench repository.

</details>

## Efficiency & serving

| Name | Type | Primary | Secondary | Modality | Layer | Reference | Automation | Stage | Licence | Stars | Last activity | Year | Status | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [RAG-Performance](https://github.com/SciPhi-AI/RAG-Performance) | Benchmark | Efficiency | Latency; Throughput | any | end-to-end | n/a | heuristic | production | MIT | 19 | 2024-07-23 | 2024 | active | [code](https://github.com/SciPhi-AI/RAG-Performance) |
| [RAGPulse](https://arxiv.org/abs/2511.12979) | Dataset | Efficiency | Latency; Throughput | any | end-to-end | n/a | heuristic | production | — | — | — | 2025 | active | [paper](https://arxiv.org/abs/2511.12979) |
