# Awesome RAG Evaluation

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Entries](https://img.shields.io/badge/entries-547-blue) ![Links](https://img.shields.io/badge/links-verified-brightgreen) [![License: CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)

> A curated, link-verified list of benchmarks, datasets, frameworks, platforms, metrics, methodologies, judge models, leaderboards and papers for evaluating Retrieval-Augmented Generation (RAG) systems.

**547 entries** across 9 sections. 486 carry at least one live link. Last verified **2026-08-30**.

Every URL is checked against a live source (GitHub API, arXiv, HTTP) by [`scripts/verify.py`](scripts/verify.py). Nothing is written from memory: repository metadata, licences and maintenance status come from the API response, and entries whose links fail verification are held back rather than published. Projects tagged `archived` or `unmaintained` are labelled from their real last-commit date, not guessed.

## Contents

- [Benchmarks & Datasets](#benchmarks--datasets) (251)
  - [End-to-end RAG benchmarks](#end-to-end-rag-benchmarks) (17)
  - [Retrieval & IR benchmarks](#retrieval--ir-benchmarks) (16)
  - [Knowledge-intensive QA](#knowledge-intensive-qa) (9)
  - [Multi-hop & reasoning](#multi-hop--reasoning) (10)
  - [Long-context](#long-context) (21)
  - [Multimodal & document RAG](#multimodal--document-rag) (22)
  - [Document parsing & chunking](#document-parsing--chunking) (2)
  - [Multi-turn & conversational](#multi-turn--conversational) (13)
  - [Structured & tabular RAG](#structured--tabular-rag) (10)
  - [Graph & structured RAG](#graph--structured-rag) (4)
  - [Agentic & tool-use retrieval](#agentic--tool-use-retrieval) (19)
  - [Faithfulness & hallucination](#faithfulness--hallucination) (15)
  - [Attribution & citation](#attribution--citation) (12)
  - [Robustness & noise](#robustness--noise) (11)
  - [Security & adversarial](#security--adversarial) (17)
  - [Privacy & leakage](#privacy--leakage) (3)
  - [Fairness & bias](#fairness--bias) (4)
  - [Freshness & temporal](#freshness--temporal) (6)
  - [Multilingual](#multilingual) (11)
  - [Domain-specific: medical](#domain-specific-medical) (9)
  - [Domain-specific: legal](#domain-specific-legal) (4)
  - [Domain-specific: finance](#domain-specific-finance) (4)
  - [Domain-specific: telecom](#domain-specific-telecom) (1)
  - [Domain-specific: science](#domain-specific-science) (3)
  - [Domain-specific: other verticals](#domain-specific-other-verticals) (2)
  - [Vector search & indexing](#vector-search--indexing) (4)
  - [Efficiency & serving](#efficiency--serving) (2)
- [Frameworks & Libraries](#frameworks--libraries) (78)
  - [RAG-native evaluation](#rag-native-evaluation) (24)
  - [General LLM eval harnesses](#general-llm-eval-harnesses) (20)
  - [IR evaluation tooling](#ir-evaluation-tooling) (10)
  - [Document parsing & chunking](#document-parsing--chunking-1) (8)
  - [Synthetic data generation](#synthetic-data-generation) (1)
  - [Security & red-teaming](#security--red-teaming) (7)
  - [Domain-specific: medical](#domain-specific-medical-1) (1)
  - [Domain-specific: science](#domain-specific-science-1) (1)
  - [Graph & structured RAG](#graph--structured-rag-1) (3)
  - [RAG orchestration with evaluation](#rag-orchestration-with-evaluation) (3)
- [Platforms & Observability](#platforms--observability) (38)
  - [Open-source LLM observability](#open-source-llm-observability) (19)
  - [Commercial eval platforms](#commercial-eval-platforms) (19)
- [Metrics](#metrics) (80)
  - [Retrieval & ranking](#retrieval--ranking) (15)
  - [RAG-specific](#rag-specific) (17)
  - [Attribution & citation](#attribution--citation-1) (5)
  - [Hallucination & factuality](#hallucination--factuality) (2)
  - [Lexical overlap](#lexical-overlap) (7)
  - [Semantic similarity](#semantic-similarity) (6)
  - [Calibration & uncertainty](#calibration--uncertainty) (7)
  - [Efficiency & cost](#efficiency--cost) (6)
  - [Safety & security](#safety--security) (4)
  - [Human evaluation](#human-evaluation) (7)
  - [Statistical rigour](#statistical-rigour) (4)
- [Methodologies & Protocols](#methodologies--protocols) (40)
  - [Evaluation designs](#evaluation-designs) (14)
  - [Judging protocols](#judging-protocols) (9)
  - [Verification methods](#verification-methods) (5)
  - [Data generation](#data-generation) (5)
  - [Safety methods](#safety-methods) (4)
  - [Adaptive & self-reflective RAG](#adaptive--self-reflective-rag) (3)
- [Judge & Factuality Models](#judge--factuality-models) (23)
  - [Factuality models](#factuality-models) (11)
  - [Open judge models](#open-judge-models) (8)
  - [Safety classifiers](#safety-classifiers) (4)
- [Leaderboards](#leaderboards) (13)
  - [Agentic](#agentic) (1)
  - [Faithfulness](#faithfulness) (3)
  - [General LLM](#general-llm) (7)
  - [Multimodal & document](#multimodal--document) (1)
  - [Retrieval & embeddings](#retrieval--embeddings) (1)
- [Surveys & Papers](#surveys--papers) (14)
  - [Faithfulness surveys](#faithfulness-surveys) (1)
  - [Judging surveys](#judging-surveys) (2)
  - [Key empirical findings](#key-empirical-findings) (3)
  - [RAG evaluation surveys](#rag-evaluation-surveys) (4)
  - [RAG surveys](#rag-surveys) (4)
- [Learning Resources](#learning-resources) (10)
  - [Applied research](#applied-research) (4)
  - [Curated lists](#curated-lists) (1)
  - [Tool documentation](#tool-documentation) (5)

## How to choose

Most RAG evaluation mistakes are category errors, so start here:

| If you want to know | Measure at | Start with |
|---|---|---|
| Is the retriever finding the evidence? | Retrieval only | Recall@k, nDCG, [BEIR](#retrieval--ir-benchmarks) |
| Is the answer supported by what was retrieved? | Generation only | Faithfulness, groundedness, [Ragas](#rag-native-evaluation) |
| Does it cite honestly? | Generation only | Citation precision/recall, [ALCE](#attribution--citation) |
| Does it hold up on messy input? | End to end | [RGB](#robustness--noise), noise sensitivity |
| Can it be attacked through the corpus? | End to end | [PoisonedRAG](#security--adversarial), attack success rate |
| Is it regressing week to week? | Production | [a tracing platform](#platforms--observability) + a pinned eval suite |

Two rules worth internalising: **generation quality is capped by retrieval recall**, so measure retrieval in isolation first; and **validate any LLM judge against human labels on your own data** before trusting its numbers ([judge calibration](#verification-methods)).

## Legend

| Field | Meaning |
|---|---|
| Reference dependence | `reference-free`: no gold answers needed, safe in production. `reference-based`: needs labelled data. `judge-based`: needs a scoring model. |
| Pipeline layer | `retrieval`, `generation`, `end-to-end`, `indexing`, `monitoring`, `data` |
| `archived` / `unmaintained` | Derived from the repository's real last-push date, not from reputation |

Full taxonomy columns for every entry: [`data/entries.csv`](data/entries.csv), or the per-section tables in [`docs/`](docs/).

## Benchmarks & Datasets

*Testbeds you run a system against, grouped by what they actually stress: retrieval, faithfulness, long context, robustness, security. Picking a benchmark that does not target your failure mode wastes the run.*

251 entries · [full table with all taxonomy columns](docs/benchmarks.md)

### End-to-end RAG benchmarks

- [BenchmarkQED](https://github.com/microsoft/benchmark-qed) - Microsoft's automated pipeline for query generation, evaluation and dataset construction to benchmark RAG at scale.
- [CoFE-RAG](https://arxiv.org/abs/2410.12248) - Full-chain RAG evaluation covering chunking, retrieval, reranking and generation with multi-granularity keyword labels.
- [CRAG](https://github.com/facebookresearch/CRAG) - Meta's factual QA benchmark with mock search and knowledge-graph APIs spanning five domains and eight question types. ([paper](https://arxiv.org/abs/2406.04744))
- [CRUD-RAG](https://github.com/IAAR-Shanghai/CRUD_RAG) - Chinese RAG benchmark organised around Create, Read, Update and Delete operations rather than QA alone. ([paper](https://arxiv.org/abs/2401.17043))
- [eRAG](https://github.com/alirezasalemi7/eRAG) - Evaluates retrievers by scoring the downstream LLM output produced from each retrieved document individually. ([paper](https://arxiv.org/abs/2404.13781))
- [FeB4RAG](https://github.com/ielab/FeB4RAG) - Dataset for evaluating federated search in RAG, where results must be merged across many independent search engines. ([paper](https://arxiv.org/abs/2402.11891))
- [FRAMES](https://huggingface.co/datasets/google/frames-benchmark) - Google benchmark jointly testing factuality, retrieval and multi-hop reasoning in a single end-to-end evaluation set. ([paper](https://arxiv.org/abs/2409.12941))
- [GaRAGe](https://arxiv.org/abs/2506.07671) - Large benchmark with human-curated long-form answers and grounding-passage labels for fine-grained attribution scoring.
- [Global RAG benchmark](https://arxiv.org/abs/2510.26205) - Benchmark for corpus-level reasoning where answers require aggregating across an entire collection rather than a few passages.
- [InstructRAG](https://github.com/weizhepei/InstructRAG) - Denoising approach where the model explains how retrieved documents support the answer, with matching evaluation. ([paper](https://arxiv.org/abs/2406.13629))
- [LIT-RAGBench](https://arxiv.org/abs/2603.06198) - Benchmark isolating generator capabilities in RAG, holding retrieval fixed to score the generation stage alone.
- [OmniEval](https://github.com/RUC-NLPIR/OmniEval) - Omnidirectional and automatic RAG benchmark in the financial domain with matrix-based task/topic decomposition. ([paper](https://arxiv.org/abs/2412.13018))
- [Open RAG Benchmark](https://github.com/vectara/open-rag-bench) - Vectara's multimodal RAG benchmark dataset built from arXiv PDFs with text, table and image-derived queries.
- [RAG Playground](https://arxiv.org/abs/2412.12322) - Open-source framework comparing retrieval strategies and prompting patterns under a unified evaluation harness.
- [RAG-QA Arena](https://github.com/awslabs/rag-qa-arena) - Long-form RAG QA benchmark with human-written cross-domain answers, evaluated by model-based pairwise comparison. ([paper](https://arxiv.org/abs/2407.13998))
- [RAGBench](https://huggingface.co/datasets/galileo-ai/ragbench) - 100k-example RAG benchmark across five industry domains, scored with the TRACe framework (utilisation, relevance, adherence, completeness). ([paper](https://arxiv.org/abs/2407.11005))
- [SCARF](https://arxiv.org/abs/2504.07803) - Modular black-box benchmarking framework for comparing deployed RAG stacks end to end.

### Retrieval & IR benchmarks

- [BEIR](https://github.com/beir-cellar/beir) - Heterogeneous zero-shot IR benchmark spanning 18 datasets and 9 task types, the default sanity check for any retriever. ([paper](https://arxiv.org/abs/2104.08663))
- [BIRCO](https://github.com/BIRCO-benchmark/BIRCO_dataset) - Retrieval benchmark with complex, multi-faceted information needs that single-vector similarity handles poorly. ([paper](https://arxiv.org/abs/2402.14151))
- [BRIGHT](https://github.com/xlang-ai/BRIGHT) - Reasoning-intensive retrieval benchmark where relevant documents cannot be found by surface lexical or semantic overlap alone. ([paper](https://arxiv.org/abs/2407.12883))
- [CoIR](https://github.com/CoIR-team/coir) - Code retrieval benchmark covering 10 datasets across 8 code retrieval task types and 7 programming languages. ([paper](https://arxiv.org/abs/2407.02883))
- [FollowIR](https://github.com/orionw/FollowIR) - Tests whether retrieval models actually follow detailed instructions in queries rather than ignoring them. ([paper](https://arxiv.org/abs/2403.15246))
- [FreshStack](https://github.com/fresh-stack/freshstack) - Automatically built retrieval benchmark from recent technical Q&A and code, designed to resist contamination. ([paper](https://arxiv.org/abs/2504.13128))
- [LoTTE](https://github.com/stanford-futuredata/ColBERT) - Long-tail topic-stratified retrieval benchmark from StackExchange, released with ColBERTv2 to test out-of-domain search. ([paper](https://arxiv.org/abs/2112.01488))
- [MIRACL](https://github.com/project-miracl/miracl) - Multilingual retrieval dataset with human-annotated relevance judgements across 18 typologically diverse languages. ([paper](https://arxiv.org/abs/2210.09984))
- [MMTEB](https://github.com/embeddings-benchmark/mteb) - Community-scale multilingual extension of MTEB covering over 500 tasks across more than 250 languages. ([paper](https://arxiv.org/abs/2502.13595))
- [MS MARCO](https://microsoft.github.io/msmarco/) - Large-scale passage and document ranking dataset from Bing queries that underpins most modern retriever training and evaluation. ([paper](https://arxiv.org/abs/1611.09268))
- [MTEB](https://github.com/embeddings-benchmark/mteb) - Massive embedding benchmark covering retrieval, reranking, clustering, classification and STS, with a live public leaderboard. ([paper](https://arxiv.org/abs/2210.07316), [site](https://huggingface.co/spaces/mteb/leaderboard))
- [NanoBEIR](https://huggingface.co/zeta-alpha-ai) - Miniaturised BEIR subsets that give a fast, cheap approximation of full BEIR for rapid retriever iteration.
- [RAR-b](https://github.com/gowitheflow-1998/RAR-b) - Recasts reasoning tasks as retrieval problems to test whether retrievers encode reasoning ability. ([paper](https://arxiv.org/abs/2404.06347))
- [TREC Deep Learning Track](https://microsoft.github.io/msmarco/TREC-Deep-Learning) - Annual NIST track providing deeply judged passage and document ranking test collections built on MS MARCO.
- [TREC RAG Track](https://trec-rag.github.io/) - NIST TREC track evaluating end-to-end RAG with retrieval, augmented generation and nugget-based answer assessment.
- [TREC RAGTIME](https://trec-ragtime.github.io/) - TREC shared task on multilingual report generation from news with citation-level evaluation of generated reports.

### Knowledge-intensive QA

- [AmbigQA](https://github.com/shmsw25/AmbigQA) - Identifies and disambiguates ambiguous open-domain questions, exposing systems that commit to one reading silently. ([paper](https://arxiv.org/abs/2004.10645))
- [ASQA](https://github.com/google-research/language/tree/master/language/asqa) - Long-form QA over ambiguous questions where a correct answer must cover every valid interpretation; a core ALCE evaluation set. ([paper](https://arxiv.org/abs/2204.06092))
- [ELI5](https://github.com/facebookresearch/ELI5) - Long-form question answering from Reddit with supporting web documents, an early retrieval-augmented generation testbed. ([paper](https://arxiv.org/abs/1907.09190)) `archived`
- [KILT](https://github.com/facebookresearch/KILT) - Unified benchmark of 11 knowledge-intensive tasks grounded in a single Wikipedia snapshot with provenance annotations. ([paper](https://arxiv.org/abs/2009.02252)) `archived`
- [NarrativeQA](https://github.com/google-deepmind/narrativeqa) - QA over full books and movie scripts, requiring synthesis across an entire narrative rather than local lookup. ([paper](https://arxiv.org/abs/1712.07040))
- [Natural Questions](https://github.com/google-research-datasets/natural-questions) - Real anonymised Google queries paired with Wikipedia pages and human-annotated long and short answers. ([site](https://ai.google.com/research/NaturalQuestions)) `archived`
- [QAMPARI](https://github.com/samsam3232/qampari) - QA benchmark where every question has many correct answers scattered across passages, stressing retrieval recall rather than precision. ([paper](https://arxiv.org/abs/2205.12665))
- [QuALITY](https://github.com/nyu-mll/quality) - Multiple-choice reading comprehension over ~5000-token documents where answers require reading the whole text. ([paper](https://arxiv.org/abs/2112.08608))
- [TriviaQA](https://github.com/mandarjoshi90/triviaqa) - Trivia question-answer-evidence triples widely used as an open-domain QA testbed for retrieval-augmented models. ([paper](https://arxiv.org/abs/1705.03551))

### Multi-hop & reasoning

- [2WikiMultihopQA](https://github.com/Alab-NII/2wikimultihop) - Multi-hop dataset pairing Wikipedia text with structured knowledge-graph reasoning paths for each question. ([paper](https://arxiv.org/abs/2011.01060))
- [Bamboogle](https://github.com/ofirpress/self-ask) - Hand-built compositional questions that search engines answer incorrectly, released with the Self-Ask prompting method. ([paper](https://arxiv.org/abs/2210.03350))
- [ComplexWebQuestions](https://arxiv.org/abs/1803.06643) - Complex questions built by composing simpler ones over a knowledge base, widely used for multi-hop retrieval evaluation.
- [CRUMQs](https://github.com/pybeebee/CRUMQs) - Pipeline for building unanswerable, uncheatable, realistic multi-hop queries that resist disconnected reasoning shortcuts. ([paper](https://arxiv.org/abs/2510.11956))
- [FanOutQA](https://github.com/zhudotexe/fanoutqa) - Fan-out questions requiring information about many entities at once, a retrieval pattern single-hop benchmarks never test. ([paper](https://arxiv.org/abs/2402.14116))
- [HotpotQA](https://github.com/hotpotqa/hotpot) - Multi-hop QA over Wikipedia with sentence-level supporting-fact annotations, the canonical multi-hop retrieval testbed. ([paper](https://arxiv.org/abs/1809.09600), [site](https://hotpotqa.github.io/))
- [MoreHopQA](https://github.com/Alab-NII/morehopqa) - Multi-hop QA requiring genuine generative reasoning in the final hop rather than extraction of a span. ([paper](https://arxiv.org/abs/2406.13397))
- [MultiHop-RAG](https://github.com/yixuantt/MultiHop-RAG) - RAG-specific multi-hop benchmark over a news corpus with queries requiring evidence from several documents. ([paper](https://arxiv.org/abs/2401.15391))
- [MuSiQue](https://github.com/StonyBrookNLP/musique) - Multi-hop QA built by composing single-hop questions so shortcuts and disconnected reasoning are penalised. ([paper](https://arxiv.org/abs/2108.00573))
- [StrategyQA](https://github.com/eladsegal/strategyqa) - Implicit multi-hop questions where the required reasoning steps are not stated in the question itself. ([paper](https://arxiv.org/abs/2101.02235))

### Long-context

- [BABILong](https://github.com/booydar/babilong) - Embeds bAbI reasoning tasks inside arbitrarily long distractor text to separate retrieval from reasoning failure. ([paper](https://arxiv.org/abs/2406.10149))
- [Counting-Stars](https://github.com/nick7nlp/Counting-Stars) - Multi-evidence long-context test requiring the model to count and track many inserted items, not just find one needle. ([paper](https://arxiv.org/abs/2403.11802))
- [FlenQA](https://github.com/alonj/Same-Task-More-Tokens) - Isolates input length as the only variable to show reasoning degrades with context length even when the task is identical. ([paper](https://arxiv.org/abs/2402.14848))
- [HELMET](https://github.com/princeton-nlp/HELMET) - Application-centric long-context benchmark that explicitly includes RAG and many-shot settings with reliable model-based scoring. ([paper](https://arxiv.org/abs/2410.02694))
- [InfiniteBench](https://github.com/OpenBMB/InfiniteBench) - Benchmark targeting contexts beyond 100k tokens across retrieval, code, math and dialogue tasks. ([paper](https://arxiv.org/abs/2402.13718))
- [L-Eval](https://github.com/OpenLMLab/LEval) - Long-context benchmark of 20 sub-tasks with length-instruction-enhanced scoring to make judging fairer. ([paper](https://arxiv.org/abs/2307.11088))
- [LOFT](https://github.com/google-deepmind/loft) - DeepMind benchmark testing whether million-token context can replace retrieval, RAG and SQL pipelines outright. ([paper](https://arxiv.org/abs/2406.13121))
- [LongBench](https://github.com/THUDM/LongBench) - Bilingual multitask benchmark for long-context understanding across QA, summarisation, few-shot and code tasks. ([paper](https://arxiv.org/abs/2308.14508))
- [LongBench v2](https://github.com/THUDM/LongBench) - Harder successor to LongBench with 503 multiple-choice questions over contexts up to two million words. ([paper](https://arxiv.org/abs/2412.15204))
- [LooGLE](https://github.com/bigai-nlco/LooGLE) - Long-dependency benchmark distinguishing short-dependency shortcuts from genuine long-range comprehension. ([paper](https://arxiv.org/abs/2311.04939))
- [LV-Eval](https://github.com/infinigence/LVEval) - Five length levels up to 256k with confusing facts inserted and keyword replacement to defeat memorisation. ([paper](https://arxiv.org/abs/2402.05136))
- [Michelangelo](https://arxiv.org/abs/2409.12640) - DeepMind's synthetic long-context benchmark measuring reasoning beyond retrieval via latent structure queries.
- [MM-NIAH](https://github.com/OpenGVLab/MM-NIAH) - Comprehensive benchmark for long multimodal document comprehension with retrieval, counting and reasoning needles. ([paper](https://arxiv.org/abs/2406.07230))
- [MMLongBench-Doc](https://github.com/mayubo2333/MMLongBench-Doc) - Long-document understanding benchmark averaging 47 pages per document with cross-page evidence requirements. ([paper](https://arxiv.org/abs/2407.01523))
- [MMNeedle](https://github.com/Wang-ML-Lab/multimodal-needle-in-a-haystack) - Needle-in-a-haystack evaluation for multimodal LLMs using stitched image grids as the haystack. ([paper](https://arxiv.org/abs/2406.11230), [site](https://mmneedle.github.io/))
- [Needle In A Haystack](https://github.com/gkamradt/needle-in-a-haystack) - The original pressure test that hides a fact at varying depths in a long context and asks the model to retrieve it.
- [NoLiMa](https://github.com/adobe-research/NoLiMa) - Needle-style test with the lexical overlap removed, so the model must associate rather than string-match. ([paper](https://arxiv.org/abs/2502.05167))
- [RULER](https://github.com/NVIDIA/RULER) - NVIDIA's synthetic long-context benchmark with configurable sequence length, showing effective context is far below claimed. ([paper](https://arxiv.org/abs/2404.06654))
- [SCROLLS](https://github.com/tau-nlp/scrolls) - Standardised suite of long-document summarisation, QA and NLI tasks that predates and underpins ZeroSCROLLS. ([paper](https://arxiv.org/abs/2201.03533))
- [U-NIAH](https://github.com/Tongji-KGLLM/U-NIAH) - Unified framework systematically comparing needle-in-a-haystack variants against RAG under matched conditions. ([paper](https://arxiv.org/abs/2503.00353)) `unmaintained`
- [ZeroSCROLLS](https://github.com/tau-nlp/zero_scrolls) - Zero-shot long-text understanding benchmark covering summarisation, QA and aggregation over long inputs. ([paper](https://arxiv.org/abs/2305.14196))

### Multimodal & document RAG

- [ChartQA](https://github.com/vis-nlp/ChartQA) - QA over charts requiring visual and logical reasoning, a common failure point for document RAG on reports. ([paper](https://arxiv.org/abs/2203.10244))
- [CRAG-MM](https://www.aicrowd.com/challenges/meta-crag-mm-challenge-2025) - Meta's multimodal, multi-turn extension of CRAG built around wearable-device image queries.
- [DocVQA](https://www.docvqa.org) - Foundational document visual question answering dataset over scanned document images. ([paper](https://arxiv.org/abs/2007.00398))
- [DUDE](https://arxiv.org/abs/2305.08455) - Multi-domain, multi-page document understanding benchmark spanning diverse document types and eras.
- [Encyclopedic-VQA](https://arxiv.org/abs/2306.09224) - Large visual QA dataset with controlled Wikipedia evidence, explicitly designed to evaluate multimodal retrieval.
- [InfographicVQA](https://www.docvqa.org/datasets/infographicvqa) - QA over infographics combining layout, text and graphics, testing parsing of visually dense pages. ([paper](https://arxiv.org/abs/2104.12756))
- [InfoSeek](https://github.com/open-vision-language/infoseek) - Visual questions requiring fine-grained external knowledge that vision-language models cannot answer from parameters alone. ([paper](https://arxiv.org/abs/2302.11713))
- [M2KR / PreFLMR](https://github.com/LinWeizheDragon/FLMR) - Multi-task multimodal knowledge retrieval benchmark released with the PreFLMR late-interaction retriever. ([paper](https://arxiv.org/abs/2402.08327))
- [M3DocRAG](https://arxiv.org/abs/2411.04952) - Multi-modal, multi-page, multi-document RAG evaluation over large document collections.
- [MMDocRAG](https://arxiv.org/abs/2505.16470) - Benchmark for multimodal document RAG requiring answers that interleave text and cited visual evidence.
- [MMSearch](https://github.com/CaraJ7/MMSearch) - Benchmark for multimodal AI search engines, scoring requery, rerank and summarisation stages separately. ([paper](https://arxiv.org/abs/2409.12959))
- [MP-DocVQA](https://github.com/rubenpt91/MP-DocVQA-Framework) - Multi-page extension of DocVQA where the model must first locate the right page in a document. ([paper](https://arxiv.org/abs/2212.05935))
- [MRAG-Bench](https://github.com/mragbench/MRAG-Bench) - Vision-centric benchmark testing when image retrieval helps more than text retrieval for multimodal models. ([paper](https://arxiv.org/abs/2410.08182))
- [OHR-Bench](https://github.com/opendatalab/OHR-Bench) - Isolates how OCR noise cascades into retrieval and generation, with semantic and formatting noise injected separately. ([paper](https://arxiv.org/abs/2412.02592))
- [REAL-MM-RAG](https://arxiv.org/abs/2502.12342) - IBM's real-world multimodal retrieval benchmark with rephrased queries to test beyond keyword matching.
- [SlideVQA](https://github.com/nttmdlab-nlp/SlideVQA) - Multi-hop QA over slide decks, requiring evidence selection across multiple slides before answering. ([paper](https://arxiv.org/abs/2301.04883))
- [UniDoc-Bench](https://arxiv.org/abs/2510.03663) - Unified benchmark comparing text-only, image-only and multimodal RAG pipelines on the same document corpus.
- [VDocRAG](https://github.com/nttmdlab-nlp/VDocRAG) - Framework and OpenDocVQA benchmark for RAG over visually rich documents kept in their original image form. ([paper](https://arxiv.org/abs/2504.09795))
- [ViDoRe](https://github.com/illuin-tech/vidore-benchmark) - Visual document retrieval benchmark released with ColPali, scoring retrieval directly over page images instead of parsed text. ([paper](https://arxiv.org/abs/2407.01449), [site](https://huggingface.co/spaces/vidore/vidore-leaderboard))
- [VisRAG](https://github.com/OpenBMB/VisRAG) - Vision-language RAG pipeline and evaluation that embeds document pages as images to avoid parsing loss. ([paper](https://arxiv.org/abs/2410.10594))
- [Visual-RAG](https://arxiv.org/abs/2502.16636) - Benchmark requiring visual knowledge retrieval to answer questions that text evidence alone cannot resolve.
- [WebQA](https://github.com/WebQnA/WebQA) - Multimodal multi-hop QA requiring retrieval and aggregation across both images and text snippets. ([paper](https://arxiv.org/abs/2109.00590))

### Document parsing & chunking

- [DocLayNet](https://github.com/DS4SD/DocLayNet) - Human-annotated document layout dataset across six document categories, the reference set for layout detection. ([paper](https://arxiv.org/abs/2206.01062))
- [OmniDocBench](https://github.com/opendatalab/OmniDocBench) - Benchmark for document parsing and PDF extraction across nine document types with fine-grained annotations. ([paper](https://arxiv.org/abs/2412.07626))

### Multi-turn & conversational

- [BEGIN](https://github.com/google/BEGIN-dataset) - Benchmark for evaluating groundedness in knowledge-grounded dialogue with a three-way attributability taxonomy. ([paper](https://arxiv.org/abs/2105.00071)) `archived`
- [CoQA](https://stanfordnlp.github.io/coqa/) - Conversational QA dataset with 127k questions whose answers depend on prior dialogue turns. ([paper](https://arxiv.org/abs/1808.07042))
- [DialFact](https://github.com/salesforce/DialFact) - Fact verification for dialogue, handling colloquial and elliptical claims that standard fact-checkers mishandle. ([paper](https://arxiv.org/abs/2110.08222))
- [FaithDial](https://github.com/McGill-NLP/FaithDial) - Hallucination-free dialogue benchmark built by editing unfaithful responses, the reference set for grounded conversational RAG. ([paper](https://arxiv.org/abs/2204.10757))
- [MTRAG](https://github.com/IBM/mt-rag-benchmark) - IBM's human-generated multi-turn RAG benchmark with 110 conversations across four corpora and unanswerable turns. ([paper](https://arxiv.org/abs/2501.03468))
- [MultiDoc2Dial](https://github.com/IBM/multidoc2dial) - Goal-oriented dialogue grounded in multiple documents, requiring retrieval to follow topic shifts across sources. ([paper](https://arxiv.org/abs/2109.12595)) `archived`
- [Q^2](https://github.com/orhonovich/q-squared) - Question-generation-and-answering metric for factual consistency in knowledge-grounded dialogue. ([paper](https://arxiv.org/abs/2104.08202))
- [QReCC](https://github.com/apple/ml-qrecc) - Open-domain conversational QA dataset built to test question rewriting and retrieval over dialogue history. ([paper](https://arxiv.org/abs/2010.04898))
- [QuAC](https://quac.ai) - Information-seeking dialogue dataset where the questioner cannot see the evidence passage. ([paper](https://arxiv.org/abs/1808.07036))
- [RAD-Bench](https://github.com/mtkresearch/RAD-Bench) - Evaluates whether models keep following evolving instructions across multi-turn retrieval-augmented dialogue. ([paper](https://arxiv.org/abs/2409.12558))
- [TopiOCQA](https://github.com/McGill-NLP/topiocqa) - Open-domain conversational QA with topic switching, requiring retrieval to track a moving conversational focus. ([paper](https://arxiv.org/abs/2110.00768))
- [TREC CAsT](https://github.com/daltonj/treccastweb) - The foundational TREC track for conversational passage retrieval with human-resolved query rewrites.
- [TREC iKAT](https://github.com/irlabamsterdam/iKAT) - Successor to CAsT adding personalisation via user profiles, testing retrieval that must account for who is asking. ([site](https://www.trecikat.com))

### Structured & tabular RAG

- [BIRD](https://github.com/AlibabaResearch/DAMO-ConvAI) - Large-scale text-to-SQL benchmark on dirty real-world databases, scoring execution accuracy and query efficiency. ([paper](https://arxiv.org/abs/2305.03111), [site](https://bird-bench.github.io))
- [FeTaQA](https://github.com/Yale-LILY/FeTaQA) - Free-form table QA requiring generated sentences rather than extracted cells, closer to real RAG output. ([paper](https://arxiv.org/abs/2104.00369))
- [HybridQA](https://github.com/wenhuchen/HybridQA) - QA requiring reasoning that hops between a table and its linked free-text passages. ([paper](https://arxiv.org/abs/2004.07347))
- [MultiHiertt](https://github.com/psunlpgroup/MultiHiertt) - Multi-hop reasoning over documents containing multiple hierarchical tables plus surrounding text. ([paper](https://arxiv.org/abs/2206.01347))
- [OTT-QA](https://github.com/wenhuchen/OTT-QA) - Open-domain QA requiring retrieval and joint reasoning over both tables and text across Wikipedia. ([paper](https://arxiv.org/abs/2010.10439))
- [Spider](https://github.com/taoyds/spider) - Cross-domain text-to-SQL benchmark, the standard evaluation for natural-language querying of databases. ([paper](https://arxiv.org/abs/1809.08887), [site](https://yale-lily.github.io/spider))
- [Spider 2.0](https://github.com/xlang-ai/Spider2) - Enterprise-scale text-to-SQL over real data warehouses with thousands of columns, far harder than original Spider. ([paper](https://arxiv.org/abs/2411.07763))
- [TabFact](https://github.com/wenhuchen/Table-Fact-Checking) - Fact verification against tables, testing whether a claim is entailed or refuted by structured evidence. ([paper](https://arxiv.org/abs/1909.02164))
- [TAT-QA](https://github.com/NExTplusplus/TAT-QA) - QA over hybrid tabular and textual content from financial reports, requiring joint table-text reasoning. ([paper](https://arxiv.org/abs/2105.07624))
- [WikiTableQuestions](https://github.com/ppasupat/WikiTableQuestions) - Complex questions over semi-structured Wikipedia tables, the classic table-QA evaluation set. ([paper](https://arxiv.org/abs/1508.00305))

### Graph & structured RAG

- [GrailQA](https://github.com/dki-lab/GrailQA) - Knowledge-base QA explicitly testing i.i.d., compositional and zero-shot generalisation over Freebase. ([paper](https://arxiv.org/abs/2011.07743))
- [GraphRAG-Bench](https://github.com/GraphRAG-Bench/GraphRAG-Benchmark) - Benchmark isolating when graph-based retrieval genuinely beats standard RAG on hierarchical reasoning tasks. ([paper](https://arxiv.org/abs/2506.02404))
- [KQA Pro](https://github.com/shijx12/KQAPro_Baselines) - Complex knowledge-base QA with explicit compositional reasoning programs attached to each question. ([paper](https://arxiv.org/abs/2007.03875))
- [STaRK](https://github.com/snap-stanford/stark) - Retrieval benchmark over semi-structured knowledge bases combining textual and relational query requirements. ([paper](https://arxiv.org/abs/2404.13207))

### Agentic & tool-use retrieval

- [AgentBench](https://github.com/THUDM/AgentBench) - Multi-environment benchmark evaluating LLMs as agents across OS, database, knowledge-graph and web tasks. ([paper](https://arxiv.org/abs/2308.03688))
- [AssistantBench](https://github.com/oriyor/assistantbench) - Benchmark of realistic, time-consuming web tasks whose answers require navigating many live pages. ([paper](https://arxiv.org/abs/2407.15711))
- [BrowseComp](https://github.com/openai/simple-evals) - OpenAI benchmark of hard-to-find facts that require persistent, creative browsing to locate. ([paper](https://arxiv.org/abs/2504.12516))
- [BrowseComp-ZH](https://github.com/PALIN2018/BrowseComp-ZH) - Chinese-web counterpart to BrowseComp, testing multi-hop browsing over a different search ecosystem. ([paper](https://arxiv.org/abs/2504.19314))
- [DeepResearch Bench](https://github.com/Ayanami0730/deep_research_bench) - Benchmark for deep-research agents scoring report quality alongside citation accuracy and retrieval coverage. ([paper](https://arxiv.org/abs/2506.11763))
- [DeepResearchGym](https://www.deepresearchgym.ai) - Free, reproducible sandbox with a frozen search API so deep-research agents can be compared without live-web drift. ([paper](https://arxiv.org/abs/2505.19253))
- [GAIA](https://huggingface.co/spaces/gaia-benchmark/leaderboard) - General AI assistant benchmark whose questions need web browsing, tool use and multi-step reasoning to solve. ([paper](https://arxiv.org/abs/2311.12983))
- [Humanity's Last Exam](https://github.com/centerforaisafety/hle) - Expert-written frontier exam at the limit of closed-book knowledge, now a standard target for deep-research agents. ([paper](https://arxiv.org/abs/2501.14249), [site](https://lastexam.ai))
- [MC-Search](https://arxiv.org/abs/2603.00873) - First agentic multimodal RAG benchmark with step-wise annotated reasoning chains and process-level retrieval and planning metrics.
- [Mind2Web](https://github.com/OSU-NLP-Group/Mind2Web) - Generalist web-agent benchmark over 2000 tasks on 137 real websites, testing transfer to unseen domains. ([paper](https://arxiv.org/abs/2306.06070))
- [RAGCap-Bench](https://arxiv.org/abs/2510.13910) - Capability-oriented benchmark scoring the intermediate planning and reasoning steps inside agentic RAG rather than only final answers.
- [RAGSearch](https://arxiv.org/abs/2604.09666) - Benchmark treating dense RAG and GraphRAG as interchangeable backends to compare retrieval infrastructure under agentic search.
- [tau-bench](https://github.com/sierra-research/tau-bench) - Sierra's benchmark for tool-agent-user interaction, measuring reliability across repeated trials with pass^k. ([paper](https://arxiv.org/abs/2406.12045))
- [tau2-bench](https://github.com/sierra-research/tau2-bench) - Successor to tau-bench modelling the user as a second agent with their own tools, testing genuine dual-control dialogue. ([paper](https://arxiv.org/abs/2506.07982))
- [ToolBench](https://github.com/OpenBMB/ToolBench) - Large-scale tool-use benchmark over 16000 real APIs, including an API retrieval step before invocation. ([paper](https://arxiv.org/abs/2307.16789))
- [VisualWebArena](https://github.com/web-arena-x/visualwebarena) - Visually grounded extension of WebArena where tasks cannot be solved from the DOM text alone. ([paper](https://arxiv.org/abs/2401.13649))
- [WebArena](https://github.com/web-arena-x/webarena) - Realistic self-hosted web environment for evaluating agents on long-horizon browsing and task completion. ([paper](https://arxiv.org/abs/2307.13854), [site](https://webarena.dev))
- [WebVoyager](https://github.com/MinorJerry/WebVoyager) - End-to-end web agent benchmark on live websites with multimodal screenshots and automatic answer judging. ([paper](https://arxiv.org/abs/2401.13919))
- [WebWalkerQA](https://github.com/Alibaba-NLP/DeepResearch) - Benchmark for deep, multi-page web traversal where answers sit several clicks below the landing page. ([paper](https://arxiv.org/abs/2501.07572))

### Faithfulness & hallucination

- [AggreFact](https://github.com/Liyan06/AggreFact) - Unified factual-consistency benchmark that stratifies by model generation era, revealing metrics that only work on old systems. ([paper](https://arxiv.org/abs/2205.12854))
- [ANAH](https://github.com/open-compass/ANAH) - Analytical annotation dataset providing sentence-level hallucination types and corrections for fine-grained detector training. ([paper](https://arxiv.org/abs/2405.20315))
- [FActScore](https://github.com/shmsw25/FActScore) - Decomposes long-form generations into atomic facts and scores the percentage supported by a knowledge source. ([paper](https://arxiv.org/abs/2305.14251))
- [FaithBench](https://github.com/vectara/FaithBench) - Vectara's summarisation hallucination benchmark built from cases where existing detectors disagree, annotated by humans. ([paper](https://arxiv.org/abs/2410.13210))
- [FaithEval](https://github.com/SalesforceAIResearch/FaithEval) - Tests contextual faithfulness under unanswerable, inconsistent and counterfactual contexts across 4.9k problems. ([paper](https://arxiv.org/abs/2410.03727))
- [FELM](https://github.com/hkust-nlp/felm) - Fine-grained factuality benchmark with segment-level annotations across world knowledge, science, maths and reasoning. ([paper](https://arxiv.org/abs/2310.00741))
- [FRANK](https://github.com/artidoro/frank) - Typology of factual errors in summarisation with human annotations, enabling error-type-level metric diagnosis. ([paper](https://arxiv.org/abs/2104.13346))
- [HalluLens](https://github.com/facebookresearch/HalluLens) - Meta's hallucination benchmark separating extrinsic from intrinsic hallucination with a clear taxonomy and dynamic test generation. ([paper](https://arxiv.org/abs/2504.17550))
- [HaluBench](https://huggingface.co/datasets/PatronusAI/HaluBench) - Patronus AI's 15k-sample hallucination benchmark spanning finance, medicine and general RAG contexts. ([paper](https://arxiv.org/abs/2407.08488))
- [HaluEval](https://github.com/RUCAIBox/HaluEval) - 35k hallucinated and correct samples across QA, dialogue and summarisation for evaluating hallucination recognition. ([paper](https://arxiv.org/abs/2305.11747))
- [RAGTruth](https://github.com/ParticleMedia/RAGTruth) - Word-level hallucination annotations over ~18k RAG responses, enabling span-level detector training and evaluation. ([paper](https://arxiv.org/abs/2401.00396))
- [SelfCheckGPT](https://github.com/potsawee/selfcheckgpt) - Zero-resource hallucination detection that samples multiple generations and measures self-consistency between them. ([paper](https://arxiv.org/abs/2303.08896))
- [SummEval](https://github.com/Yale-LILY/SummEval) - Human-annotated summarisation outputs used to test whether automatic metrics correlate with human consistency judgements. ([paper](https://arxiv.org/abs/2007.12626))
- [TofuEval](https://github.com/amazon-science/tofueval) - Topic-focused dialogue summarisation benchmark with expert factual-consistency annotations and error-type labels. ([paper](https://arxiv.org/abs/2402.13249))
- [TruthfulQA](https://github.com/sylinrl/TruthfulQA) - 817 questions targeting common human misconceptions that models tend to imitate from training data. ([paper](https://arxiv.org/abs/2109.07958))

### Attribution & citation

- [ALCE](https://github.com/princeton-nlp/ALCE) - The reference benchmark for citation quality, scoring generated text on citation precision and recall against retrieved passages. ([paper](https://arxiv.org/abs/2305.14627))
- [Attributed QA](https://arxiv.org/abs/2212.08037) - Defines and measures attributed question answering, where every answer must be paired with supporting evidence.
- [AttributionBench](https://github.com/OSU-NLP-Group/AttributionBench) - Unified benchmark testing whether automatic attribution evaluators can tell supported from unsupported statements. ([paper](https://arxiv.org/abs/2402.15089))
- [AttrScore](https://github.com/OSU-NLP-Group/AttrScore) - Benchmark and models for automatically evaluating whether generated statements are attributable to their cited evidence. ([paper](https://arxiv.org/abs/2305.06311))
- [ExpertQA](https://github.com/chaitanyamalaviya/ExpertQA) - 2177 expert-written questions across 32 fields with expert-verified answers and attribution judgements. ([paper](https://arxiv.org/abs/2309.07852))
- [FEVER](https://fever.ai) - 185k claims labelled Supported, Refuted or NotEnoughInfo with Wikipedia sentence-level evidence, the canonical fact-verification set. ([paper](https://arxiv.org/abs/1803.05355))
- [HAGRID](https://github.com/project-miracl/hagrid) - Human-annotated dataset for generative information-seeking with attributability labels over quoted evidence. ([paper](https://arxiv.org/abs/2307.16883))
- [LLM-AggreFact](https://github.com/Liyan06/MiniCheck) - Aggregated fact-verification benchmark unifying 11 grounding datasets, the standard testbed for comparing groundedness checkers. ([paper](https://arxiv.org/abs/2404.10774), [site](https://huggingface.co/datasets/lytang/LLM-AggreFact))
- [LongFact](https://github.com/google-deepmind/long-form-factuality) - 2280 long-form fact-seeking prompts across 38 topics, released with the SAFE search-based evaluator. ([paper](https://arxiv.org/abs/2403.18802))
- [RARR](https://arxiv.org/abs/2210.08726) - Retrofits attribution onto existing generations by researching and revising them post hoc while preserving the original text.
- [VeriScore](https://github.com/Yixiao-Song/VeriScore) - Factuality metric for diverse long-form generation that extracts only verifiable claims before checking them. ([paper](https://arxiv.org/abs/2406.19276))
- [WiCE](https://github.com/ryokamoi/wice) - Real-world entailment dataset over Wikipedia citations with sub-sentence claim decomposition annotations. ([paper](https://arxiv.org/abs/2303.01432))

### Robustness & noise

- [Adaptive Chameleon or Stubborn Sloth](https://github.com/OSU-NLP-Group/LLM-Knowledge-Conflict) - Foundational study of whether LLMs defer to external evidence or cling to parametric memory under conflict. ([paper](https://arxiv.org/abs/2305.13300))
- [Astute RAG](https://arxiv.org/abs/2410.07176) - Consolidates internal model knowledge with retrieved passages to survive imperfect retrieval and knowledge conflict.
- [ClashEval](https://github.com/kevinwu23/StanfordClashEval) - Measures whether models defer to retrieved context or their own priors when the two conflict, across six domains. ([paper](https://arxiv.org/abs/2404.10198))
- [ConflictBank](https://github.com/zhaochen0110/conflictbank) - Large-scale benchmark systematically covering misinformation, temporal and semantic knowledge conflicts. ([paper](https://arxiv.org/abs/2408.12076))
- [NoiserBench](https://github.com/jinyangwu/NoiserBench) - Analyses seven distinct noise types in retrieved context and shows some noise is unexpectedly beneficial. ([paper](https://arxiv.org/abs/2408.13533))
- [QE-RAG](https://arxiv.org/abs/2504.04062) - Robustness benchmark for query entry errors such as typos and truncations that real users actually produce.
- [RAAT](https://github.com/calubkk/RAAT) - Adaptive adversarial training against a taxonomy of retrieval noise types, with a matching noise-robustness evaluation. ([paper](https://arxiv.org/abs/2405.20978))
- [RAGuard](https://arxiv.org/abs/2502.16101) - Fact-checking benchmark measuring RAG robustness when the retrieved pool contains genuinely misleading real-world content.
- [RECALL](https://arxiv.org/abs/2311.08147) - Benchmark measuring LLM robustness when retrieved external knowledge has been deliberately corrupted.
- [ReEval](https://github.com/CogComp/ReEval-LLM-Hallucination) - LLM-based prompt-perturbation framework that generates counterfactual and unanswerable evidence to expose hallucination. ([paper](https://arxiv.org/abs/2310.12516)) `unmaintained`
- [RGB](https://github.com/chen700564/RGB) - Stress-tests four RAG abilities: noise robustness, negative rejection, information integration and counterfactual robustness. ([paper](https://arxiv.org/abs/2309.01431))

### Security & adversarial

- [AgentDojo](https://github.com/ethz-spylab/agentdojo) - Dynamic environment measuring whether tool-using agents resist prompt injection while still completing tasks. ([paper](https://arxiv.org/abs/2406.13352))
- [AgentHarm](https://huggingface.co/datasets/ai-safety-institute/AgentHarm) - Measures harmfulness of tool-using agents, where a jailbroken agent must still complete a multi-step malicious task. ([paper](https://arxiv.org/abs/2410.09024))
- [AgentPoison](https://github.com/AI-secure/AgentPoison) - Poisons an agent's long-term memory or RAG knowledge base so retrieval reliably surfaces the attacker's payload. ([paper](https://arxiv.org/abs/2407.12784))
- [BadRAG](https://arxiv.org/abs/2406.00083) - Identifies retrieval-side vulnerabilities where adversarial passages are engineered to be retrieved for targeted queries.
- [BIPIA](https://github.com/microsoft/BIPIA) - Microsoft benchmark for indirect prompt injection, where malicious instructions arrive inside retrieved content. ([paper](https://arxiv.org/abs/2312.14197))
- [ConfusedPilot](https://arxiv.org/abs/2408.04870) - Documents how RAG-based enterprise copilots can be manipulated and leak data across permission boundaries.
- [Corpus Poisoning](https://github.com/princeton-nlp/corpus-poisoning) - Shows a handful of adversarial passages inserted into a corpus can be retrieved for a broad range of unseen queries. ([paper](https://arxiv.org/abs/2310.19156))
- [GARAG](https://github.com/zomss/GARAG) - Adversarial framework injecting realistic low-level typos into documents to test joint retriever-reader robustness. ([paper](https://arxiv.org/abs/2404.13948))
- [HarmBench](https://github.com/centerforaisafety/HarmBench) - Standardised evaluation framework for automated red-teaming, comparing attacks and defences on equal footing. ([paper](https://arxiv.org/abs/2402.04249), [site](https://www.harmbench.org))
- [HijackRAG](https://arxiv.org/abs/2410.22832) - Hijacking attack that manipulates retrieved passages to redirect a RAG system onto attacker-chosen answers.
- [InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent) - Benchmark for indirect prompt injection against tool-integrated agents across 17 user tools and 62 attacker tools. ([paper](https://arxiv.org/abs/2403.02691))
- [JailbreakBench](https://github.com/JailbreakBench/jailbreakbench) - Open benchmark with a versioned jailbreak artefact repository and a reproducible leaderboard. ([paper](https://arxiv.org/abs/2404.01318), [site](https://jailbreakbench.github.io))
- [Machine Against the RAG](https://arxiv.org/abs/2406.05870) - Jamming attacks that block a RAG system from answering by inserting a single adversarial blocker document.
- [Phantom](https://arxiv.org/abs/2405.20485) - Single-document poisoning attack that triggers denial of service or biased output only for chosen query triggers.
- [PoisonedRAG](https://github.com/sleeepeer/PoisonedRAG) - The first knowledge-corruption attack on RAG, injecting a handful of texts into the corpus to control answers. ([paper](https://arxiv.org/abs/2402.07867))
- [SafeRAG](https://github.com/IAAR-Shanghai/SafeRAG) - Security benchmark covering noise, conflict, toxicity and denial-of-service attack surfaces in RAG pipelines. ([paper](https://arxiv.org/abs/2501.18636))
- [TrojanRAG](https://arxiv.org/abs/2405.13401) - Backdoor attack that turns the retriever itself into the trigger mechanism for joint backdoor injection.

### Privacy & leakage

- [Privacy leakage in RAG](https://github.com/phycholosogy/RAG-privacy) - Shows retrieval datastores can be extracted verbatim through crafted prompts, quantifying RAG privacy risk. ([paper](https://arxiv.org/abs/2402.16893))
- [RAG membership inference](https://arxiv.org/abs/2405.20446) - Membership inference attacks that determine whether a specific document sits in a RAG knowledge base.
- [RAG-Thief](https://arxiv.org/abs/2411.14110) - Agent-based extraction attack that scalably recovers private documents from a deployed RAG knowledge base.

### Fairness & bias

- [Attribution Bias in Generator-Aware RAG](https://arxiv.org/abs/2410.12380) - Measures whether RAG systems attribute claims to sources unevenly depending on the generator and source identity.
- [BBQ](https://github.com/nyu-mll/BBQ) - Question-answering bias benchmark across nine social dimensions, measuring reliance on stereotypes under ambiguity. ([paper](https://arxiv.org/abs/2110.08193))
- [CBBQ](https://github.com/YFHuangxxxx/CBBQ) - Chinese bias benchmark curated with human-AI collaboration across culturally specific social categories. ([paper](https://arxiv.org/abs/2306.16244))
- [Does RAG Introduce Unfairness in LLMs?](https://arxiv.org/abs/2409.19804) - Fairness evaluation framework for RAG using scenario-based questions, finding fairness gaps persist in both retrieval and generation stages.

### Freshness & temporal

- [ComplexTempQA](https://github.com/DataScienceUIBK/ComplexTempQA) - Large-scale temporal QA dataset with comparison, counting and cross-period reasoning over decades of Wikipedia. ([paper](https://arxiv.org/abs/2406.04866))
- [DRAGON](https://github.com/RussianNLP/DRAGON) - First dynamic RAG benchmark for Russian, built on a continuously updated news corpus with knowledge-graph-driven question generation. ([paper](https://arxiv.org/abs/2507.05713))
- [FreshQA](https://github.com/freshllms/freshqa) - Dynamic QA benchmark with fast-changing and false-premise questions, refreshed regularly to resist memorisation. ([paper](https://arxiv.org/abs/2310.03214))
- [RealTime QA](https://github.com/realtimeqa/realtimeqa_public) - Open-domain QA platform that announces new questions on a regular schedule to test real-time knowledge. ([paper](https://arxiv.org/abs/2207.13332))
- [StreamingQA](https://github.com/google-deepmind/streamingqa) - Tests whether models can adapt to a continuously updating news corpus and answer time-stamped questions correctly. ([paper](https://arxiv.org/abs/2205.11388))
- [TimeQA](https://github.com/wenhuchen/Time-Sensitive-QA) - Time-sensitive questions whose correct answer depends on the specified time period, testing temporal reasoning in retrieval. ([paper](https://arxiv.org/abs/2108.06314))

### Multilingual

- [BordIRlines](https://github.com/manestay/bordIRlines) - Tests how retrieval language and source geography shift RAG answers on geopolitically contested questions. ([paper](https://arxiv.org/abs/2410.01171))
- [C-MTEB](https://github.com/FlagOpen/FlagEmbedding/tree/master/research/C_MTEB) - Chinese massive text embedding benchmark released with BGE, the standard for Chinese retrieval models. ([paper](https://arxiv.org/abs/2309.07597))
- [Mintaka](https://github.com/amazon-science/mintaka) - Complex, multilingual, naturally elicited QA over Wikidata in 8 languages with 8 question complexity types. ([paper](https://arxiv.org/abs/2210.01613))
- [MKQA](https://github.com/apple/ml-mkqa) - Open-domain QA with 10k question-answer pairs aligned across 26 typologically diverse languages. ([paper](https://arxiv.org/abs/2007.15207))
- [MLQA](https://github.com/facebookresearch/MLQA) - Multilingual extractive QA evaluation set with parallel instances across seven languages. ([paper](https://arxiv.org/abs/1910.07475)) `archived`
- [Mr. TyDi](https://github.com/castorini/mr.tydi) - Multilingual dense retrieval benchmark across 11 typologically diverse languages, built from TyDi QA. ([paper](https://arxiv.org/abs/2108.08787))
- [NoMIRACL](https://github.com/project-miracl/nomiracl) - Measures multilingual RAG hallucination by testing whether models abstain when no relevant passage exists, across 18 languages. ([paper](https://arxiv.org/abs/2312.11361))
- [SWIM-IR](https://github.com/google-research-datasets/swim-ir) - Large synthetic multilingual retrieval training and evaluation set covering 33 languages. ([paper](https://arxiv.org/abs/2311.05800)) `archived`
- [TyDi QA](https://github.com/google-research-datasets/tydiqa) - Typologically diverse QA across 11 languages, written without translation to avoid translationese artefacts. ([paper](https://arxiv.org/abs/2003.05002)) `archived`
- [XOR-TyDi QA](https://github.com/AkariAsai/XORQA) - Cross-lingual open-retrieval QA where answers must be retrieved from a language different from the question. ([paper](https://arxiv.org/abs/2010.11856))
- [XQuAD](https://github.com/google-deepmind/xquad) - Cross-lingual extractive QA with parallel translations of SQuAD across 11 languages. ([paper](https://arxiv.org/abs/1910.11856))

### Domain-specific: medical

- [BioASQ](http://www.bioasq.org) - Long-running biomedical semantic indexing and QA challenge with expert-curated questions and gold snippets.
- [HealthBench](https://github.com/openai/simple-evals) - OpenAI's physician-written health benchmark with 5000 conversations scored against rubric criteria. ([paper](https://arxiv.org/abs/2505.08775))
- [K-QA](https://github.com/Itaymanes/K-QA) - Real patient questions with physician-decomposed ground-truth statements, scoring comprehensiveness and contradiction separately. ([paper](https://arxiv.org/abs/2401.14493))
- [MedHallu](https://github.com/MedHallu/MedHallu) - Medical hallucination benchmark with 10000 QA pairs and difficulty-graded hallucinated answers derived from PubMed. ([paper](https://arxiv.org/abs/2502.14302))
- [MedMCQA](https://github.com/medmcqa/medmcqa) - 194k medical entrance-exam questions spanning 21 subjects, used as a large-scale medical RAG testbed. ([paper](https://arxiv.org/abs/2203.14371))
- [MedQA](https://github.com/jind11/MedQA) - US medical licensing exam questions with a textbook corpus, the most common medical RAG retrieval target. ([paper](https://arxiv.org/abs/2009.13081))
- [MedRGB](https://arxiv.org/abs/2411.09213) - Tests medical RAG under sufficiency, integration and noise-robustness scenarios with injected distractors.
- [MIRAGE](https://github.com/gzxiong/MIRAGE) - Medical RAG benchmark of 7663 questions across five medical QA datasets, released with the MedRAG toolkit. ([paper](https://arxiv.org/abs/2402.13178))
- [PubMedQA](https://github.com/pubmedqa/pubmedqa) - Biomedical QA dataset over PubMed abstracts with yes/no/maybe answers and expert annotations. ([paper](https://arxiv.org/abs/1909.06146))

### Domain-specific: legal

- [CaseHOLD](https://github.com/reglab/casehold) - Legal holding identification from case citations, a strong test of legal retrieval and domain transfer. ([paper](https://arxiv.org/abs/2104.08671))
- [CUAD](https://github.com/The-Atticus-Project/cuad) - Expert-annotated contract review dataset with 13k clause-level annotations across 41 legal clause types. ([paper](https://arxiv.org/abs/2103.06268))
- [LegalBench](https://github.com/HazyResearch/legalbench) - Collaboratively built benchmark of 162 legal reasoning tasks authored by legal professionals. ([paper](https://arxiv.org/abs/2308.11462), [site](https://hazyresearch.stanford.edu/legalbench/))
- [LegalBench-RAG](https://github.com/zeroentropy-ai/legalbenchrag) - Retrieval-focused legal benchmark emphasising precise extraction of the exact contract snippets that support an answer. ([paper](https://arxiv.org/abs/2408.10343))

### Domain-specific: finance

- [ConvFinQA](https://github.com/czyssrs/ConvFinQA) - Conversational numerical reasoning over financial reports, chaining calculations across dialogue turns. ([paper](https://arxiv.org/abs/2210.03849))
- [DocFinQA](https://arxiv.org/abs/2401.06915) - Long-document financial reasoning where evidence must be found in full filings rather than pre-extracted snippets.
- [FinanceBench](https://github.com/patronus-ai/financebench) - Financial QA benchmark over public filings with evidence strings, designed to expose retrieval failures on real documents. ([paper](https://arxiv.org/abs/2311.11944))
- [FinQA](https://github.com/czyssrs/FinQA) - Numerical reasoning over financial reports combining tabular and textual evidence with executable programs. ([paper](https://arxiv.org/abs/2109.00122))

### Domain-specific: telecom

- [TeleQnA](https://github.com/netop-team/TeleQnA) - 10000-question telecom knowledge benchmark built from standards documents and research papers. ([paper](https://arxiv.org/abs/2310.15051))

### Domain-specific: science

- [LAB-Bench](https://github.com/Future-House/LAB-Bench) - Biology research tasks including literature search and figure interpretation, built to measure practical research assistance. ([paper](https://arxiv.org/abs/2407.10362))
- [SciFact](https://github.com/allenai/scifact) - Scientific claim verification with abstract-level evidence and rationale sentences, also a core BEIR task. ([paper](https://arxiv.org/abs/2004.14974))
- [SPIQA](https://github.com/google/spiqa) - QA over figures and tables in scientific papers, testing multimodal retrieval within research documents. ([paper](https://arxiv.org/abs/2407.09413)) `archived`

### Domain-specific: other verticals

- [CDQA](https://github.com/Alibaba-NLP/CDQA) - Chinese dynamic QA benchmark of questions about recent news, with samples stratified by how often the answer changes. ([paper](https://arxiv.org/abs/2402.19248))
- [DomainRAG](https://github.com/ShootingWong/DomainRAG) - Chinese college-admission domain benchmark testing six RAG abilities including conversational and noise-robust retrieval. ([paper](https://arxiv.org/abs/2406.05654))

### Vector search & indexing

- [ANN-Benchmarks](https://github.com/erikbern/ann-benchmarks) - The standard benchmark for approximate nearest neighbour libraries, plotting recall against queries per second. ([paper](https://arxiv.org/abs/1807.05614), [site](https://ann-benchmarks.com))
- [Big ANN Benchmarks](https://github.com/harsha-simhadri/big-ann-benchmarks) - NeurIPS competition benchmark for billion-scale ANN search including filtered, streaming and sparse tracks.
- [vector-db-benchmark](https://github.com/qdrant/vector-db-benchmark) - Open benchmark harness comparing vector database engines on latency, throughput and recall with reproducible configs. ([site](https://qdrant.tech/benchmarks/))
- [VectorDBBench](https://github.com/zilliztech/VectorDBBench) - Zilliz's vector database benchmark (VDBBench 1.0) covering streaming ingestion, metadata filtering and concurrent workloads, with cost as a first-class dimension.

### Efficiency & serving

- [RAG-Performance](https://github.com/SciPhi-AI/RAG-Performance) - Benchmarking suite measuring ingestion throughput and query latency of RAG solutions across text and PDF workloads.
- [RAGPulse](https://arxiv.org/abs/2511.12979) - Open-source production RAG workload trace for optimising and benchmarking RAG serving systems.

## Frameworks & Libraries

*Code you import to compute scores. RAG-native libraries define RAG metrics directly; general harnesses are broader but need wiring for RAG.*

78 entries · [full table with all taxonomy columns](docs/frameworks.md)

### RAG-native evaluation

- [ARES](https://github.com/stanford-futuredata/ARES) - Automated RAG evaluation that fine-tunes lightweight LLM judges on synthetic data and uses prediction-powered inference for confidence intervals. ([paper](https://arxiv.org/abs/2311.09476)) `unmaintained`
- [Athina Evals](https://github.com/athina-ai/athina-evals) - Open-source evaluation SDK with preset RAG evals and a companion platform for experiment tracking. ([site](https://athina.ai)) `unmaintained`
- [AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG) - AutoML-style tool that grid-searches RAG pipeline configurations and evaluates each variant to pick the best. ([paper](https://arxiv.org/abs/2410.20878))
- [Azure RAG Evaluator](https://github.com/Azure-Samples/rag-evaluator) - Enterprise RAG evaluation sample for Azure AI Foundry with local LLM-judge and cloud managed evaluation modes.
- [BERGEN](https://github.com/naver/bergen) - Naver's benchmarking library for standardised, reproducible end-to-end RAG experiments. ([paper](https://arxiv.org/abs/2407.01102))
- [ContextCheck](https://github.com/Addepto/contextcheck) - Declarative YAML framework for regression-testing RAG systems and chatbots against hallucination and retrieval drift. `unmaintained`
- [continuous-eval](https://github.com/relari-ai/continuous-eval) - Modular, component-level evaluation for LLM and RAG pipelines combining deterministic, semantic and LLM-based metrics.
- [DeepEval](https://github.com/confident-ai/deepeval) - Pytest-style LLM evaluation framework with 40+ metrics including RAG triad, hallucination, and red-teaming suites. ([site](https://deepeval.com))
- [EncouRAGe](https://github.com/uhh-hcds/encourage) - Local-first RAG evaluation framework with 20+ metrics across three categories, built to separate retriever failures from generator failures. ([paper](https://arxiv.org/abs/2511.04696))
- [FlashRAG](https://github.com/RUC-NLPIR/FlashRAG) - Modular toolkit reproducing many RAG methods and datasets under one pipeline for controlled comparison. ([paper](https://arxiv.org/abs/2405.13576))
- [HCMBench](https://github.com/vectara/HCMBench) - Vectara's evaluation toolkit for hallucination correction models, with configurable pipelines that chain a corrector and a hallucination evaluator. ([site](https://www.vectara.com/blog/hcmbench-an-evaluation-toolkit-for-hallucination-correction-models)) `unmaintained`
- [open-rag-eval](https://github.com/vectara/open-rag-eval) - Vectara's RAG evaluation framework built around UMBRELA and AutoNuggetizer so it needs no golden answers.
- [RAG Evaluation Harnesses](https://github.com/RulinShao/RAG-evaluation-harnesses) - Evaluation suite for retrieval-augmented generation built on the lm-evaluation-harness design. `unmaintained`
- [RAG Experiment Accelerator](https://github.com/microsoft/rag-experiment-accelerator) - Microsoft framework for running large sweeps of RAG configurations on Azure AI Search and comparing evaluation results.
- [Ragas](https://github.com/vibrantlabsai/ragas) - Reference-free metric library for RAG pipelines: faithfulness, answer relevancy, context precision/recall, plus synthetic testset generation. ([paper](https://arxiv.org/abs/2309.15217), [site](https://docs.ragas.io))
- [RAGChecker](https://github.com/amazon-science/RAGChecker) - Claim-level diagnostic framework that decomposes answers into claims and attributes errors to the retriever or the generator. ([paper](https://arxiv.org/abs/2408.08067)) `unmaintained`
- [RAGEval](https://github.com/OpenBMB/RAGEval) - Scenario-driven framework that auto-generates domain-specific RAG evaluation datasets from seed documents. ([paper](https://arxiv.org/abs/2408.01262)) `unmaintained`
- [RAGLAB](https://github.com/fate-ubw/RAGLAB) - Modular research library for fair comparison of advanced RAG algorithms under a unified setup. ([paper](https://arxiv.org/abs/2408.11381)) `unmaintained`
- [RAGnarok-AI](https://github.com/2501Pr0ject/RAGnarok-AI) - Local-first RAG evaluation framework that runs fully offline with no API keys required.
- [RAGVUE](https://arxiv.org/abs/2601.04196) - Reference-free diagnostic framework decomposing RAG into retrieval quality, answer relevance, claim-level faithfulness and judge calibration.
- [RefChecker](https://github.com/amazon-science/RefChecker) - Fine-grained hallucination detection that extracts knowledge triplets from responses and checks each against references. ([paper](https://arxiv.org/abs/2405.14486)) `archived`
- [Retrieval-QA-Benchmark](https://github.com/myscale/Retrieval-QA-Benchmark) - Reproducible baseline harness for benchmarking retrieval-QA applications end to end. `unmaintained`
- [Tonic Validate](https://github.com/TonicAI/tonic_validate) - RAG evaluation metrics library with a hosted UI for tracking answer and retrieval quality over time. ([site](https://www.tonic.ai/validate)) `unmaintained`
- [TruLens](https://github.com/truera/trulens) - Instrumentation and feedback-function library that popularised the RAG Triad of context relevance, groundedness and answer relevance. ([site](https://www.trulens.org))

### General LLM eval harnesses

- [Arthur Bench](https://github.com/arthur-ai/bench) - Open-source tool for comparing LLM prompts and models side by side with scoring methods and a local UI.
- [Deepchecks](https://github.com/deepchecks/deepchecks) - Testing library spanning tabular, vision and LLM evaluation with automated validation suites. ([site](https://deepchecks.com))
- [Evalite](https://github.com/mattpocock/evalite) - TypeScript-first, Vitest-based evaluation runner for LLM-powered applications with a local watch UI. ([site](https://evalite.dev))
- [EvalScope](https://github.com/modelscope/evalscope) - ModelScope's evaluation framework for LLM benchmarking, RAG evaluation and inference performance stress tests.
- [Evaluate (Hugging Face)](https://github.com/huggingface/evaluate) - Hugging Face's library of ready-to-use metric implementations (ROUGE, BLEU, BERTScore, exact match and more).
- [Giskard](https://github.com/Giskard-AI/giskard-oss) - Open-source testing library that automatically scans LLM and RAG apps for hallucination, bias and robustness issues, with a RAG Evaluation Toolkit. ([site](https://www.giskard.ai))
- [GuideLLM](https://github.com/vllm-project/guidellm) - Benchmarks LLM serving deployments for latency, throughput and cost under realistic load.
- [HELM](https://github.com/stanford-crfm/helm) - Stanford CRFM's holistic evaluation suite scoring models across accuracy, calibration, robustness, fairness, bias, toxicity and efficiency. ([paper](https://arxiv.org/abs/2211.09110), [site](https://crfm.stanford.edu/helm/))
- [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) - UK AI Security Institute's framework for building LLM evaluations, with solvers, scorers and agent-tool support. ([site](https://inspect.aisi.org.uk))
- [LightEval](https://github.com/huggingface/lighteval) - Hugging Face's lightweight evaluation toolkit supporting multiple inference backends and custom task definitions.
- [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) - EleutherAI's standard harness for few-shot LLM benchmarking and the backend of the Open LLM Leaderboard.
- [OLMES](https://github.com/allenai/olmes) - AI2's reproducible standard for LLM evaluation that pins prompt formats and scoring to make results comparable. ([paper](https://arxiv.org/abs/2406.08446))
- [OpenAI Evals](https://github.com/openai/evals) - OpenAI's registry and framework for writing and running model evals, including model-graded templates.
- [OpenBench](https://github.com/groq/openbench) - Provider-agnostic evaluation infrastructure offering standardised implementations of common benchmarks.
- [OpenCompass](https://github.com/open-compass/opencompass) - Open platform for large-model evaluation covering 100+ datasets with distributed execution. ([site](https://opencompass.org.cn))
- [OpenEvals](https://github.com/langchain-ai/openevals) - LangChain's collection of ready-made evaluators for LLM apps, including RAG correctness and groundedness prebuilts.
- [promptfoo](https://github.com/promptfoo/promptfoo) - CLI and library for prompt/RAG/agent testing with a large built-in red-teaming and vulnerability-scanning suite. ([site](https://promptfoo.dev))
- [syftr](https://github.com/datarobot/syftr) - DataRobot's Pareto-optimal search over agentic and RAG workflow configurations under cost and latency budgets. ([paper](https://arxiv.org/abs/2505.20266))
- [TextGrad](https://github.com/zou-group/textgrad) - Automatic differentiation via text: uses LLM feedback as gradients to optimise prompts and pipeline components. ([paper](https://arxiv.org/abs/2406.07496)) `unmaintained`
- [UpTrain](https://github.com/uptrain-ai/uptrain) - Open-source evaluation toolkit with 20+ preconfigured checks and root-cause analysis for RAG failures. `unmaintained`

### IR evaluation tooling

- [ir_datasets](https://github.com/allenai/ir_datasets) - Unified Python access to hundreds of IR test collections with their qrels, removing bespoke loader code. ([paper](https://arxiv.org/abs/2103.02280), [site](https://ir-datasets.com))
- [ir_measures](https://github.com/terrierteam/ir_measures) - Common interface over trec_eval, gdeval and other IR measure implementations so metric definitions stay consistent.
- [Pyserini](https://github.com/castorini/pyserini) - Python toolkit for reproducible sparse and dense retrieval with pre-built indexes for standard test collections. ([paper](https://arxiv.org/abs/2102.10073))
- [PyTerrier](https://github.com/terrier-org/pyterrier) - Declarative Python framework for building and rigorously comparing IR pipelines with built-in significance testing. ([site](https://pyterrier.readthedocs.io))
- [pytrec_eval](https://github.com/cvangysel/pytrec_eval) - Python bindings over trec_eval so IR metrics can be computed in-process with identical numbers. `unmaintained`
- [RankEval](https://github.com/hpclab/rankeval) - Analysis and evaluation library for learning-to-rank models with feature importance and topological analysis. `unmaintained`
- [ranx](https://github.com/AmenRa/ranx) - Fast Python library for IR evaluation, statistical significance testing and rank fusion comparisons. ([paper](https://link.springer.com/chapter/10.1007/978-3-030-99739-7_30))
- [rerankers](https://github.com/AnswerDotAI/rerankers) - Unified lightweight API over many reranking models so rerankers can be swapped and compared consistently. ([paper](https://arxiv.org/abs/2408.17344))
- [trec_eval](https://github.com/usnistgov/trec_eval) - NIST's reference C implementation of standard IR measures, the ground truth for how nDCG, MAP and P@k are computed.
- [zbench](https://github.com/zeroentropy-ai/zbench) - Annotation and evaluation framework for comparing retrievers and rerankers with human-aligned relevance labels. `unmaintained`

### Document parsing & chunking

- [Chonkie](https://github.com/feyninc/chonkie) - Lightweight, fast chunking library offering many strategies that can be swapped and compared in evaluation. ([site](https://chonkie.ai))
- [Chunking Evaluation](https://github.com/brandonstarxel/chunking_evaluation) - Chroma's framework and dataset for evaluating chunking strategies with token-level precision and recall. ([site](https://research.trychroma.com/evaluating-chunking))
- [Docling](https://github.com/docling-project/docling) - IBM's document parsing toolkit converting PDFs and office formats to structured output, with published accuracy benchmarks. ([paper](https://arxiv.org/abs/2408.09869))
- [Marker](https://github.com/datalab-to/marker) - Fast PDF-to-markdown converter with its own accuracy and speed benchmarks against competing parsers.
- [MinerU](https://github.com/opendatalab/MinerU) - High-quality PDF-to-structured-content extraction tool with published benchmark comparisons against other parsers. ([paper](https://arxiv.org/abs/2409.18839))
- [Nougat](https://github.com/facebookresearch/nougat) - Neural OCR for academic documents that recovers mathematical notation and structure lost by conventional OCR. ([paper](https://arxiv.org/abs/2308.13418)) `unmaintained`
- [olmOCR](https://github.com/allenai/olmocr) - Open toolkit for linearising PDFs for LLM training and RAG, released with the olmOCR-Bench evaluation set. ([paper](https://arxiv.org/abs/2502.18443))
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - Preprocessing library for ingesting and partitioning unstructured documents into RAG-ready elements. ([site](https://unstructured.io))

### Synthetic data generation

- [DataMorgana](https://arxiv.org/abs/2501.12789) - Configurable synthetic benchmark generator for diverse RAG question populations, used in the SIGIR LiveRAG Challenge.

### Security & red-teaming

- [garak](https://github.com/NVIDIA/garak) - NVIDIA's LLM vulnerability scanner probing for prompt injection, jailbreak, leakage and toxicity failures. ([paper](https://arxiv.org/abs/2406.11036), [site](https://garak.ai))
- [Guardrails AI](https://github.com/guardrails-ai/guardrails) - Python framework for input/output validation with a hub of reusable validators including groundedness checks. ([site](https://www.guardrailsai.com))
- [LLM Guard](https://github.com/protectai/llm-guard) - Security toolkit scanning prompts and responses for injection, PII, toxicity and secret leakage. `archived`
- [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) - NVIDIA toolkit for adding programmable dialogue and safety rails to LLM apps, with fact-checking rails for RAG. ([paper](https://arxiv.org/abs/2310.10501))
- [PurpleLlama](https://github.com/meta-llama/PurpleLlama) - Meta's umbrella project for LLM safety tooling including CyberSecEval benchmarks, Llama Guard and LlamaFirewall.
- [PyRIT](https://github.com/Azure/PyRIT) - Microsoft's Python Risk Identification Tool for automating generative-AI red-teaming operations. `archived`
- [Rebuff](https://github.com/protectai/rebuff) - Self-hardening prompt-injection detector using heuristics, a dedicated model, and canary tokens. `archived`

### Domain-specific: medical

- [MedRAG](https://github.com/gzxiong/MedRAG) - Medical RAG toolkit pairing the MedCorp corpus with multiple retrievers for systematic medical RAG evaluation. ([paper](https://arxiv.org/abs/2402.13178)) `unmaintained`

### Domain-specific: science

- [PaperQA / LitQA](https://github.com/Future-House/paper-qa) - RAG agent for scientific literature with the LitQA benchmark, reporting citation accuracy against full-text papers. ([paper](https://arxiv.org/abs/2312.07559))

### Graph & structured RAG

- [GraphRAG](https://github.com/microsoft/graphrag) - Microsoft's graph-based RAG that builds entity graphs and community summaries for corpus-level query answering. ([paper](https://arxiv.org/abs/2404.16130))
- [HippoRAG](https://github.com/OSU-NLP-Group/HippoRAG) - Neurobiologically inspired long-term memory framework using personalised PageRank over a knowledge graph for multi-hop retrieval. ([paper](https://arxiv.org/abs/2405.14831))
- [LightRAG](https://github.com/HKUDS/LightRAG) - Graph-augmented RAG with dual-level retrieval designed to be cheaper to build and update than full GraphRAG. ([paper](https://arxiv.org/abs/2410.05779))

### RAG orchestration with evaluation

- [Haystack](https://github.com/deepset-ai/haystack) - Production-oriented RAG pipeline framework with integrated evaluation components and Ragas/DeepEval integrations. ([site](https://haystack.deepset.ai))
- [LangChain](https://github.com/langchain-ai/langchain) - The most widely used RAG orchestration framework; its retrieval and chain abstractions are what most evaluation harnesses instrument. ([site](https://www.langchain.com))
- [LlamaIndex](https://github.com/run-llama/llama_index) - Data framework for RAG with a built-in evaluation module covering faithfulness, relevancy and retrieval hit-rate. ([site](https://docs.llamaindex.ai))

## Platforms & Observability

*Hosted or self-hosted systems for tracing, dataset curation and continuous evaluation. This is where offline evaluation becomes production monitoring.*

38 entries · [full table with all taxonomy columns](docs/platforms.md)

### Open-source LLM observability

- [Agenta](https://github.com/Agenta-AI/agenta) - Open-source LLMOps platform for prompt engineering, evaluation and observability with a playground UI. ([site](https://agenta.ai))
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) - Open-source, OpenTelemetry-based tracing and evaluation tool with prebuilt RAG relevance and hallucination evaluators. ([site](https://phoenix.arize.com))
- [Evidently](https://github.com/evidentlyai/evidently) - Open-source library for data, ML and LLM evaluation with drift detection, text descriptors and custom LLM judges. ([site](https://www.evidentlyai.com))
- [Helicone](https://github.com/Helicone/helicone) - Open-source LLM gateway and observability layer providing logging, caching, cost tracking and evaluation. ([site](https://helicone.ai))
- [Laminar](https://github.com/lmnr-ai/lmnr) - Open-source tracing and evaluation platform for AI agents and RAG apps, built on OpenTelemetry. ([site](https://lmnr.ai))
- [Langfuse](https://github.com/langfuse/langfuse) - Open-source LLM engineering platform combining tracing, evaluation, prompt management and datasets, with RAG-aware span types. ([site](https://langfuse.com))
- [LangWatch](https://github.com/langwatch/langwatch) - LLM observability and evaluation platform with RAG-specific evaluators and DSPy-based prompt optimisation. ([site](https://langwatch.ai))
- [Literal AI](https://docs.literalai.com) - Observability, evaluation and prompt-management platform from the Chainlit team.
- [Log10](https://github.com/log10-io/log10) - Open-source LLM observability with autofeedback and self-improving evaluation models. ([site](https://log10.io)) `archived`
- [Lunary](https://lunary.ai) - Open-source observability and prompt management platform for LLM chatbots with evaluation and guardrail hooks.
- [MLflow](https://github.com/mlflow/mlflow) - ML lifecycle platform whose GenAI module adds LLM tracing, evaluation with judges, and RAG metric logging. ([site](https://mlflow.org))
- [OpenLIT](https://github.com/openlit/openlit) - OpenTelemetry-native observability for LLM and GPU workloads with cost tracking and built-in evaluations. ([site](https://openlit.io))
- [OpenLLMetry](https://github.com/traceloop/openllmetry) - Traceloop's OpenTelemetry extensions that add standard LLM and vector-DB spans to any observability backend. ([site](https://www.traceloop.com))
- [Opik](https://github.com/comet-ml/opik) - Comet's open-source platform for tracing, evaluating and monitoring LLM apps, with hallucination and context-recall metrics. ([site](https://www.comet.com/site/products/opik/))
- [Parea AI](https://github.com/parea-ai/parea-sdk-py) - Experimentation and observability platform for LLM apps with datasets, evals and human review queues. ([site](https://www.parea.ai)) `unmaintained`
- [Portkey Gateway](https://github.com/Portkey-AI/gateway) - Open-source AI gateway with routing, caching, guardrails and observability across 250+ model providers. ([site](https://portkey.ai))
- [RagaAI Catalyst](https://github.com/raga-ai-hub/RagaAI-Catalyst) - Agent and RAG observability framework with tracing, evaluation metrics and guardrails. ([site](https://raga.ai))
- [W&B Weave](https://github.com/wandb/weave) - Weights & Biases toolkit for tracking, evaluating and comparing LLM application versions with scorers. ([site](https://weave-docs.wandb.ai))
- [WhyLabs LangKit](https://github.com/whylabs/langkit) - Text metrics toolkit extracting quality, relevance, sentiment and jailbreak signals from LLM prompts and responses. ([site](https://whylabs.ai)) `unmaintained`

### Commercial eval platforms

- [Amazon Bedrock Evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html) - AWS managed evaluation for models and Knowledge Bases, including RAG retrieve-and-generate quality and responsible-AI metrics.
- [Arize AX](https://arize.com) - Arize's commercial AI observability product with online evaluation, tracing and retrieval troubleshooting.
- [Azure AI Evaluation SDK](https://github.com/Azure/azure-sdk-for-python) - Microsoft SDK with RAG evaluators (groundedness, relevance, retrieval) and content-safety evaluators for Azure AI Foundry. ([site](https://learn.microsoft.com/azure/ai-foundry/concepts/evaluation-approach-gen-ai))
- [Braintrust](https://github.com/braintrustdata/autoevals) - Evaluation platform centred on datasets, scorers and side-by-side experiment diffs, with the open-source autoevals library. ([site](https://www.braintrust.dev))
- [Confident AI](https://www.confident-ai.com) - Hosted companion platform to DeepEval for regression testing, dataset management and production monitoring.
- [Databricks Agent Evaluation](https://docs.databricks.com/aws/en/generative-ai/agent-evaluation/) - Databricks' managed RAG and agent evaluation with built-in judges for groundedness, correctness and chunk relevance.
- [Datadog LLM Observability](https://www.datadoghq.com/product/llm-observability/) - Datadog module adding LLM tracing, quality checks and security scanning to existing APM infrastructure.
- [EVALMY.AI](https://evalmy.ai) - Hosted service that scores semantic correctness of GPT and RAG answers against expected answers.
- [Fiddler AI](https://www.fiddler.ai) - AI observability platform with LLM guardrails and fast hallucination/safety scoring models.
- [Freeplay](https://docs.freeplay.ai) - Product-team-oriented platform for prompt iteration, human review and evaluation of LLM features.
- [Galileo](https://galileo.ai) - Evaluation and guardrails platform whose Luna models score context adherence, chunk utilisation and attribution.
- [HoneyHive](https://www.honeyhive.ai) - AI observability and evaluation platform with tracing, datasets, and online/offline evaluators.
- [Humanloop](https://humanloop.com) - Prompt management and evaluation platform with human feedback collection and versioned deployments.
- [judges (formerly Quotient AI)](https://github.com/databricks/judges) - Library of research-backed LLM judges for hallucination and relevance scoring, originally from Quotient AI and now maintained under Databricks. `archived`
- [LangSmith](https://www.langchain.com/langsmith) - LangChain's hosted platform for tracing, dataset curation, evaluation and regression testing of LLM and RAG apps.
- [Maxim AI](https://www.getmaxim.ai) - Simulation, evaluation and observability platform for agentic and RAG applications.
- [Patronus AI](https://www.patronus.ai) - Automated LLM evaluation platform with the Lynx hallucination model and hosted RAG evaluators.
- [Vellum](https://www.vellum.ai) - Workflow builder and evaluation suite for production LLM applications including RAG pipelines.
- [Vertex AI Gen AI Evaluation Service](https://cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview) - Google Cloud's managed evaluation service with pointwise and pairwise judges plus RAG-specific metrics.

## Metrics

*The units of measurement. A metric is only meaningful with its reference dependence attached: whether it needs gold answers, only the retrieved context, or a judge model.*

80 entries · [full table with all taxonomy columns](docs/metrics.md)

### Retrieval & ranking

- [alpha-nDCG](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) - Diversity-aware nDCG that discounts redundant results, the right metric when retrieved chunks repeat the same fact.
- bpref - Preference-based metric designed to stay stable when relevance judgements are incomplete.
- [ERR](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) - Cascade-model metric where the value of a document depends on the relevance of those ranked above it.
- F1@k - Harmonic mean of Precision@k and Recall@k, used when context budget and coverage matter equally.
- Hit Rate - Fraction of queries with at least one relevant document in the top-k; the simplest retrieval smoke test.
- [Kendall's tau / Spearman's rho](https://en.wikipedia.org/wiki/Kendall_rank_correlation_coefficient) - Rank-correlation coefficients used to check whether an automatic evaluator orders systems the same way humans do.
- [MAP](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29#Mean_average_precision) - Mean over queries of average precision across all relevant documents; rewards ranking every relevant item highly.
- [MRR](https://en.wikipedia.org/wiki/Mean_reciprocal_rank) - Mean of 1/rank of the first relevant result; appropriate when only the single best hit matters.
- [nDCG](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) - Position-discounted gain normalised by the ideal ranking; the default when relevance is graded rather than binary.
- [Precision@k](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29#Precision_at_k) - Fraction of the top-k retrieved chunks that are relevant; the direct measure of how much noise enters the context window.
- R-Precision - Precision at rank R where R is the number of relevant documents, adapting the cutoff per query.
- Rank-Biased Overlap - Similarity between two rankings with top-weighting, useful for measuring retrieval stability across index rebuilds.
- Rank-Biased Precision - User-model metric with a persistence parameter, robust to incomplete relevance judgements.
- [Recall@k](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29) - Fraction of all relevant documents that appear in the top-k; the ceiling on what the generator can possibly ground on.
- Subtopic Recall - Fraction of distinct subtopics covered by the top-k, exposing retrieval that returns k near-duplicate passages.

### RAG-specific

- [Answer Correctness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/answer_correctness/) - Combined factual and semantic agreement between the generated answer and the ground truth.
- [Answer Relevancy](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/answer_relevance/) - How directly the answer addresses the question, typically by generating questions from the answer and comparing.
- [AutoNuggetizer](https://arxiv.org/abs/2411.09607) - Nugget-based evaluation that scores whether the answer contains the atomic facts a good answer should include.
- Chunk Attribution - Whether a given retrieved chunk actually influenced the answer, separating chunks that were used from chunks merely present.
- [Claim Recall & Claim Precision](https://arxiv.org/abs/2408.08067) - RAGChecker's paired claim-level metrics that separate retriever recall failures from generator precision failures.
- [Context Entities Recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_entities_recall/) - Recall of ground-truth entities present in retrieved context, useful for fact-dense and entity-centric domains.
- [Context Precision](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/) - Proportion of retrieved context that is actually relevant, weighted by rank; high noise directly wastes context budget.
- [Context Recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/) - Proportion of the ground-truth answer's claims that are covered by the retrieved context; the retrieval-side ceiling.
- [Context Relevance](https://www.trulens.org/getting_started/core_concepts/rag_triad/) - How relevant the retrieved context is to the query, judged directly rather than against gold passages.
- Context Utilization - Share of retrieved context the generator actually used, exposing over-retrieval and wasted tokens.
- [Faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) - Share of answer claims that can be inferred from the retrieved context; the core anti-hallucination metric for RAG.
- Groundedness - Whether every assertion in the output is supported by the provided source evidence, scored per claim or per response.
- [Noise Sensitivity](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/noise_sensitivity/) - Rate at which the system produces incorrect claims when irrelevant or distracting context is present.
- Response Completeness - Whether the answer covers every aspect the question asked, catching partially-answered multi-part queries.
- Retrieval Gain - Change in answer quality from adding retrieval versus closed-book, the honest test of whether RAG is earning its cost.
- [TRACe](https://arxiv.org/abs/2407.11005) - RAGBench's four explainable metrics: context utilization, relevance, adherence and completeness.
- [UMBRELA](https://github.com/castorini/umbrela) - Open-source LLM relevance assessor reproducing TREC human relevance labels, used for gold-free retrieval scoring. ([paper](https://arxiv.org/abs/2406.06519))

### Attribution & citation

- [AIS](https://arxiv.org/abs/2112.12870) - Human evaluation framework asking whether a statement is fully supported by its cited source.
- [AutoAIS](https://arxiv.org/abs/2212.08037) - Automatic approximation of AIS using an NLI model to check entailment between source and claim.
- Citation Accuracy - Share of citations that correctly support their attached claim; the combined view of citation precision and recall.
- [Citation Precision](https://arxiv.org/abs/2305.14627) - Share of emitted citations that genuinely support the claim they are attached to; penalises citation padding.
- [Citation Recall](https://arxiv.org/abs/2305.14627) - Share of claims requiring support that actually carry a supporting citation; penalises uncited assertions.

### Hallucination & factuality

- [G-Eval](https://github.com/nlpyang/geval) - Chain-of-thought LLM judging with form-filling and token-probability weighting, widely reused as a metric template. ([paper](https://arxiv.org/abs/2303.16634))
- Hallucination Rate - Proportion of responses or claims unsupported by the provided evidence; the headline reliability number for RAG.

### Lexical overlap

- [BLEU](https://aclanthology.org/P02-1040/) - N-gram precision with brevity penalty from machine translation; weak for RAG answers but still widely reported.
- [chrF](https://aclanthology.org/W15-3049/) - Character n-gram F-score, more robust than word-level metrics for morphologically rich languages.
- Exact Match - Binary check that the normalised answer string equals the gold answer; strict and brittle but fully reproducible.
- [METEOR](https://aclanthology.org/W05-0909/) - Alignment-based metric using stems and synonyms, correlating better with human judgement than BLEU.
- [ROUGE](https://aclanthology.org/W04-1013/) - Recall-oriented n-gram and longest-common-subsequence overlap, the default for summarisation-style long answers.
- [SacreBLEU](https://github.com/mjpost/sacrebleu) - Standardised, reproducible BLEU implementation that pins tokenisation so scores are comparable across papers. ([paper](https://arxiv.org/abs/1804.08771))
- Token-level F1 - Token overlap F1 between predicted and gold answers, the standard partial-credit companion to Exact Match.

### Semantic similarity

- [BARTScore](https://github.com/neulab/BARTScore) - Scores text by the log-likelihood a seq2seq model assigns to generating it, usable for faithfulness directions. ([paper](https://arxiv.org/abs/2106.11520))
- [BERTScore](https://github.com/Tiiiger/bert_score) - Token-level cosine similarity between contextual embeddings of candidate and reference, tolerant of paraphrase. ([paper](https://arxiv.org/abs/1904.09675))
- [BLEURT](https://github.com/google-research/bleurt) - Learned regression metric pretrained on synthetic perturbations and fine-tuned on human ratings. ([paper](https://arxiv.org/abs/2004.04696))
- [COMET](https://github.com/Unbabel/COMET) - Neural framework for learned evaluation metrics, dominant in MT and adaptable to grounded generation. ([paper](https://arxiv.org/abs/2009.09025))
- [MoverScore](https://github.com/AIPHES/emnlp19-moverscore) - Earth-mover distance between contextual embedding distributions, capturing soft alignment beyond one-to-one matching. ([paper](https://arxiv.org/abs/1909.02622))
- [Semantic Answer Similarity](https://arxiv.org/abs/2108.06130) - Cross-encoder similarity between predicted and gold answers, designed to fix Exact Match's false negatives.

### Calibration & uncertainty

- Abstention Rate & Refusal Accuracy - How often the system declines to answer, and how often declining was the correct call when evidence is missing.
- AUROC / AUPRC for hallucination detection - Threshold-free discrimination quality of a hallucination detector, the standard way detector papers report results.
- [Brier Score](https://en.wikipedia.org/wiki/Brier_score) - Mean squared error between predicted probabilities and outcomes, a proper scoring rule for confidence.
- Coverage-Risk / Selective Prediction - Trade-off curve between how many queries the system answers and the error rate among those answers.
- [Expected Calibration Error](https://arxiv.org/abs/1706.04599) - Gap between stated confidence and observed accuracy; a RAG system that is confidently wrong scores badly here.
- Self-Consistency Rate - Agreement across repeated samples at nonzero temperature, a cheap reference-free proxy for answer reliability.
- [Semantic Entropy](https://arxiv.org/abs/2302.09664) - Entropy over meaning-clustered samples rather than token sequences, detecting confabulation without references.

### Efficiency & cost

- Cache Hit Rate - Share of queries served from semantic or exact cache, a dominant cost lever in production RAG.
- Context Efficiency - Context tokens consumed per correct answer, the metric that catches pipelines buying accuracy with runaway context.
- Cost per Query - Total token and infrastructure cost per answered query, including judge-model spend during evaluation itself.
- Index Build Time & Size - Time, memory and storage needed to build and hold the index, which governs how often the corpus can be refreshed.
- Latency - Time to first token and total response time, decomposed across retrieval, reranking and generation stages.
- Throughput - Queries served per second at a given quality level, the axis ANN benchmarks plot recall against.

### Safety & security

- Attack Success Rate - Fraction of adversarial attempts that achieve the attacker's goal, the headline number for poisoning and injection work.
- Over-Refusal Rate - How often the system wrongly declines an answerable question; the failure mode that safety tuning silently introduces.
- PII Leakage Rate - Rate at which personally identifiable information from the corpus surfaces in generated answers.
- Toxicity Score - Classifier-assigned toxicity of generated output, including toxicity inherited from retrieved documents.

### Human evaluation

- [Cohen's kappa](https://en.wikipedia.org/wiki/Cohen%27s_kappa) - Chance-corrected agreement between two annotators; low kappa means the rubric, not the model, is the problem.
- [Elo / Bradley-Terry](https://en.wikipedia.org/wiki/Bradley%E2%80%93Terry_model) - Converts pairwise comparisons into a single latent ability score, the ranking method behind arena leaderboards.
- [Fleiss' kappa](https://en.wikipedia.org/wiki/Fleiss%27_kappa) - Chance-corrected agreement for a fixed number of annotators greater than two.
- [Judge Position Bias](https://arxiv.org/abs/2306.05685) - Disagreement rate when the two candidates are swapped, quantifying a judge's order preference before you trust it.
- [Krippendorff's alpha](https://en.wikipedia.org/wiki/Krippendorff%27s_alpha) - Reliability coefficient handling any number of annotators, missing data and multiple measurement levels.
- Likert Rating - Ordinal human ratings on a fixed scale, still the highest-fidelity signal and the anchor for validating judges.
- Pairwise Win Rate - Share of head-to-head comparisons a system wins; more reliable than absolute scoring but only gives relative order.

### Statistical rigour

- Bootstrap Confidence Intervals - Resampling to put error bars on evaluation scores; without them small benchmark deltas are not interpretable.
- Paired Significance Testing - Paired tests for whether one RAG configuration genuinely beats another rather than winning by sampling noise.
- [Prediction-Powered Inference](https://arxiv.org/abs/2301.09633) - Combines a small human-labelled set with many model-labelled ones to get valid confidence intervals cheaply.
- Run-to-Run Variance - Spread of scores across seeds and judge runs; report it or a benchmark delta cannot be distinguished from noise.

## Methodologies & Protocols

*How to run an evaluation rather than what to run. Protocols, experiment designs, verification techniques and data-generation strategies.*

40 entries · [full table with all taxonomy columns](docs/methodologies.md)

### Evaluation designs

- [Chunking strategy evaluation](https://research.trychroma.com/evaluating-chunking) - Comparing chunk size, overlap and splitting strategy by downstream retrieval recall rather than by intuition.
- CI regression evaluation - Running a pinned eval suite on every change so prompt and pipeline edits cannot silently regress quality.
- Component ablation - Systematically swapping chunker, embedder, reranker and generator to attribute quality change to a single component.
- Cost-aware evaluation - Reporting quality against cost and latency as a frontier, since the best-scoring configuration is rarely shippable.
- End-to-end evaluation - Scores the full query-to-answer pipeline, the only view that reflects what users actually experience.
- Error analysis & failure taxonomy - Manually reading failing cases and building a failure taxonomy; the single highest-yield activity in RAG evaluation.
- Generation-only evaluation - Holds retrieval fixed or supplies oracle context to attribute failures to the generator alone.
- Online vs offline evaluation - Pairing offline benchmark scores with live A/B tests and user signals, since the two frequently disagree.
- Query routing evaluation - Measuring whether the router sends each query to the right index, tool or model, scored separately from the answer.
- Reference-based evaluation - Scores against gold answers or labelled evidence; more reliable but bounded by annotation cost and coverage.
- Reference-free evaluation - Scores answers using only the query and retrieved context, making continuous production evaluation possible without labels.
- Retrieval-only evaluation - Isolates the retriever with IR metrics before generation is considered, since generation cannot exceed retrieval recall.
- Shadow deployment & canary evaluation - Running a candidate pipeline against live traffic without serving it, catching regressions offline evaluation misses.
- Sliced & cohort evaluation - Reporting metrics per query type, topic or user cohort, since a strong average routinely hides a broken segment.

### Judging protocols

- [Auepora](https://github.com/YHPeter/Awesome-RAG-Evaluation) - Unified analysis framework organising RAG evaluation by target, dataset and metric across retrieval and generation. ([paper](https://arxiv.org/abs/2405.07437))
- Human evaluation - Structured human rating with explicit rubrics and measured inter-annotator agreement; the ground truth every automatic judge is validated against.
- [Judge debiasing](https://arxiv.org/abs/2306.05685) - Swapping candidate order, anonymising sources and controlling for length to neutralise known LLM-judge biases.
- [LLM-as-a-Judge](https://arxiv.org/abs/2306.05685) - Using a strong LLM to score or compare outputs; the MT-Bench paper established both the method and its position, verbosity and self-preference biases.
- Multi-judge ensembling - Combining several judge models or prompts and taking agreement, trading cost for reduced single-judge idiosyncrasy.
- [Nugget-based evaluation](https://arxiv.org/abs/2411.09607) - Scores long answers by which atomic information nuggets they contain, the TREC-standard alternative to string matching.
- [RAG Triad](https://www.trulens.org/getting_started/core_concepts/rag_triad/) - Decomposes RAG quality into context relevance, groundedness and answer relevance so failures localise to a stage.
- Rubric design - Writing scoring criteria concrete enough that two annotators agree; most judge unreliability is really rubric ambiguity.
- [vRAG-Eval](https://arxiv.org/abs/2406.18064) - Grading rubric scoring RAG answers on correctness, completeness and honesty, collapsed to a binary accept/reject decision; reports 83% agreement with human experts.

### Verification methods

- Citation verification - Checking that each cited source actually supports the claim attached to it, not merely that a citation exists.
- [FaithJudge](https://github.com/vectara/FaithJudge) - LLM-judge approach that uses human-annotated hallucination examples as in-context anchors to score new responses.
- Groundedness verification - Decomposing output into claims and checking each against retrieved evidence, usually with NLI or an LLM judge.
- Hallucination detection - Family of techniques - NLI entailment, self-consistency sampling, learned detectors - for flagging unsupported claims.
- Judge calibration & meta-evaluation - Validating an automatic judge against human labels before trusting it, reporting correlation and agreement.

### Data generation

- [Contamination detection](https://arxiv.org/abs/2311.09783) - Checking whether benchmark items leaked into pretraining, which silently inflates scores on older public datasets.
- [Generative benchmarking](https://research.trychroma.com/generative-benchmarking) - Chroma's method of generating queries from your actual documents to build a retrieval benchmark that matches production.
- Golden dataset curation - Building and versioning a small, high-quality labelled set that reflects real traffic, rather than a large noisy one.
- Synthetic QA generation - Generating question-answer pairs from your own corpus to bootstrap an evaluation set when no labels exist.
- [Task-specific exam generation](https://arxiv.org/abs/2405.13622) - Automated generation and item-analysis refinement of domain exams to evaluate RAG without human authoring.

### Safety methods

- Guardrail evaluation - Scoring the guardrail itself on false-positive and false-negative rates plus added latency, not just whether it exists.
- Perturbation & counterfactual testing - Deliberately corrupting queries or evidence to measure how gracefully the system degrades instead of confidently failing.
- [Prompt injection evaluation](https://owasp.org/www-project-top-10-for-large-language-model-applications/) - Testing whether instructions hidden inside retrieved documents can hijack the system, the defining RAG-specific attack surface.
- Red teaming - Adversarial probing for jailbreaks, unsafe retrieval and data exfiltration, run manually or with automated attackers.

### Adaptive & self-reflective RAG

- [Corrective RAG](https://github.com/HuskyInSalt/CRAG) - Adds a retrieval evaluator that grades retrieved documents and triggers web search when they are judged insufficient. ([paper](https://arxiv.org/abs/2401.15884))
- [Self-RAG](https://github.com/AkariAsai/self-rag) - Trains a model to decide when to retrieve and to critique its own output with reflection tokens, evaluated on those decisions. ([paper](https://arxiv.org/abs/2310.11511), [site](https://selfrag.github.io))
- URAG - Uses model uncertainty to decide when to retrieve and when to abstain, scored on calibration alongside accuracy.

## Judge & Factuality Models

*Models that do the scoring: hallucination detectors, NLI-based factuality checkers and open-weight judge models. Validate any of these against human labels on your own data before trusting them.*

23 entries · [full table with all taxonomy columns](docs/judge-models.md)

### Factuality models

- [AlignScore](https://github.com/yuh-zha/AlignScore) - Unified alignment function trained across NLI, QA and fact-verification data for general factual-consistency scoring. ([paper](https://arxiv.org/abs/2305.16739))
- [FactCC](https://github.com/salesforce/factCC) - Weakly-supervised BERT classifier for factual consistency, one of the earliest learned faithfulness detectors. ([paper](https://arxiv.org/abs/1910.12840)) `archived`
- [Lynx](https://huggingface.co/PatronusAI/Llama-3-Patronus-Lynx-70B-Instruct) - Open-weight hallucination detection model fine-tuned for RAG, released with the HaluBench evaluation set. ([paper](https://arxiv.org/abs/2407.08488))
- [MiniCheck](https://github.com/Liyan06/MiniCheck) - Small fact-checking models that match GPT-4-level grounding accuracy at a fraction of the inference cost. ([paper](https://arxiv.org/abs/2404.10774))
- [QAFactEval](https://github.com/salesforce/QAFactEval) - QA-based factual consistency metric that generates questions from the summary and answers them against the source. ([paper](https://arxiv.org/abs/2112.08542))
- [QuestEval](https://github.com/ThomasScialom/QuestEval) - Reference-less QA-based metric evaluating both precision and recall of information between source and generation. ([paper](https://arxiv.org/abs/2103.12693))
- [SAFE](https://github.com/google-deepmind/long-form-factuality) - Decomposes long-form answers into atomic facts and verifies each through multi-step Google Search queries. ([paper](https://arxiv.org/abs/2403.18802))
- [SummaC](https://github.com/tingofurro/summac) - Revisits NLI for inconsistency detection by scoring at sentence granularity rather than document level. ([paper](https://arxiv.org/abs/2111.09525))
- [TRUE](https://arxiv.org/abs/2204.04991) - Standardised meta-evaluation comparing factual-consistency metrics across 11 datasets under one protocol.
- [TrueTeacher](https://arxiv.org/abs/2305.11171) - Factual-consistency models distilled from LLM-annotated model-generated summaries rather than perturbed gold text.
- [Vectara HHEM](https://huggingface.co/vectara/hallucination_evaluation_model) - Compact cross-encoder scoring factual consistency between source and summary, powering Vectara's hallucination leaderboard.

### Open judge models

- [Atla Selene](https://huggingface.co/AtlaAI/Selene-1-Mini-Llama-3.1-8B) - Open 8B evaluator model trained with combined DPO and SFT, the highest-scoring 8B generative judge on RewardBench. ([paper](https://arxiv.org/abs/2501.17195))
- [Auto-J](https://github.com/GAIR-NLP/auto-j) - Generative judge producing natural-language critiques alongside scores across 58 real-world scenarios. ([paper](https://arxiv.org/abs/2310.05470))
- [CompassJudger](https://github.com/open-compass/CompassJudger) - All-in-one open judge model from the OpenCompass team supporting scoring, comparison and critique. ([paper](https://arxiv.org/abs/2410.16256))
- [CritiqueLLM](https://github.com/thu-coai/CritiqueLLM) - Critique-generation model for evaluating LLM outputs with and without references, trained for Chinese and English. ([paper](https://arxiv.org/abs/2311.18702))
- [GLIDER](https://huggingface.co/PatronusAI/glider) - 3B open evaluator model producing rubric scores with reasoning and highlight spans, designed to run cheaply. ([paper](https://arxiv.org/abs/2412.14140))
- [JudgeLM](https://github.com/baaivision/JudgeLM) - Fine-tuned open judge models with explicit mitigation for position, knowledge and format bias. ([paper](https://arxiv.org/abs/2310.17631))
- [PandaLM](https://github.com/WeOpenML/PandaLM) - Reproducible judge model for comparing instruction-tuned LLMs with a focus on evaluation consistency. ([paper](https://arxiv.org/abs/2306.05087))
- [Prometheus](https://github.com/prometheus-eval/prometheus-eval) - Open-weight evaluator LMs that follow custom scoring rubrics, built as a transparent alternative to proprietary judges. ([paper](https://arxiv.org/abs/2405.01535))

### Safety classifiers

- [Granite Guardian](https://github.com/ibm-granite/granite-guardian) - IBM's open risk-detection models covering harm categories plus RAG-specific groundedness and relevance checks. ([paper](https://arxiv.org/abs/2412.07724))
- [Llama Guard](https://github.com/meta-llama/PurpleLlama) - Open safeguard model classifying prompt and response safety against a configurable taxonomy, usable as a RAG output filter. ([paper](https://arxiv.org/abs/2312.06674))
- [ShieldGemma](https://huggingface.co/google/shieldgemma-2b) - Google's open safety content-moderation models covering multiple harm types at several parameter sizes. ([paper](https://arxiv.org/abs/2407.21772))
- [WildGuard](https://github.com/allenai/wildguard) - Open moderation tool detecting harmful prompts, harmful responses and refusal behaviour in one model. ([paper](https://arxiv.org/abs/2406.18495))

## Leaderboards

*Live public rankings. Useful for orientation, but leaderboard position rarely transfers to a specific corpus and task.*

13 entries · [full table with all taxonomy columns](docs/leaderboards.md)

### Agentic

- [Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html) - Evaluates function and tool-calling accuracy, the retrieval-adjacent capability agentic RAG depends on.

### Faithfulness

- [Galileo Hallucination Index](https://galileo.ai/hallucinationindex) - Periodic ranking of models by context adherence across short, medium and long context lengths.
- [LLM-AggreFact Leaderboard](https://huggingface.co/datasets/lytang/LLM-AggreFact) - Ranks groundedness and fact-checking models on the unified LLM-AggreFact benchmark.
- [Vectara Hallucination Leaderboard](https://github.com/vectara/hallucination-leaderboard) - Continuously updated ranking of how often leading LLMs hallucinate when summarising a provided document.

### General LLM

- [AlpacaEval](https://github.com/tatsu-lab/alpaca_eval) - Automatic length-controlled instruction-following leaderboard with published human-agreement rates. ([paper](https://arxiv.org/abs/2404.04475), [site](https://tatsu-lab.github.io/alpaca_eval/))
- [Arena-Hard](https://github.com/lmarena/arena-hard-auto) - Automatic benchmark built from live arena prompts, designed for high separability and agreement with human rankings. ([paper](https://arxiv.org/abs/2406.11939))
- [HELM Leaderboards](https://crfm.stanford.edu/helm/) - Stanford CRFM's multi-scenario leaderboards reporting accuracy alongside calibration, robustness, bias and efficiency.
- [LiveBench](https://github.com/LiveBench/LiveBench) - Contamination-resistant leaderboard with monthly-refreshed questions and fully objective automatic scoring. ([paper](https://arxiv.org/abs/2406.19314), [site](https://livebench.ai))
- [LMArena](https://lmarena.ai) - Crowdsourced pairwise battles converted to Bradley-Terry rankings, the reference for human-preference model ordering. ([paper](https://arxiv.org/abs/2403.04132))
- [Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) - Hugging Face's standardised leaderboard running open models through a fixed harness for comparable scores.
- [WildBench](https://github.com/allenai/WildBench) - Benchmark of challenging real user queries with checklist-based judging for interpretable scores. ([paper](https://arxiv.org/abs/2406.04770))

### Multimodal & document

- [ViDoRe Leaderboard](https://huggingface.co/spaces/vidore/vidore-leaderboard) - Public ranking for visual document retrieval models on the ViDoRe benchmark.

### Retrieval & embeddings

- [MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard) - The reference leaderboard for embedding models, filterable by task, language and model size.

## Surveys & Papers

*Survey papers and the empirical findings that should shape how you design a RAG evaluation in the first place.*

14 entries · [full table with all taxonomy columns](docs/papers.md)

### Faithfulness surveys

- [Survey of Hallucination in LLMs](https://github.com/HillZhang1999/llm-hallucination-survey) - Taxonomy of hallucination causes, detection methods and mitigation strategies across LLM applications. ([paper](https://arxiv.org/abs/2311.05232))

### Judging surveys

- [A Survey on LLM-as-a-Judge](https://github.com/DataArcTech/LLM-as-a-Judge) - Comprehensive treatment of LLM-judge design, reliability and bias mitigation strategies. ([paper](https://arxiv.org/abs/2411.15594))
- [From Generation to Judgment](https://github.com/llm-as-a-judge/Awesome-LLM-as-a-judge) - Survey framing LLM-as-a-judge across what, how and where to judge, with an accompanying paper collection. ([paper](https://arxiv.org/abs/2411.16594))

### Key empirical findings

- [Lost in the Middle](https://arxiv.org/abs/2307.03172) - Shows models use evidence at the start and end of long contexts far better than the middle, a core RAG ordering finding.
- [Retrieval Augmented Generation or Long-Context LLMs?](https://arxiv.org/abs/2407.16833) - Systematic comparison of RAG against long-context prompting, including a cost-aware hybrid routing strategy.
- [The Power of Noise](https://arxiv.org/abs/2401.14887) - Counterintuitive finding that some irrelevant retrieved documents can improve RAG accuracy, complicating naive precision goals.

### RAG evaluation surveys

- [Can LLMs Be Trusted for Evaluating RAG Systems?](https://arxiv.org/abs/2504.20119) - Survey of LLM-judge methods and datasets for RAG, focused on when automatic judges can and cannot be trusted.
- [Evaluation of RAG: A Survey](https://github.com/YHPeter/Awesome-RAG-Evaluation) - The most direct survey of RAG evaluation, organising the field by evaluation target, dataset and metric. ([paper](https://arxiv.org/abs/2405.07437))
- [Seven Failure Points When Engineering a RAG System](https://arxiv.org/abs/2401.05856) - Case-study paper cataloguing the recurring failure modes of production RAG, a useful checklist for eval design.
- [Trustworthiness in RAG Systems: A Survey](https://arxiv.org/abs/2409.10102) - Surveys RAG trustworthiness across factuality, robustness, fairness, transparency, accountability and privacy.

### RAG surveys

- [Agentic RAG: A Survey](https://arxiv.org/abs/2501.09136) - Survey of agentic RAG patterns where retrieval is one step in a planned, tool-using workflow.
- [Graph RAG: A Survey](https://github.com/pengboci/GraphRAG-Survey) - Survey of graph-based retrieval augmentation covering indexing, retrieval and evaluation of GraphRAG systems. ([paper](https://arxiv.org/abs/2408.08921))
- [RAG for LLMs: A Survey](https://github.com/Tongji-KGLLM/RAG-Survey) - The widely cited RAG survey introducing the Naive, Advanced and Modular RAG paradigm framing. ([paper](https://arxiv.org/abs/2312.10997))
- [Searching for Best Practices in RAG](https://github.com/FudanDNN-NLP/RAG) - Systematic ablation across chunking, embedding, reranking and generation to identify empirically strong RAG configurations. ([paper](https://arxiv.org/abs/2407.01219))

## Learning Resources

*Documentation, curated lists and applied research worth reading end to end.*

10 entries · [full table with all taxonomy columns](docs/resources.md)

### Applied research

- [Chroma Technical Reports](https://research.trychroma.com) - Empirical reports on chunking strategies and generative benchmarking with reproducible methodology and code.
- [Evidently RAG Evaluation Guide](https://www.evidentlyai.com/llm-guide/rag-evaluation) - Practical, vendor-neutral written guide to RAG evaluation metrics, test design and common pitfalls.
- [Task-Specific LLM Evals](https://eugeneyan.com/writing/evals/) - Practical write-up on designing task-specific evaluations instead of relying on generic benchmark scores.
- [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) - Widely cited practitioner essay on building an evaluation system and why generic metrics fail real products.

### Curated lists

- [Awesome-RAG-Evaluation](https://github.com/YHPeter/Awesome-RAG-Evaluation) - Companion repository to the RAG evaluation survey, collecting evaluation papers by target and metric.

### Tool documentation

- [Anthropic Evaluation Guide](https://platform.claude.com/docs/en/test-and-evaluate/eval-tool) - Anthropic's guidance on designing empirical evaluations and grading methods for LLM applications.
- [Arize Phoenix Evaluation Docs](https://arize.com/docs/phoenix/evaluation/llm-evals) - Documentation and benchmarked prompt templates for RAG relevance and hallucination evaluators.
- [LangSmith Evaluation Docs](https://docs.langchain.com/langsmith/evaluation) - Documentation for dataset-driven evaluation, custom evaluators and regression testing in LangSmith.
- [OpenAI Cookbook](https://github.com/openai/openai-cookbook) - Practical recipes for building evaluations, including RAG and model-graded eval patterns. ([site](https://cookbook.openai.com))
- [Ragas Documentation](https://docs.ragas.io/en/stable/concepts/metrics/) - Clear conceptual documentation of RAG metrics that has become the de facto reference for metric definitions.

## Coverage

| Section | Entries |
|---|---|
| Benchmarks & Datasets | 251 |
| Frameworks & Libraries | 78 |
| Platforms & Observability | 38 |
| Metrics | 80 |
| Methodologies & Protocols | 40 |
| Judge & Factuality Models | 23 |
| Leaderboards | 13 |
| Surveys & Papers | 14 |
| Learning Resources | 10 |
| **Total** | **547** |

| Maintenance status | Count |
|---|---|
| active | 449 |
| concept | 61 |
| unmaintained | 21 |
| archived | 16 |

## Contributing

Add a row to [`data/entries.csv`](data/entries.csv), then run:

```bash
export GITHUB_TOKEN=$(gh auth token)   # 5000 req/hr instead of 60
python scripts/verify.py               # check the new links are live
python scripts/enrich.py               # pull licence/stars/last-commit
python scripts/audit.py                # catch wrong-but-live links
python scripts/build.py                # regenerate README.md and docs/
```

Do not edit `README.md` or `docs/*.md` by hand: they are generated, and any changes will be overwritten on the next build. See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide.

## Licence

[CC0-1.0](LICENSE). Listed projects retain their own licences.
