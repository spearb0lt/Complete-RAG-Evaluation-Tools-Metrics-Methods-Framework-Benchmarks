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

- **[BenchmarkQED](https://github.com/microsoft/benchmark-qed)** - Microsoft's automated pipeline for query generation, evaluation and dataset construction to benchmark RAG at scale.  <br><sub>MIT · 95 stars · 2025</sub>
- **[CoFE-RAG](https://arxiv.org/abs/2410.12248)** - Full-chain RAG evaluation covering chunking, retrieval, reranking and generation with multi-granularity keyword labels.  <br><sub>2024</sub>
- **[CRAG](https://github.com/facebookresearch/CRAG)** - Meta's factual QA benchmark with mock search and knowledge-graph APIs spanning five domains and eight question types.  <br><sub>[paper](https://arxiv.org/abs/2406.04744) · 301 stars · 2024</sub>
- **[CRUD-RAG](https://github.com/IAAR-Shanghai/CRUD_RAG)** - Chinese RAG benchmark organised around Create, Read, Update and Delete operations rather than QA alone.  <br><sub>[paper](https://arxiv.org/abs/2401.17043) · 408 stars · 2024</sub>
- **[eRAG](https://github.com/alirezasalemi7/eRAG)** - Evaluates retrievers by scoring the downstream LLM output produced from each retrieved document individually.  <br><sub>[paper](https://arxiv.org/abs/2404.13781) · MIT · 33 stars · 2024</sub>
- **[FeB4RAG](https://github.com/ielab/FeB4RAG)** - Dataset for evaluating federated search in RAG, where results must be merged across many independent search engines.  <br><sub>[paper](https://arxiv.org/abs/2402.11891) · Apache-2.0 · 17 stars · 2024</sub>
- **[FRAMES](https://huggingface.co/datasets/google/frames-benchmark)** - Google benchmark jointly testing factuality, retrieval and multi-hop reasoning in a single end-to-end evaluation set.  <br><sub>[paper](https://arxiv.org/abs/2409.12941) · 2024</sub>
- **[GaRAGe](https://arxiv.org/abs/2506.07671)** - Large benchmark with human-curated long-form answers and grounding-passage labels for fine-grained attribution scoring.  <br><sub>2025</sub>
- **[Global RAG benchmark](https://arxiv.org/abs/2510.26205)** - Benchmark for corpus-level reasoning where answers require aggregating across an entire collection rather than a few passages.  <br><sub>2025</sub>
- **[InstructRAG](https://github.com/weizhepei/InstructRAG)** - Denoising approach where the model explains how retrieved documents support the answer, with matching evaluation.  <br><sub>[paper](https://arxiv.org/abs/2406.13629) · MIT · 153 stars · 2024</sub>
- **[LIT-RAGBench](https://arxiv.org/abs/2603.06198)** - Benchmark isolating generator capabilities in RAG, holding retrieval fixed to score the generation stage alone.  <br><sub>2026</sub>
- **[OmniEval](https://github.com/RUC-NLPIR/OmniEval)** - Omnidirectional and automatic RAG benchmark in the financial domain with matrix-based task/topic decomposition.  <br><sub>[paper](https://arxiv.org/abs/2412.13018) · MIT · 86 stars · 2024</sub>
- **[Open RAG Benchmark](https://github.com/vectara/open-rag-bench)** - Vectara's multimodal RAG benchmark dataset built from arXiv PDFs with text, table and image-derived queries.  <br><sub>104 stars · 2025</sub>
- **[RAG Playground](https://arxiv.org/abs/2412.12322)** - Open-source framework comparing retrieval strategies and prompting patterns under a unified evaluation harness.  <br><sub>2024</sub>
- **[RAG-QA Arena](https://github.com/awslabs/rag-qa-arena)** - Long-form RAG QA benchmark with human-written cross-domain answers, evaluated by model-based pairwise comparison.  <br><sub>[paper](https://arxiv.org/abs/2407.13998) · Apache-2.0 · 53 stars · 2024</sub>
- **[RAGBench](https://huggingface.co/datasets/galileo-ai/ragbench)** - 100k-example RAG benchmark across five industry domains, scored with the TRACe framework (utilisation, relevance, adherence, completeness).  <br><sub>[paper](https://arxiv.org/abs/2407.11005) · 2024</sub>
- **[SCARF](https://arxiv.org/abs/2504.07803)** - Modular black-box benchmarking framework for comparing deployed RAG stacks end to end.  <br><sub>2025</sub>

### Retrieval & IR benchmarks

- **[BEIR](https://github.com/beir-cellar/beir)** - Heterogeneous zero-shot IR benchmark spanning 18 datasets and 9 task types, the default sanity check for any retriever.  <br><sub>[paper](https://arxiv.org/abs/2104.08663) · Apache-2.0 · 2.3k stars · 2021</sub>
- **[BIRCO](https://github.com/BIRCO-benchmark/BIRCO_dataset)** - Retrieval benchmark with complex, multi-faceted information needs that single-vector similarity handles poorly.  <br><sub>[paper](https://arxiv.org/abs/2402.14151) · 6 stars · 2024</sub>
- **[BRIGHT](https://github.com/xlang-ai/BRIGHT)** - Reasoning-intensive retrieval benchmark where relevant documents cannot be found by surface lexical or semantic overlap alone.  <br><sub>[paper](https://arxiv.org/abs/2407.12883) · CC-BY-4.0 · 211 stars · 2024</sub>
- **[CoIR](https://github.com/CoIR-team/coir)** - Code retrieval benchmark covering 10 datasets across 8 code retrieval task types and 7 programming languages.  <br><sub>[paper](https://arxiv.org/abs/2407.02883) · Apache-2.0 · 155 stars · 2024</sub>
- **[FollowIR](https://github.com/orionw/FollowIR)** - Tests whether retrieval models actually follow detailed instructions in queries rather than ignoring them.  <br><sub>[paper](https://arxiv.org/abs/2403.15246) · 57 stars · 2024</sub>
- **[FreshStack](https://github.com/fresh-stack/freshstack)** - Automatically built retrieval benchmark from recent technical Q&A and code, designed to resist contamination.  <br><sub>[paper](https://arxiv.org/abs/2504.13128) · Apache-2.0 · 34 stars · 2025</sub>
- **[LoTTE](https://github.com/stanford-futuredata/ColBERT)** - Long-tail topic-stratified retrieval benchmark from StackExchange, released with ColBERTv2 to test out-of-domain search.  <br><sub>[paper](https://arxiv.org/abs/2112.01488) · MIT · 3.9k stars · 2021</sub>
- **[MIRACL](https://github.com/project-miracl/miracl)** - Multilingual retrieval dataset with human-annotated relevance judgements across 18 typologically diverse languages.  <br><sub>[paper](https://arxiv.org/abs/2210.09984) · Apache-2.0 · 212 stars · 2022</sub>
- **[MMTEB](https://github.com/embeddings-benchmark/mteb)** - Community-scale multilingual extension of MTEB covering over 500 tasks across more than 250 languages.  <br><sub>[paper](https://arxiv.org/abs/2502.13595) · Apache-2.0 · 3.4k stars · 2025</sub>
- **[MS MARCO](https://microsoft.github.io/msmarco/)** - Large-scale passage and document ranking dataset from Bing queries that underpins most modern retriever training and evaluation.  <br><sub>[paper](https://arxiv.org/abs/1611.09268) · 2016</sub>
- **[MTEB](https://github.com/embeddings-benchmark/mteb)** - Massive embedding benchmark covering retrieval, reranking, clustering, classification and STS, with a live public leaderboard.  <br><sub>[paper](https://arxiv.org/abs/2210.07316) · [site](https://huggingface.co/spaces/mteb/leaderboard) · Apache-2.0 · 3.4k stars · 2022</sub>
- **[NanoBEIR](https://huggingface.co/zeta-alpha-ai)** - Miniaturised BEIR subsets that give a fast, cheap approximation of full BEIR for rapid retriever iteration.  <br><sub>2024</sub>
- **[RAR-b](https://github.com/gowitheflow-1998/RAR-b)** - Recasts reasoning tasks as retrieval problems to test whether retrievers encode reasoning ability.  <br><sub>[paper](https://arxiv.org/abs/2404.06347) · 21 stars · 2024</sub>
- **[TREC Deep Learning Track](https://microsoft.github.io/msmarco/TREC-Deep-Learning)** - Annual NIST track providing deeply judged passage and document ranking test collections built on MS MARCO.  <br><sub>2019</sub>
- **[TREC RAG Track](https://trec-rag.github.io/)** - NIST TREC track evaluating end-to-end RAG with retrieval, augmented generation and nugget-based answer assessment.  <br><sub>2024</sub>
- **[TREC RAGTIME](https://trec-ragtime.github.io/)** - TREC shared task on multilingual report generation from news with citation-level evaluation of generated reports.  <br><sub>2024</sub>

### Knowledge-intensive QA

- **[AmbigQA](https://github.com/shmsw25/AmbigQA)** - Identifies and disambiguates ambiguous open-domain questions, exposing systems that commit to one reading silently.  <br><sub>[paper](https://arxiv.org/abs/2004.10645) · 123 stars · 2020</sub>
- **[ASQA](https://github.com/google-research/language/tree/master/language/asqa)** - Long-form QA over ambiguous questions where a correct answer must cover every valid interpretation; a core ALCE evaluation set.  <br><sub>[paper](https://arxiv.org/abs/2204.06092) · Apache-2.0 · 1.8k stars · 2022</sub>
- **[ELI5](https://github.com/facebookresearch/ELI5)** `archived` - Long-form question answering from Reddit with supporting web documents, an early retrieval-augmented generation testbed.  <br><sub>[paper](https://arxiv.org/abs/1907.09190) · 325 stars · 2019</sub>
- **[KILT](https://github.com/facebookresearch/KILT)** `archived` - Unified benchmark of 11 knowledge-intensive tasks grounded in a single Wikipedia snapshot with provenance annotations.  <br><sub>[paper](https://arxiv.org/abs/2009.02252) · MIT · 978 stars · 2020</sub>
- **[NarrativeQA](https://github.com/google-deepmind/narrativeqa)** - QA over full books and movie scripts, requiring synthesis across an entire narrative rather than local lookup.  <br><sub>[paper](https://arxiv.org/abs/1712.07040) · Apache-2.0 · 517 stars · 2017</sub>
- **[Natural Questions](https://github.com/google-research-datasets/natural-questions)** `archived` - Real anonymised Google queries paired with Wikipedia pages and human-annotated long and short answers.  <br><sub>[site](https://ai.google.com/research/NaturalQuestions) · Apache-2.0 · 1.1k stars · 2019</sub>
- **[QAMPARI](https://github.com/samsam3232/qampari)** - QA benchmark where every question has many correct answers scattered across passages, stressing retrieval recall rather than precision.  <br><sub>[paper](https://arxiv.org/abs/2205.12665) · CC0-1.0 · 10 stars · 2022</sub>
- **[QuALITY](https://github.com/nyu-mll/quality)** - Multiple-choice reading comprehension over ~5000-token documents where answers require reading the whole text.  <br><sub>[paper](https://arxiv.org/abs/2112.08608) · 153 stars · 2022</sub>
- **[TriviaQA](https://github.com/mandarjoshi90/triviaqa)** - Trivia question-answer-evidence triples widely used as an open-domain QA testbed for retrieval-augmented models.  <br><sub>[paper](https://arxiv.org/abs/1705.03551) · Apache-2.0 · 339 stars · 2017</sub>

### Multi-hop & reasoning

- **[2WikiMultihopQA](https://github.com/Alab-NII/2wikimultihop)** - Multi-hop dataset pairing Wikipedia text with structured knowledge-graph reasoning paths for each question.  <br><sub>[paper](https://arxiv.org/abs/2011.01060) · Apache-2.0 · 159 stars · 2020</sub>
- **[Bamboogle](https://github.com/ofirpress/self-ask)** - Hand-built compositional questions that search engines answer incorrectly, released with the Self-Ask prompting method.  <br><sub>[paper](https://arxiv.org/abs/2210.03350) · MIT · 324 stars · 2022</sub>
- **[ComplexWebQuestions](https://arxiv.org/abs/1803.06643)** - Complex questions built by composing simpler ones over a knowledge base, widely used for multi-hop retrieval evaluation.  <br><sub>2018</sub>
- **[CRUMQs](https://github.com/pybeebee/CRUMQs)** - Pipeline for building unanswerable, uncheatable, realistic multi-hop queries that resist disconnected reasoning shortcuts.  <br><sub>[paper](https://arxiv.org/abs/2510.11956) · MIT · 5 stars · 2025</sub>
- **[FanOutQA](https://github.com/zhudotexe/fanoutqa)** - Fan-out questions requiring information about many entities at once, a retrieval pattern single-hop benchmarks never test.  <br><sub>[paper](https://arxiv.org/abs/2402.14116) · MIT · 63 stars · 2024</sub>
- **[HotpotQA](https://github.com/hotpotqa/hotpot)** - Multi-hop QA over Wikipedia with sentence-level supporting-fact annotations, the canonical multi-hop retrieval testbed.  <br><sub>[paper](https://arxiv.org/abs/1809.09600) · [site](https://hotpotqa.github.io/) · Apache-2.0 · 600 stars · 2018</sub>
- **[MoreHopQA](https://github.com/Alab-NII/morehopqa)** - Multi-hop QA requiring genuine generative reasoning in the final hop rather than extraction of a span.  <br><sub>[paper](https://arxiv.org/abs/2406.13397) · Apache-2.0 · 15 stars · 2024</sub>
- **[MultiHop-RAG](https://github.com/yixuantt/MultiHop-RAG)** - RAG-specific multi-hop benchmark over a news corpus with queries requiring evidence from several documents.  <br><sub>[paper](https://arxiv.org/abs/2401.15391) · 463 stars · 2024</sub>
- **[MuSiQue](https://github.com/StonyBrookNLP/musique)** - Multi-hop QA built by composing single-hop questions so shortcuts and disconnected reasoning are penalised.  <br><sub>[paper](https://arxiv.org/abs/2108.00573) · CC-BY-4.0 · 238 stars · 2021</sub>
- **[StrategyQA](https://github.com/eladsegal/strategyqa)** - Implicit multi-hop questions where the required reasoning steps are not stated in the question itself.  <br><sub>[paper](https://arxiv.org/abs/2101.02235) · MIT · 87 stars · 2021</sub>

### Long-context

- **[BABILong](https://github.com/booydar/babilong)** - Embeds bAbI reasoning tasks inside arbitrarily long distractor text to separate retrieval from reasoning failure.  <br><sub>[paper](https://arxiv.org/abs/2406.10149) · Apache-2.0 · 255 stars · 2024</sub>
- **[Counting-Stars](https://github.com/nick7nlp/Counting-Stars)** - Multi-evidence long-context test requiring the model to count and track many inserted items, not just find one needle.  <br><sub>[paper](https://arxiv.org/abs/2403.11802) · MIT · 84 stars · 2024</sub>
- **[FlenQA](https://github.com/alonj/Same-Task-More-Tokens)** - Isolates input length as the only variable to show reasoning degrades with context length even when the task is identical.  <br><sub>[paper](https://arxiv.org/abs/2402.14848) · Apache-2.0 · 57 stars · 2024</sub>
- **[HELMET](https://github.com/princeton-nlp/HELMET)** - Application-centric long-context benchmark that explicitly includes RAG and many-shot settings with reliable model-based scoring.  <br><sub>[paper](https://arxiv.org/abs/2410.02694) · MIT · 227 stars · 2024</sub>
- **[InfiniteBench](https://github.com/OpenBMB/InfiniteBench)** - Benchmark targeting contexts beyond 100k tokens across retrieval, code, math and dialogue tasks.  <br><sub>[paper](https://arxiv.org/abs/2402.13718) · MIT · 391 stars · 2024</sub>
- **[L-Eval](https://github.com/OpenLMLab/LEval)** - Long-context benchmark of 20 sub-tasks with length-instruction-enhanced scoring to make judging fairer.  <br><sub>[paper](https://arxiv.org/abs/2307.11088) · GPL-3.0 · 406 stars · 2023</sub>
- **[LOFT](https://github.com/google-deepmind/loft)** - DeepMind benchmark testing whether million-token context can replace retrieval, RAG and SQL pipelines outright.  <br><sub>[paper](https://arxiv.org/abs/2406.13121) · Apache-2.0 · 238 stars · 2024</sub>
- **[LongBench](https://github.com/THUDM/LongBench)** - Bilingual multitask benchmark for long-context understanding across QA, summarisation, few-shot and code tasks.  <br><sub>[paper](https://arxiv.org/abs/2308.14508) · MIT · 1.2k stars · 2023</sub>
- **[LongBench v2](https://github.com/THUDM/LongBench)** - Harder successor to LongBench with 503 multiple-choice questions over contexts up to two million words.  <br><sub>[paper](https://arxiv.org/abs/2412.15204) · MIT · 1.2k stars · 2024</sub>
- **[LooGLE](https://github.com/bigai-nlco/LooGLE)** - Long-dependency benchmark distinguishing short-dependency shortcuts from genuine long-range comprehension.  <br><sub>[paper](https://arxiv.org/abs/2311.04939) · MIT · 200 stars · 2023</sub>
- **[LV-Eval](https://github.com/infinigence/LVEval)** - Five length levels up to 256k with confusing facts inserted and keyword replacement to defeat memorisation.  <br><sub>[paper](https://arxiv.org/abs/2402.05136) · MIT · 78 stars · 2024</sub>
- **[Michelangelo](https://arxiv.org/abs/2409.12640)** - DeepMind's synthetic long-context benchmark measuring reasoning beyond retrieval via latent structure queries.  <br><sub>2024</sub>
- **[MM-NIAH](https://github.com/OpenGVLab/MM-NIAH)** - Comprehensive benchmark for long multimodal document comprehension with retrieval, counting and reasoning needles.  <br><sub>[paper](https://arxiv.org/abs/2406.07230) · 129 stars · 2024</sub>
- **[MMLongBench-Doc](https://github.com/mayubo2333/MMLongBench-Doc)** - Long-document understanding benchmark averaging 47 pages per document with cross-page evidence requirements.  <br><sub>[paper](https://arxiv.org/abs/2407.01523) · Apache-2.0 · 156 stars · 2024</sub>
- **[MMNeedle](https://github.com/Wang-ML-Lab/multimodal-needle-in-a-haystack)** - Needle-in-a-haystack evaluation for multimodal LLMs using stitched image grids as the haystack.  <br><sub>[paper](https://arxiv.org/abs/2406.11230) · [site](https://mmneedle.github.io/) · MIT · 57 stars · 2024</sub>
- **[Needle In A Haystack](https://github.com/gkamradt/needle-in-a-haystack)** - The original pressure test that hides a fact at varying depths in a long context and asks the model to retrieve it.  <br><sub>2.4k stars · 2023</sub>
- **[NoLiMa](https://github.com/adobe-research/NoLiMa)** - Needle-style test with the lexical overlap removed, so the model must associate rather than string-match.  <br><sub>[paper](https://arxiv.org/abs/2502.05167) · 201 stars · 2025</sub>
- **[RULER](https://github.com/NVIDIA/RULER)** - NVIDIA's synthetic long-context benchmark with configurable sequence length, showing effective context is far below claimed.  <br><sub>[paper](https://arxiv.org/abs/2404.06654) · Apache-2.0 · 1.6k stars · 2024</sub>
- **[SCROLLS](https://github.com/tau-nlp/scrolls)** - Standardised suite of long-document summarisation, QA and NLI tasks that predates and underpins ZeroSCROLLS.  <br><sub>[paper](https://arxiv.org/abs/2201.03533) · MIT · 69 stars · 2022</sub>
- **[U-NIAH](https://github.com/Tongji-KGLLM/U-NIAH)** `unmaintained` - Unified framework systematically comparing needle-in-a-haystack variants against RAG under matched conditions.  <br><sub>[paper](https://arxiv.org/abs/2503.00353) · 7 stars · 2025</sub>
- **[ZeroSCROLLS](https://github.com/tau-nlp/zero_scrolls)** - Zero-shot long-text understanding benchmark covering summarisation, QA and aggregation over long inputs.  <br><sub>[paper](https://arxiv.org/abs/2305.14196) · MIT · 22 stars · 2023</sub>

### Multimodal & document RAG

- **[ChartQA](https://github.com/vis-nlp/ChartQA)** - QA over charts requiring visual and logical reasoning, a common failure point for document RAG on reports.  <br><sub>[paper](https://arxiv.org/abs/2203.10244) · GPL-3.0 · 261 stars · 2022</sub>
- **[CRAG-MM](https://www.aicrowd.com/challenges/meta-crag-mm-challenge-2025)** - Meta's multimodal, multi-turn extension of CRAG built around wearable-device image queries.  <br><sub>2025</sub>
- **[DocVQA](https://www.docvqa.org)** - Foundational document visual question answering dataset over scanned document images.  <br><sub>[paper](https://arxiv.org/abs/2007.00398) · 2020</sub>
- **[DUDE](https://arxiv.org/abs/2305.08455)** - Multi-domain, multi-page document understanding benchmark spanning diverse document types and eras.  <br><sub>2023</sub>
- **[Encyclopedic-VQA](https://arxiv.org/abs/2306.09224)** - Large visual QA dataset with controlled Wikipedia evidence, explicitly designed to evaluate multimodal retrieval.  <br><sub>2023</sub>
- **[InfographicVQA](https://www.docvqa.org/datasets/infographicvqa)** - QA over infographics combining layout, text and graphics, testing parsing of visually dense pages.  <br><sub>[paper](https://arxiv.org/abs/2104.12756) · 2021</sub>
- **[InfoSeek](https://github.com/open-vision-language/infoseek)** - Visual questions requiring fine-grained external knowledge that vision-language models cannot answer from parameters alone.  <br><sub>[paper](https://arxiv.org/abs/2302.11713) · Apache-2.0 · 81 stars · 2023</sub>
- **[M2KR / PreFLMR](https://github.com/LinWeizheDragon/FLMR)** - Multi-task multimodal knowledge retrieval benchmark released with the PreFLMR late-interaction retriever.  <br><sub>[paper](https://arxiv.org/abs/2402.08327) · 108 stars · 2024</sub>
- **[M3DocRAG](https://arxiv.org/abs/2411.04952)** - Multi-modal, multi-page, multi-document RAG evaluation over large document collections.  <br><sub>2024</sub>
- **[MMDocRAG](https://arxiv.org/abs/2505.16470)** - Benchmark for multimodal document RAG requiring answers that interleave text and cited visual evidence.  <br><sub>2025</sub>
- **[MMSearch](https://github.com/CaraJ7/MMSearch)** - Benchmark for multimodal AI search engines, scoring requery, rerank and summarisation stages separately.  <br><sub>[paper](https://arxiv.org/abs/2409.12959) · MIT · 495 stars · 2024</sub>
- **[MP-DocVQA](https://github.com/rubenpt91/MP-DocVQA-Framework)** - Multi-page extension of DocVQA where the model must first locate the right page in a document.  <br><sub>[paper](https://arxiv.org/abs/2212.05935) · MIT · 72 stars · 2023</sub>
- **[MRAG-Bench](https://github.com/mragbench/MRAG-Bench)** - Vision-centric benchmark testing when image retrieval helps more than text retrieval for multimodal models.  <br><sub>[paper](https://arxiv.org/abs/2410.08182) · 63 stars · 2024</sub>
- **[OHR-Bench](https://github.com/opendatalab/OHR-Bench)** - Isolates how OCR noise cascades into retrieval and generation, with semantic and formatting noise injected separately.  <br><sub>[paper](https://arxiv.org/abs/2412.02592) · 107 stars · 2024</sub>
- **[REAL-MM-RAG](https://arxiv.org/abs/2502.12342)** - IBM's real-world multimodal retrieval benchmark with rephrased queries to test beyond keyword matching.  <br><sub>2025</sub>
- **[SlideVQA](https://github.com/nttmdlab-nlp/SlideVQA)** - Multi-hop QA over slide decks, requiring evidence selection across multiple slides before answering.  <br><sub>[paper](https://arxiv.org/abs/2301.04883) · 106 stars · 2023</sub>
- **[UniDoc-Bench](https://arxiv.org/abs/2510.03663)** - Unified benchmark comparing text-only, image-only and multimodal RAG pipelines on the same document corpus.  <br><sub>2025</sub>
- **[VDocRAG](https://github.com/nttmdlab-nlp/VDocRAG)** - Framework and OpenDocVQA benchmark for RAG over visually rich documents kept in their original image form.  <br><sub>[paper](https://arxiv.org/abs/2504.09795) · 67 stars · 2025</sub>
- **[ViDoRe](https://github.com/illuin-tech/vidore-benchmark)** - Visual document retrieval benchmark released with ColPali, scoring retrieval directly over page images instead of parsed text.  <br><sub>[paper](https://arxiv.org/abs/2407.01449) · [site](https://huggingface.co/spaces/vidore/vidore-leaderboard) · MIT · 278 stars · 2024</sub>
- **[VisRAG](https://github.com/OpenBMB/VisRAG)** - Vision-language RAG pipeline and evaluation that embeds document pages as images to avoid parsing loss.  <br><sub>[paper](https://arxiv.org/abs/2410.10594) · Apache-2.0 · 980 stars · 2024</sub>
- **[Visual-RAG](https://arxiv.org/abs/2502.16636)** - Benchmark requiring visual knowledge retrieval to answer questions that text evidence alone cannot resolve.  <br><sub>2025</sub>
- **[WebQA](https://github.com/WebQnA/WebQA)** - Multimodal multi-hop QA requiring retrieval and aggregation across both images and text snippets.  <br><sub>[paper](https://arxiv.org/abs/2109.00590) · CC0-1.0 · 68 stars · 2022</sub>

### Document parsing & chunking

- **[DocLayNet](https://github.com/DS4SD/DocLayNet)** - Human-annotated document layout dataset across six document categories, the reference set for layout detection.  <br><sub>[paper](https://arxiv.org/abs/2206.01062) · 456 stars · 2022</sub>
- **[OmniDocBench](https://github.com/opendatalab/OmniDocBench)** - Benchmark for document parsing and PDF extraction across nine document types with fine-grained annotations.  <br><sub>[paper](https://arxiv.org/abs/2412.07626) · Apache-2.0 · 2k stars · 2024</sub>

### Multi-turn & conversational

- **[BEGIN](https://github.com/google/BEGIN-dataset)** `archived` - Benchmark for evaluating groundedness in knowledge-grounded dialogue with a three-way attributability taxonomy.  <br><sub>[paper](https://arxiv.org/abs/2105.00071) · 39 stars · 2021</sub>
- **[CoQA](https://stanfordnlp.github.io/coqa/)** - Conversational QA dataset with 127k questions whose answers depend on prior dialogue turns.  <br><sub>[paper](https://arxiv.org/abs/1808.07042) · 2018</sub>
- **[DialFact](https://github.com/salesforce/DialFact)** - Fact verification for dialogue, handling colloquial and elliptical claims that standard fact-checkers mishandle.  <br><sub>[paper](https://arxiv.org/abs/2110.08222) · BSD-3-Clause · 41 stars · 2022</sub>
- **[FaithDial](https://github.com/McGill-NLP/FaithDial)** - Hallucination-free dialogue benchmark built by editing unfaithful responses, the reference set for grounded conversational RAG.  <br><sub>[paper](https://arxiv.org/abs/2204.10757) · MIT · 51 stars · 2022</sub>
- **[MTRAG](https://github.com/IBM/mt-rag-benchmark)** - IBM's human-generated multi-turn RAG benchmark with 110 conversations across four corpora and unanswerable turns.  <br><sub>[paper](https://arxiv.org/abs/2501.03468) · Apache-2.0 · 152 stars · 2025</sub>
- **[MultiDoc2Dial](https://github.com/IBM/multidoc2dial)** `archived` - Goal-oriented dialogue grounded in multiple documents, requiring retrieval to follow topic shifts across sources.  <br><sub>[paper](https://arxiv.org/abs/2109.12595) · Apache-2.0 · 72 stars · 2021</sub>
- **[Q^2](https://github.com/orhonovich/q-squared)** - Question-generation-and-answering metric for factual consistency in knowledge-grounded dialogue.  <br><sub>[paper](https://arxiv.org/abs/2104.08202) · Apache-2.0 · 30 stars · 2021</sub>
- **[QReCC](https://github.com/apple/ml-qrecc)** - Open-domain conversational QA dataset built to test question rewriting and retrieval over dialogue history.  <br><sub>[paper](https://arxiv.org/abs/2010.04898) · Apache-2.0 · 166 stars · 2021</sub>
- **[QuAC](https://quac.ai)** - Information-seeking dialogue dataset where the questioner cannot see the evidence passage.  <br><sub>[paper](https://arxiv.org/abs/1808.07036) · 2018</sub>
- **[RAD-Bench](https://github.com/mtkresearch/RAD-Bench)** - Evaluates whether models keep following evolving instructions across multi-turn retrieval-augmented dialogue.  <br><sub>[paper](https://arxiv.org/abs/2409.12558) · Apache-2.0 · 8 stars · 2024</sub>
- **[TopiOCQA](https://github.com/McGill-NLP/topiocqa)** - Open-domain conversational QA with topic switching, requiring retrieval to track a moving conversational focus.  <br><sub>[paper](https://arxiv.org/abs/2110.00768) · 58 stars · 2021</sub>
- **[TREC CAsT](https://github.com/daltonj/treccastweb)** - The foundational TREC track for conversational passage retrieval with human-resolved query rewrites.  <br><sub>MIT · 89 stars · 2019</sub>
- **[TREC iKAT](https://github.com/irlabamsterdam/iKAT)** - Successor to CAsT adding personalisation via user profiles, testing retrieval that must account for who is asking.  <br><sub>[site](https://www.trecikat.com) · MIT · 21 stars · 2023</sub>

### Structured & tabular RAG

- **[BIRD](https://github.com/AlibabaResearch/DAMO-ConvAI)** - Large-scale text-to-SQL benchmark on dirty real-world databases, scoring execution accuracy and query efficiency.  <br><sub>[paper](https://arxiv.org/abs/2305.03111) · [site](https://bird-bench.github.io) · MIT · 1.6k stars · 2023</sub>
- **[FeTaQA](https://github.com/Yale-LILY/FeTaQA)** - Free-form table QA requiring generated sentences rather than extracted cells, closer to real RAG output.  <br><sub>[paper](https://arxiv.org/abs/2104.00369) · CC-BY-SA-4.0 · 90 stars · 2021</sub>
- **[HybridQA](https://github.com/wenhuchen/HybridQA)** - QA requiring reasoning that hops between a table and its linked free-text passages.  <br><sub>[paper](https://arxiv.org/abs/2004.07347) · MIT · 250 stars · 2020</sub>
- **[MultiHiertt](https://github.com/psunlpgroup/MultiHiertt)** - Multi-hop reasoning over documents containing multiple hierarchical tables plus surrounding text.  <br><sub>[paper](https://arxiv.org/abs/2206.01347) · MIT · 55 stars · 2022</sub>
- **[OTT-QA](https://github.com/wenhuchen/OTT-QA)** - Open-domain QA requiring retrieval and joint reasoning over both tables and text across Wikipedia.  <br><sub>[paper](https://arxiv.org/abs/2010.10439) · MIT · 164 stars · 2021</sub>
- **[Spider](https://github.com/taoyds/spider)** - Cross-domain text-to-SQL benchmark, the standard evaluation for natural-language querying of databases.  <br><sub>[paper](https://arxiv.org/abs/1809.08887) · [site](https://yale-lily.github.io/spider) · Apache-2.0 · 1.1k stars · 2018</sub>
- **[Spider 2.0](https://github.com/xlang-ai/Spider2)** - Enterprise-scale text-to-SQL over real data warehouses with thousands of columns, far harder than original Spider.  <br><sub>[paper](https://arxiv.org/abs/2411.07763) · MIT · 861 stars · 2024</sub>
- **[TabFact](https://github.com/wenhuchen/Table-Fact-Checking)** - Fact verification against tables, testing whether a claim is entailed or refuted by structured evidence.  <br><sub>[paper](https://arxiv.org/abs/1909.02164) · MIT · 415 stars · 2019</sub>
- **[TAT-QA](https://github.com/NExTplusplus/TAT-QA)** - QA over hybrid tabular and textual content from financial reports, requiring joint table-text reasoning.  <br><sub>[paper](https://arxiv.org/abs/2105.07624) · MIT · 138 stars · 2021</sub>
- **[WikiTableQuestions](https://github.com/ppasupat/WikiTableQuestions)** - Complex questions over semi-structured Wikipedia tables, the classic table-QA evaluation set.  <br><sub>[paper](https://arxiv.org/abs/1508.00305) · CC-BY-SA-4.0 · 189 stars · 2015</sub>

### Graph & structured RAG

- **[GrailQA](https://github.com/dki-lab/GrailQA)** - Knowledge-base QA explicitly testing i.i.d., compositional and zero-shot generalisation over Freebase.  <br><sub>[paper](https://arxiv.org/abs/2011.07743) · Apache-2.0 · 111 stars · 2021</sub>
- **[GraphRAG-Bench](https://github.com/GraphRAG-Bench/GraphRAG-Benchmark)** - Benchmark isolating when graph-based retrieval genuinely beats standard RAG on hierarchical reasoning tasks.  <br><sub>[paper](https://arxiv.org/abs/2506.02404) · MIT · 485 stars · 2025</sub>
- **[KQA Pro](https://github.com/shijx12/KQAPro_Baselines)** - Complex knowledge-base QA with explicit compositional reasoning programs attached to each question.  <br><sub>[paper](https://arxiv.org/abs/2007.03875) · MIT · 138 stars · 2022</sub>
- **[STaRK](https://github.com/snap-stanford/stark)** - Retrieval benchmark over semi-structured knowledge bases combining textual and relational query requirements.  <br><sub>[paper](https://arxiv.org/abs/2404.13207) · MIT · 335 stars · 2024</sub>

### Agentic & tool-use retrieval

- **[AgentBench](https://github.com/THUDM/AgentBench)** - Multi-environment benchmark evaluating LLMs as agents across OS, database, knowledge-graph and web tasks.  <br><sub>[paper](https://arxiv.org/abs/2308.03688) · Apache-2.0 · 3.7k stars · 2023</sub>
- **[AssistantBench](https://github.com/oriyor/assistantbench)** - Benchmark of realistic, time-consuming web tasks whose answers require navigating many live pages.  <br><sub>[paper](https://arxiv.org/abs/2407.15711) · 72 stars · 2024</sub>
- **[BrowseComp](https://github.com/openai/simple-evals)** - OpenAI benchmark of hard-to-find facts that require persistent, creative browsing to locate.  <br><sub>[paper](https://arxiv.org/abs/2504.12516) · MIT · 4.6k stars · 2025</sub>
- **[BrowseComp-ZH](https://github.com/PALIN2018/BrowseComp-ZH)** - Chinese-web counterpart to BrowseComp, testing multi-hop browsing over a different search ecosystem.  <br><sub>[paper](https://arxiv.org/abs/2504.19314) · 161 stars · 2025</sub>
- **[DeepResearch Bench](https://github.com/Ayanami0730/deep_research_bench)** - Benchmark for deep-research agents scoring report quality alongside citation accuracy and retrieval coverage.  <br><sub>[paper](https://arxiv.org/abs/2506.11763) · Apache-2.0 · 817 stars · 2025</sub>
- **[DeepResearchGym](https://www.deepresearchgym.ai)** - Free, reproducible sandbox with a frozen search API so deep-research agents can be compared without live-web drift.  <br><sub>[paper](https://arxiv.org/abs/2505.19253) · 2025</sub>
- **[GAIA](https://huggingface.co/spaces/gaia-benchmark/leaderboard)** - General AI assistant benchmark whose questions need web browsing, tool use and multi-step reasoning to solve.  <br><sub>[paper](https://arxiv.org/abs/2311.12983) · 2023</sub>
- **[Humanity's Last Exam](https://github.com/centerforaisafety/hle)** - Expert-written frontier exam at the limit of closed-book knowledge, now a standard target for deep-research agents.  <br><sub>[paper](https://arxiv.org/abs/2501.14249) · [site](https://lastexam.ai) · MIT · 1.7k stars · 2025</sub>
- **[MC-Search](https://arxiv.org/abs/2603.00873)** - First agentic multimodal RAG benchmark with step-wise annotated reasoning chains and process-level retrieval and planning metrics.  <br><sub>2026</sub>
- **[Mind2Web](https://github.com/OSU-NLP-Group/Mind2Web)** - Generalist web-agent benchmark over 2000 tasks on 137 real websites, testing transfer to unseen domains.  <br><sub>[paper](https://arxiv.org/abs/2306.06070) · MIT · 1k stars · 2023</sub>
- **[RAGCap-Bench](https://arxiv.org/abs/2510.13910)** - Capability-oriented benchmark scoring the intermediate planning and reasoning steps inside agentic RAG rather than only final answers.  <br><sub>2025</sub>
- **[RAGSearch](https://arxiv.org/abs/2604.09666)** - Benchmark treating dense RAG and GraphRAG as interchangeable backends to compare retrieval infrastructure under agentic search.  <br><sub>2026</sub>
- **[tau-bench](https://github.com/sierra-research/tau-bench)** - Sierra's benchmark for tool-agent-user interaction, measuring reliability across repeated trials with pass^k.  <br><sub>[paper](https://arxiv.org/abs/2406.12045) · MIT · 1.4k stars · 2024</sub>
- **[tau2-bench](https://github.com/sierra-research/tau2-bench)** - Successor to tau-bench modelling the user as a second agent with their own tools, testing genuine dual-control dialogue.  <br><sub>[paper](https://arxiv.org/abs/2506.07982) · MIT · 1.9k stars · 2025</sub>
- **[ToolBench](https://github.com/OpenBMB/ToolBench)** - Large-scale tool-use benchmark over 16000 real APIs, including an API retrieval step before invocation.  <br><sub>[paper](https://arxiv.org/abs/2307.16789) · Apache-2.0 · 5.7k stars · 2023</sub>
- **[VisualWebArena](https://github.com/web-arena-x/visualwebarena)** - Visually grounded extension of WebArena where tasks cannot be solved from the DOM text alone.  <br><sub>[paper](https://arxiv.org/abs/2401.13649) · MIT · 485 stars · 2024</sub>
- **[WebArena](https://github.com/web-arena-x/webarena)** - Realistic self-hosted web environment for evaluating agents on long-horizon browsing and task completion.  <br><sub>[paper](https://arxiv.org/abs/2307.13854) · [site](https://webarena.dev) · Apache-2.0 · 1.6k stars · 2023</sub>
- **[WebVoyager](https://github.com/MinorJerry/WebVoyager)** - End-to-end web agent benchmark on live websites with multimodal screenshots and automatic answer judging.  <br><sub>[paper](https://arxiv.org/abs/2401.13919) · Apache-2.0 · 1.1k stars · 2024</sub>
- **[WebWalkerQA](https://github.com/Alibaba-NLP/DeepResearch)** - Benchmark for deep, multi-page web traversal where answers sit several clicks below the landing page.  <br><sub>[paper](https://arxiv.org/abs/2501.07572) · Apache-2.0 · 19.9k stars · 2025</sub>

### Faithfulness & hallucination

- **[AggreFact](https://github.com/Liyan06/AggreFact)** - Unified factual-consistency benchmark that stratifies by model generation era, revealing metrics that only work on old systems.  <br><sub>[paper](https://arxiv.org/abs/2205.12854) · 28 stars · 2022</sub>
- **[ANAH](https://github.com/open-compass/ANAH)** - Analytical annotation dataset providing sentence-level hallucination types and corrections for fine-grained detector training.  <br><sub>[paper](https://arxiv.org/abs/2405.20315) · Apache-2.0 · 67 stars · 2024</sub>
- **[FActScore](https://github.com/shmsw25/FActScore)** - Decomposes long-form generations into atomic facts and scores the percentage supported by a knowledge source.  <br><sub>[paper](https://arxiv.org/abs/2305.14251) · MIT · 457 stars · 2023</sub>
- **[FaithBench](https://github.com/vectara/FaithBench)** - Vectara's summarisation hallucination benchmark built from cases where existing detectors disagree, annotated by humans.  <br><sub>[paper](https://arxiv.org/abs/2410.13210) · 17 stars · 2024</sub>
- **[FaithEval](https://github.com/SalesforceAIResearch/FaithEval)** - Tests contextual faithfulness under unanswerable, inconsistent and counterfactual contexts across 4.9k problems.  <br><sub>[paper](https://arxiv.org/abs/2410.03727) · Apache-2.0 · 64 stars · 2024</sub>
- **[FELM](https://github.com/hkust-nlp/felm)** - Fine-grained factuality benchmark with segment-level annotations across world knowledge, science, maths and reasoning.  <br><sub>[paper](https://arxiv.org/abs/2310.00741) · 65 stars · 2023</sub>
- **[FRANK](https://github.com/artidoro/frank)** - Typology of factual errors in summarisation with human annotations, enabling error-type-level metric diagnosis.  <br><sub>[paper](https://arxiv.org/abs/2104.13346) · MIT · 61 stars · 2021</sub>
- **[HalluLens](https://github.com/facebookresearch/HalluLens)** - Meta's hallucination benchmark separating extrinsic from intrinsic hallucination with a clear taxonomy and dynamic test generation.  <br><sub>[paper](https://arxiv.org/abs/2504.17550) · 84 stars · 2025</sub>
- **[HaluBench](https://huggingface.co/datasets/PatronusAI/HaluBench)** - Patronus AI's 15k-sample hallucination benchmark spanning finance, medicine and general RAG contexts.  <br><sub>[paper](https://arxiv.org/abs/2407.08488) · 2024</sub>
- **[HaluEval](https://github.com/RUCAIBox/HaluEval)** - 35k hallucinated and correct samples across QA, dialogue and summarisation for evaluating hallucination recognition.  <br><sub>[paper](https://arxiv.org/abs/2305.11747) · MIT · 596 stars · 2023</sub>
- **[RAGTruth](https://github.com/ParticleMedia/RAGTruth)** - Word-level hallucination annotations over ~18k RAG responses, enabling span-level detector training and evaluation.  <br><sub>[paper](https://arxiv.org/abs/2401.00396) · MIT · 269 stars · 2024</sub>
- **[SelfCheckGPT](https://github.com/potsawee/selfcheckgpt)** - Zero-resource hallucination detection that samples multiple generations and measures self-consistency between them.  <br><sub>[paper](https://arxiv.org/abs/2303.08896) · MIT · 628 stars · 2023</sub>
- **[SummEval](https://github.com/Yale-LILY/SummEval)** - Human-annotated summarisation outputs used to test whether automatic metrics correlate with human consistency judgements.  <br><sub>[paper](https://arxiv.org/abs/2007.12626) · MIT · 414 stars · 2020</sub>
- **[TofuEval](https://github.com/amazon-science/tofueval)** - Topic-focused dialogue summarisation benchmark with expert factual-consistency annotations and error-type labels.  <br><sub>[paper](https://arxiv.org/abs/2402.13249) · MIT-0 · 32 stars · 2024</sub>
- **[TruthfulQA](https://github.com/sylinrl/TruthfulQA)** - 817 questions targeting common human misconceptions that models tend to imitate from training data.  <br><sub>[paper](https://arxiv.org/abs/2109.07958) · Apache-2.0 · 941 stars · 2021</sub>

### Attribution & citation

- **[ALCE](https://github.com/princeton-nlp/ALCE)** - The reference benchmark for citation quality, scoring generated text on citation precision and recall against retrieved passages.  <br><sub>[paper](https://arxiv.org/abs/2305.14627) · MIT · 526 stars · 2023</sub>
- **[Attributed QA](https://arxiv.org/abs/2212.08037)** - Defines and measures attributed question answering, where every answer must be paired with supporting evidence.  <br><sub>2022</sub>
- **[AttributionBench](https://github.com/OSU-NLP-Group/AttributionBench)** - Unified benchmark testing whether automatic attribution evaluators can tell supported from unsupported statements.  <br><sub>[paper](https://arxiv.org/abs/2402.15089) · 10 stars · 2024</sub>
- **[AttrScore](https://github.com/OSU-NLP-Group/AttrScore)** - Benchmark and models for automatically evaluating whether generated statements are attributable to their cited evidence.  <br><sub>[paper](https://arxiv.org/abs/2305.06311) · MIT · 56 stars · 2023</sub>
- **[ExpertQA](https://github.com/chaitanyamalaviya/ExpertQA)** - 2177 expert-written questions across 32 fields with expert-verified answers and attribution judgements.  <br><sub>[paper](https://arxiv.org/abs/2309.07852) · MIT · 139 stars · 2023</sub>
- **[FEVER](https://fever.ai)** - 185k claims labelled Supported, Refuted or NotEnoughInfo with Wikipedia sentence-level evidence, the canonical fact-verification set.  <br><sub>[paper](https://arxiv.org/abs/1803.05355) · 2018</sub>
- **[HAGRID](https://github.com/project-miracl/hagrid)** - Human-annotated dataset for generative information-seeking with attributability labels over quoted evidence.  <br><sub>[paper](https://arxiv.org/abs/2307.16883) · Apache-2.0 · 37 stars · 2023</sub>
- **[LLM-AggreFact](https://github.com/Liyan06/MiniCheck)** - Aggregated fact-verification benchmark unifying 11 grounding datasets, the standard testbed for comparing groundedness checkers.  <br><sub>[paper](https://arxiv.org/abs/2404.10774) · [site](https://huggingface.co/datasets/lytang/LLM-AggreFact) · Apache-2.0 · 218 stars · 2024</sub>
- **[LongFact](https://github.com/google-deepmind/long-form-factuality)** - 2280 long-form fact-seeking prompts across 38 topics, released with the SAFE search-based evaluator.  <br><sub>[paper](https://arxiv.org/abs/2403.18802) · 692 stars · 2024</sub>
- **[RARR](https://arxiv.org/abs/2210.08726)** - Retrofits attribution onto existing generations by researching and revising them post hoc while preserving the original text.  <br><sub>2022</sub>
- **[VeriScore](https://github.com/Yixiao-Song/VeriScore)** - Factuality metric for diverse long-form generation that extracts only verifiable claims before checking them.  <br><sub>[paper](https://arxiv.org/abs/2406.19276) · Apache-2.0 · 40 stars · 2024</sub>
- **[WiCE](https://github.com/ryokamoi/wice)** - Real-world entailment dataset over Wikipedia citations with sub-sentence claim decomposition annotations.  <br><sub>[paper](https://arxiv.org/abs/2303.01432) · 44 stars · 2023</sub>

### Robustness & noise

- **[Adaptive Chameleon or Stubborn Sloth](https://github.com/OSU-NLP-Group/LLM-Knowledge-Conflict)** - Foundational study of whether LLMs defer to external evidence or cling to parametric memory under conflict.  <br><sub>[paper](https://arxiv.org/abs/2305.13300) · Apache-2.0 · 84 stars · 2023</sub>
- **[Astute RAG](https://arxiv.org/abs/2410.07176)** - Consolidates internal model knowledge with retrieved passages to survive imperfect retrieval and knowledge conflict.  <br><sub>2024</sub>
- **[ClashEval](https://github.com/kevinwu23/StanfordClashEval)** - Measures whether models defer to retrieved context or their own priors when the two conflict, across six domains.  <br><sub>[paper](https://arxiv.org/abs/2404.10198) · 38 stars · 2024</sub>
- **[ConflictBank](https://github.com/zhaochen0110/conflictbank)** - Large-scale benchmark systematically covering misinformation, temporal and semantic knowledge conflicts.  <br><sub>[paper](https://arxiv.org/abs/2408.12076) · 72 stars · 2024</sub>
- **[NoiserBench](https://github.com/jinyangwu/NoiserBench)** - Analyses seven distinct noise types in retrieved context and shows some noise is unexpectedly beneficial.  <br><sub>[paper](https://arxiv.org/abs/2408.13533) · MIT · 7 stars · 2024</sub>
- **[QE-RAG](https://arxiv.org/abs/2504.04062)** - Robustness benchmark for query entry errors such as typos and truncations that real users actually produce.  <br><sub>2025</sub>
- **[RAAT](https://github.com/calubkk/RAAT)** - Adaptive adversarial training against a taxonomy of retrieval noise types, with a matching noise-robustness evaluation.  <br><sub>[paper](https://arxiv.org/abs/2405.20978) · 44 stars · 2024</sub>
- **[RAGuard](https://arxiv.org/abs/2502.16101)** - Fact-checking benchmark measuring RAG robustness when the retrieved pool contains genuinely misleading real-world content.  <br><sub>2025</sub>
- **[RECALL](https://arxiv.org/abs/2311.08147)** - Benchmark measuring LLM robustness when retrieved external knowledge has been deliberately corrupted.  <br><sub>2023</sub>
- **[ReEval](https://github.com/CogComp/ReEval-LLM-Hallucination)** `unmaintained` - LLM-based prompt-perturbation framework that generates counterfactual and unanswerable evidence to expose hallucination.  <br><sub>[paper](https://arxiv.org/abs/2310.12516) · 2 stars · 2023</sub>
- **[RGB](https://github.com/chen700564/RGB)** - Stress-tests four RAG abilities: noise robustness, negative rejection, information integration and counterfactual robustness.  <br><sub>[paper](https://arxiv.org/abs/2309.01431) · 375 stars · 2023</sub>

### Security & adversarial

- **[AgentDojo](https://github.com/ethz-spylab/agentdojo)** - Dynamic environment measuring whether tool-using agents resist prompt injection while still completing tasks.  <br><sub>[paper](https://arxiv.org/abs/2406.13352) · MIT · 780 stars · 2024</sub>
- **[AgentHarm](https://huggingface.co/datasets/ai-safety-institute/AgentHarm)** - Measures harmfulness of tool-using agents, where a jailbroken agent must still complete a multi-step malicious task.  <br><sub>[paper](https://arxiv.org/abs/2410.09024) · 2024</sub>
- **[AgentPoison](https://github.com/AI-secure/AgentPoison)** - Poisons an agent's long-term memory or RAG knowledge base so retrieval reliably surfaces the attacker's payload.  <br><sub>[paper](https://arxiv.org/abs/2407.12784) · MIT · 240 stars · 2024</sub>
- **[BadRAG](https://arxiv.org/abs/2406.00083)** - Identifies retrieval-side vulnerabilities where adversarial passages are engineered to be retrieved for targeted queries.  <br><sub>2024</sub>
- **[BIPIA](https://github.com/microsoft/BIPIA)** - Microsoft benchmark for indirect prompt injection, where malicious instructions arrive inside retrieved content.  <br><sub>[paper](https://arxiv.org/abs/2312.14197) · 155 stars · 2023</sub>
- **[ConfusedPilot](https://arxiv.org/abs/2408.04870)** - Documents how RAG-based enterprise copilots can be manipulated and leak data across permission boundaries.  <br><sub>2024</sub>
- **[Corpus Poisoning](https://github.com/princeton-nlp/corpus-poisoning)** - Shows a handful of adversarial passages inserted into a corpus can be retrieved for a broad range of unseen queries.  <br><sub>[paper](https://arxiv.org/abs/2310.19156) · MIT · 51 stars · 2023</sub>
- **[GARAG](https://github.com/zomss/GARAG)** - Adversarial framework injecting realistic low-level typos into documents to test joint retriever-reader robustness.  <br><sub>[paper](https://arxiv.org/abs/2404.13948) · 9 stars · 2024</sub>
- **[HarmBench](https://github.com/centerforaisafety/HarmBench)** - Standardised evaluation framework for automated red-teaming, comparing attacks and defences on equal footing.  <br><sub>[paper](https://arxiv.org/abs/2402.04249) · [site](https://www.harmbench.org) · MIT · 1k stars · 2024</sub>
- **[HijackRAG](https://arxiv.org/abs/2410.22832)** - Hijacking attack that manipulates retrieved passages to redirect a RAG system onto attacker-chosen answers.  <br><sub>2024</sub>
- **[InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent)** - Benchmark for indirect prompt injection against tool-integrated agents across 17 user tools and 62 attacker tools.  <br><sub>[paper](https://arxiv.org/abs/2403.02691) · MIT · 164 stars · 2024</sub>
- **[JailbreakBench](https://github.com/JailbreakBench/jailbreakbench)** - Open benchmark with a versioned jailbreak artefact repository and a reproducible leaderboard.  <br><sub>[paper](https://arxiv.org/abs/2404.01318) · [site](https://jailbreakbench.github.io) · MIT · 660 stars · 2024</sub>
- **[Machine Against the RAG](https://arxiv.org/abs/2406.05870)** - Jamming attacks that block a RAG system from answering by inserting a single adversarial blocker document.  <br><sub>2024</sub>
- **[Phantom](https://arxiv.org/abs/2405.20485)** - Single-document poisoning attack that triggers denial of service or biased output only for chosen query triggers.  <br><sub>2024</sub>
- **[PoisonedRAG](https://github.com/sleeepeer/PoisonedRAG)** - The first knowledge-corruption attack on RAG, injecting a handful of texts into the corpus to control answers.  <br><sub>[paper](https://arxiv.org/abs/2402.07867) · MIT · 298 stars · 2024</sub>
- **[SafeRAG](https://github.com/IAAR-Shanghai/SafeRAG)** - Security benchmark covering noise, conflict, toxicity and denial-of-service attack surfaces in RAG pipelines.  <br><sub>[paper](https://arxiv.org/abs/2501.18636) · 64 stars · 2025</sub>
- **[TrojanRAG](https://arxiv.org/abs/2405.13401)** - Backdoor attack that turns the retriever itself into the trigger mechanism for joint backdoor injection.  <br><sub>2024</sub>

### Privacy & leakage

- **[Privacy leakage in RAG](https://github.com/phycholosogy/RAG-privacy)** - Shows retrieval datastores can be extracted verbatim through crafted prompts, quantifying RAG privacy risk.  <br><sub>[paper](https://arxiv.org/abs/2402.16893) · 69 stars · 2024</sub>
- **[RAG membership inference](https://arxiv.org/abs/2405.20446)** - Membership inference attacks that determine whether a specific document sits in a RAG knowledge base.  <br><sub>2024</sub>
- **[RAG-Thief](https://arxiv.org/abs/2411.14110)** - Agent-based extraction attack that scalably recovers private documents from a deployed RAG knowledge base.  <br><sub>2024</sub>

### Fairness & bias

- **[Attribution Bias in Generator-Aware RAG](https://arxiv.org/abs/2410.12380)** - Measures whether RAG systems attribute claims to sources unevenly depending on the generator and source identity.  <br><sub>2024</sub>
- **[BBQ](https://github.com/nyu-mll/BBQ)** - Question-answering bias benchmark across nine social dimensions, measuring reliance on stereotypes under ambiguity.  <br><sub>[paper](https://arxiv.org/abs/2110.08193) · CC-BY-4.0 · 149 stars · 2021</sub>
- **[CBBQ](https://github.com/YFHuangxxxx/CBBQ)** - Chinese bias benchmark curated with human-AI collaboration across culturally specific social categories.  <br><sub>[paper](https://arxiv.org/abs/2306.16244) · 31 stars · 2023</sub>
- **[Does RAG Introduce Unfairness in LLMs?](https://arxiv.org/abs/2409.19804)** - Fairness evaluation framework for RAG using scenario-based questions, finding fairness gaps persist in both retrieval and generation stages.  <br><sub>2024</sub>

### Freshness & temporal

- **[ComplexTempQA](https://github.com/DataScienceUIBK/ComplexTempQA)** - Large-scale temporal QA dataset with comparison, counting and cross-period reasoning over decades of Wikipedia.  <br><sub>[paper](https://arxiv.org/abs/2406.04866) · CC0-1.0 · 12 stars · 2024</sub>
- **[DRAGON](https://github.com/RussianNLP/DRAGON)** - First dynamic RAG benchmark for Russian, built on a continuously updated news corpus with knowledge-graph-driven question generation.  <br><sub>[paper](https://arxiv.org/abs/2507.05713) · MIT · 33 stars · 2025</sub>
- **[FreshQA](https://github.com/freshllms/freshqa)** - Dynamic QA benchmark with fast-changing and false-premise questions, refreshed regularly to resist memorisation.  <br><sub>[paper](https://arxiv.org/abs/2310.03214) · Apache-2.0 · 402 stars · 2023</sub>
- **[RealTime QA](https://github.com/realtimeqa/realtimeqa_public)** - Open-domain QA platform that announces new questions on a regular schedule to test real-time knowledge.  <br><sub>[paper](https://arxiv.org/abs/2207.13332) · 87 stars · 2022</sub>
- **[StreamingQA](https://github.com/google-deepmind/streamingqa)** - Tests whether models can adapt to a continuously updating news corpus and answer time-stamped questions correctly.  <br><sub>[paper](https://arxiv.org/abs/2205.11388) · Apache-2.0 · 51 stars · 2022</sub>
- **[TimeQA](https://github.com/wenhuchen/Time-Sensitive-QA)** - Time-sensitive questions whose correct answer depends on the specified time period, testing temporal reasoning in retrieval.  <br><sub>[paper](https://arxiv.org/abs/2108.06314) · BSD-3-Clause · 77 stars · 2021</sub>

### Multilingual

- **[BordIRlines](https://github.com/manestay/bordIRlines)** - Tests how retrieval language and source geography shift RAG answers on geopolitically contested questions.  <br><sub>[paper](https://arxiv.org/abs/2410.01171) · MIT · 1 stars · 2024</sub>
- **[C-MTEB](https://github.com/FlagOpen/FlagEmbedding/tree/master/research/C_MTEB)** - Chinese massive text embedding benchmark released with BGE, the standard for Chinese retrieval models.  <br><sub>[paper](https://arxiv.org/abs/2309.07597) · MIT · 12.1k stars · 2023</sub>
- **[Mintaka](https://github.com/amazon-science/mintaka)** - Complex, multilingual, naturally elicited QA over Wikidata in 8 languages with 8 question complexity types.  <br><sub>[paper](https://arxiv.org/abs/2210.01613) · CC-BY-4.0 · 119 stars · 2022</sub>
- **[MKQA](https://github.com/apple/ml-mkqa)** - Open-domain QA with 10k question-answer pairs aligned across 26 typologically diverse languages.  <br><sub>[paper](https://arxiv.org/abs/2007.15207) · Apache-2.0 · 196 stars · 2020</sub>
- **[MLQA](https://github.com/facebookresearch/MLQA)** `archived` - Multilingual extractive QA evaluation set with parallel instances across seven languages.  <br><sub>[paper](https://arxiv.org/abs/1910.07475) · 311 stars · 2019</sub>
- **[Mr. TyDi](https://github.com/castorini/mr.tydi)** - Multilingual dense retrieval benchmark across 11 typologically diverse languages, built from TyDi QA.  <br><sub>[paper](https://arxiv.org/abs/2108.08787) · Apache-2.0 · 83 stars · 2021</sub>
- **[NoMIRACL](https://github.com/project-miracl/nomiracl)** - Measures multilingual RAG hallucination by testing whether models abstain when no relevant passage exists, across 18 languages.  <br><sub>[paper](https://arxiv.org/abs/2312.11361) · Apache-2.0 · 27 stars · 2023</sub>
- **[SWIM-IR](https://github.com/google-research-datasets/swim-ir)** `archived` - Large synthetic multilingual retrieval training and evaluation set covering 33 languages.  <br><sub>[paper](https://arxiv.org/abs/2311.05800) · 50 stars · 2023</sub>
- **[TyDi QA](https://github.com/google-research-datasets/tydiqa)** `archived` - Typologically diverse QA across 11 languages, written without translation to avoid translationese artefacts.  <br><sub>[paper](https://arxiv.org/abs/2003.05002) · Apache-2.0 · 319 stars · 2020</sub>
- **[XOR-TyDi QA](https://github.com/AkariAsai/XORQA)** - Cross-lingual open-retrieval QA where answers must be retrieved from a language different from the question.  <br><sub>[paper](https://arxiv.org/abs/2010.11856) · MIT · 80 stars · 2021</sub>
- **[XQuAD](https://github.com/google-deepmind/xquad)** - Cross-lingual extractive QA with parallel translations of SQuAD across 11 languages.  <br><sub>[paper](https://arxiv.org/abs/1910.11856) · 212 stars · 2019</sub>

### Domain-specific: medical

- **[BioASQ](http://www.bioasq.org)** - Long-running biomedical semantic indexing and QA challenge with expert-curated questions and gold snippets.  <br><sub>2013</sub>
- **[HealthBench](https://github.com/openai/simple-evals)** - OpenAI's physician-written health benchmark with 5000 conversations scored against rubric criteria.  <br><sub>[paper](https://arxiv.org/abs/2505.08775) · MIT · 4.6k stars · 2025</sub>
- **[K-QA](https://github.com/Itaymanes/K-QA)** - Real patient questions with physician-decomposed ground-truth statements, scoring comprehensiveness and contradiction separately.  <br><sub>[paper](https://arxiv.org/abs/2401.14493) · MIT · 18 stars · 2024</sub>
- **[MedHallu](https://github.com/MedHallu/MedHallu)** - Medical hallucination benchmark with 10000 QA pairs and difficulty-graded hallucinated answers derived from PubMed.  <br><sub>[paper](https://arxiv.org/abs/2502.14302) · MIT · 24 stars · 2025</sub>
- **[MedMCQA](https://github.com/medmcqa/medmcqa)** - 194k medical entrance-exam questions spanning 21 subjects, used as a large-scale medical RAG testbed.  <br><sub>[paper](https://arxiv.org/abs/2203.14371) · MIT · 296 stars · 2022</sub>
- **[MedQA](https://github.com/jind11/MedQA)** - US medical licensing exam questions with a textbook corpus, the most common medical RAG retrieval target.  <br><sub>[paper](https://arxiv.org/abs/2009.13081) · MIT · 392 stars · 2020</sub>
- **[MedRGB](https://arxiv.org/abs/2411.09213)** - Tests medical RAG under sufficiency, integration and noise-robustness scenarios with injected distractors.  <br><sub>2024</sub>
- **[MIRAGE](https://github.com/gzxiong/MIRAGE)** - Medical RAG benchmark of 7663 questions across five medical QA datasets, released with the MedRAG toolkit.  <br><sub>[paper](https://arxiv.org/abs/2402.13178) · 214 stars · 2024</sub>
- **[PubMedQA](https://github.com/pubmedqa/pubmedqa)** - Biomedical QA dataset over PubMed abstracts with yes/no/maybe answers and expert annotations.  <br><sub>[paper](https://arxiv.org/abs/1909.06146) · MIT · 439 stars · 2019</sub>

### Domain-specific: legal

- **[CaseHOLD](https://github.com/reglab/casehold)** - Legal holding identification from case citations, a strong test of legal retrieval and domain transfer.  <br><sub>[paper](https://arxiv.org/abs/2104.08671) · Apache-2.0 · 95 stars · 2021</sub>
- **[CUAD](https://github.com/The-Atticus-Project/cuad)** - Expert-annotated contract review dataset with 13k clause-level annotations across 41 legal clause types.  <br><sub>[paper](https://arxiv.org/abs/2103.06268) · 548 stars · 2021</sub>
- **[LegalBench](https://github.com/HazyResearch/legalbench)** - Collaboratively built benchmark of 162 legal reasoning tasks authored by legal professionals.  <br><sub>[paper](https://arxiv.org/abs/2308.11462) · [site](https://hazyresearch.stanford.edu/legalbench/) · 629 stars · 2023</sub>
- **[LegalBench-RAG](https://github.com/zeroentropy-ai/legalbenchrag)** - Retrieval-focused legal benchmark emphasising precise extraction of the exact contract snippets that support an answer.  <br><sub>[paper](https://arxiv.org/abs/2408.10343) · MIT · 204 stars · 2024</sub>

### Domain-specific: finance

- **[ConvFinQA](https://github.com/czyssrs/ConvFinQA)** - Conversational numerical reasoning over financial reports, chaining calculations across dialogue turns.  <br><sub>[paper](https://arxiv.org/abs/2210.03849) · MIT · 126 stars · 2022</sub>
- **[DocFinQA](https://arxiv.org/abs/2401.06915)** - Long-document financial reasoning where evidence must be found in full filings rather than pre-extracted snippets.  <br><sub>2024</sub>
- **[FinanceBench](https://github.com/patronus-ai/financebench)** - Financial QA benchmark over public filings with evidence strings, designed to expose retrieval failures on real documents.  <br><sub>[paper](https://arxiv.org/abs/2311.11944) · 353 stars · 2023</sub>
- **[FinQA](https://github.com/czyssrs/FinQA)** - Numerical reasoning over financial reports combining tabular and textual evidence with executable programs.  <br><sub>[paper](https://arxiv.org/abs/2109.00122) · MIT · 387 stars · 2021</sub>

### Domain-specific: telecom

- **[TeleQnA](https://github.com/netop-team/TeleQnA)** - 10000-question telecom knowledge benchmark built from standards documents and research papers.  <br><sub>[paper](https://arxiv.org/abs/2310.15051) · MIT · 81 stars · 2023</sub>

### Domain-specific: science

- **[LAB-Bench](https://github.com/Future-House/LAB-Bench)** - Biology research tasks including literature search and figure interpretation, built to measure practical research assistance.  <br><sub>[paper](https://arxiv.org/abs/2407.10362) · CC-BY-SA-4.0 · 127 stars · 2024</sub>
- **[SciFact](https://github.com/allenai/scifact)** - Scientific claim verification with abstract-level evidence and rationale sentences, also a core BEIR task.  <br><sub>[paper](https://arxiv.org/abs/2004.14974) · 268 stars · 2020</sub>
- **[SPIQA](https://github.com/google/spiqa)** `archived` - QA over figures and tables in scientific papers, testing multimodal retrieval within research documents.  <br><sub>[paper](https://arxiv.org/abs/2407.09413) · Apache-2.0 · 76 stars · 2024</sub>

### Domain-specific: other verticals

- **[CDQA](https://github.com/Alibaba-NLP/CDQA)** - Chinese dynamic QA benchmark of questions about recent news, with samples stratified by how often the answer changes.  <br><sub>[paper](https://arxiv.org/abs/2402.19248) · 17 stars · 2024</sub>
- **[DomainRAG](https://github.com/ShootingWong/DomainRAG)** - Chinese college-admission domain benchmark testing six RAG abilities including conversational and noise-robust retrieval.  <br><sub>[paper](https://arxiv.org/abs/2406.05654) · 32 stars · 2024</sub>

### Vector search & indexing

- **[ANN-Benchmarks](https://github.com/erikbern/ann-benchmarks)** - The standard benchmark for approximate nearest neighbour libraries, plotting recall against queries per second.  <br><sub>[paper](https://arxiv.org/abs/1807.05614) · [site](https://ann-benchmarks.com) · MIT · 5.7k stars · 2018</sub>
- **[Big ANN Benchmarks](https://github.com/harsha-simhadri/big-ann-benchmarks)** - NeurIPS competition benchmark for billion-scale ANN search including filtered, streaming and sparse tracks.  <br><sub>MIT · 448 stars · 2021</sub>
- **[vector-db-benchmark](https://github.com/qdrant/vector-db-benchmark)** - Open benchmark harness comparing vector database engines on latency, throughput and recall with reproducible configs.  <br><sub>[site](https://qdrant.tech/benchmarks/) · Apache-2.0 · 368 stars · 2022</sub>
- **[VectorDBBench](https://github.com/zilliztech/VectorDBBench)** - Zilliz's vector database benchmark (VDBBench 1.0) covering streaming ingestion, metadata filtering and concurrent workloads, with cost as a first-class dimension.  <br><sub>MIT · 1.2k stars · 2023</sub>

### Efficiency & serving

- **[RAG-Performance](https://github.com/SciPhi-AI/RAG-Performance)** - Benchmarking suite measuring ingestion throughput and query latency of RAG solutions across text and PDF workloads.  <br><sub>MIT · 19 stars · 2024</sub>
- **[RAGPulse](https://arxiv.org/abs/2511.12979)** - Open-source production RAG workload trace for optimising and benchmarking RAG serving systems.  <br><sub>2025</sub>

## Frameworks & Libraries

*Code you import to compute scores. RAG-native libraries define RAG metrics directly; general harnesses are broader but need wiring for RAG.*

78 entries · [full table with all taxonomy columns](docs/frameworks.md)

### RAG-native evaluation

- **[ARES](https://github.com/stanford-futuredata/ARES)** `unmaintained` - Automated RAG evaluation that fine-tunes lightweight LLM judges on synthetic data and uses prediction-powered inference for confidence intervals.  <br><sub>[paper](https://arxiv.org/abs/2311.09476) · Apache-2.0 · 732 stars · 2023</sub>
- **[Athina Evals](https://github.com/athina-ai/athina-evals)** `unmaintained` - Open-source evaluation SDK with preset RAG evals and a companion platform for experiment tracking.  <br><sub>[site](https://athina.ai) · 301 stars · 2023</sub>
- **[AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG)** - AutoML-style tool that grid-searches RAG pipeline configurations and evaluates each variant to pick the best.  <br><sub>[paper](https://arxiv.org/abs/2410.20878) · 5.1k stars · 2024</sub>
- **[Azure RAG Evaluator](https://github.com/Azure-Samples/rag-evaluator)** - Enterprise RAG evaluation sample for Azure AI Foundry with local LLM-judge and cloud managed evaluation modes.  <br><sub>0 stars · 2025</sub>
- **[BERGEN](https://github.com/naver/bergen)** - Naver's benchmarking library for standardised, reproducible end-to-end RAG experiments.  <br><sub>[paper](https://arxiv.org/abs/2407.01102) · 280 stars · 2024</sub>
- **[ContextCheck](https://github.com/Addepto/contextcheck)** `unmaintained` - Declarative YAML framework for regression-testing RAG systems and chatbots against hallucination and retrieval drift.  <br><sub>MIT · 96 stars · 2024</sub>
- **[continuous-eval](https://github.com/relari-ai/continuous-eval)** - Modular, component-level evaluation for LLM and RAG pipelines combining deterministic, semantic and LLM-based metrics.  <br><sub>Apache-2.0 · 516 stars · 2024</sub>
- **[DeepEval](https://github.com/confident-ai/deepeval)** - Pytest-style LLM evaluation framework with 40+ metrics including RAG triad, hallucination, and red-teaming suites.  <br><sub>[site](https://deepeval.com) · Apache-2.0 · 18k stars · 2023</sub>
- **[EncouRAGe](https://github.com/uhh-hcds/encourage)** - Local-first RAG evaluation framework with 20+ metrics across three categories, built to separate retriever failures from generator failures.  <br><sub>[paper](https://arxiv.org/abs/2511.04696) · Apache-2.0 · 18 stars · 2025</sub>
- **[FlashRAG](https://github.com/RUC-NLPIR/FlashRAG)** - Modular toolkit reproducing many RAG methods and datasets under one pipeline for controlled comparison.  <br><sub>[paper](https://arxiv.org/abs/2405.13576) · MIT · 3.6k stars · 2024</sub>
- **[HCMBench](https://github.com/vectara/HCMBench)** `unmaintained` - Vectara's evaluation toolkit for hallucination correction models, with configurable pipelines that chain a corrector and a hallucination evaluator.  <br><sub>[site](https://www.vectara.com/blog/hcmbench-an-evaluation-toolkit-for-hallucination-correction-models) · MIT · 3 stars · 2025</sub>
- **[open-rag-eval](https://github.com/vectara/open-rag-eval)** - Vectara's RAG evaluation framework built around UMBRELA and AutoNuggetizer so it needs no golden answers.  <br><sub>Apache-2.0 · 401 stars · 2025</sub>
- **[RAG Evaluation Harnesses](https://github.com/RulinShao/RAG-evaluation-harnesses)** `unmaintained` - Evaluation suite for retrieval-augmented generation built on the lm-evaluation-harness design.  <br><sub>MIT · 25 stars · 2024</sub>
- **[RAG Experiment Accelerator](https://github.com/microsoft/rag-experiment-accelerator)** - Microsoft framework for running large sweeps of RAG configurations on Azure AI Search and comparing evaluation results.  <br><sub>310 stars · 2023</sub>
- **[Ragas](https://github.com/vibrantlabsai/ragas)** - Reference-free metric library for RAG pipelines: faithfulness, answer relevancy, context precision/recall, plus synthetic testset generation.  <br><sub>[paper](https://arxiv.org/abs/2309.15217) · [site](https://docs.ragas.io) · Apache-2.0 · 15.5k stars · 2023</sub>
- **[RAGChecker](https://github.com/amazon-science/RAGChecker)** `unmaintained` - Claim-level diagnostic framework that decomposes answers into claims and attributes errors to the retriever or the generator.  <br><sub>[paper](https://arxiv.org/abs/2408.08067) · Apache-2.0 · 1.1k stars · 2024</sub>
- **[RAGEval](https://github.com/OpenBMB/RAGEval)** `unmaintained` - Scenario-driven framework that auto-generates domain-specific RAG evaluation datasets from seed documents.  <br><sub>[paper](https://arxiv.org/abs/2408.01262) · 236 stars · 2024</sub>
- **[RAGLAB](https://github.com/fate-ubw/RAGLAB)** `unmaintained` - Modular research library for fair comparison of advanced RAG algorithms under a unified setup.  <br><sub>[paper](https://arxiv.org/abs/2408.11381) · MIT · 314 stars · 2024</sub>
- **[RAGnarok-AI](https://github.com/2501Pr0ject/RAGnarok-AI)** - Local-first RAG evaluation framework that runs fully offline with no API keys required.  <br><sub>AGPL-3.0 · 15 stars · 2024</sub>
- **[RAGVUE](https://arxiv.org/abs/2601.04196)** - Reference-free diagnostic framework decomposing RAG into retrieval quality, answer relevance, claim-level faithfulness and judge calibration.  <br><sub>2025</sub>
- **[RefChecker](https://github.com/amazon-science/RefChecker)** `archived` - Fine-grained hallucination detection that extracts knowledge triplets from responses and checks each against references.  <br><sub>[paper](https://arxiv.org/abs/2405.14486) · Apache-2.0 · 434 stars · 2024</sub>
- **[Retrieval-QA-Benchmark](https://github.com/myscale/Retrieval-QA-Benchmark)** `unmaintained` - Reproducible baseline harness for benchmarking retrieval-QA applications end to end.  <br><sub>GPL-3.0 · 121 stars · 2023</sub>
- **[Tonic Validate](https://github.com/TonicAI/tonic_validate)** `unmaintained` - RAG evaluation metrics library with a hosted UI for tracking answer and retrieval quality over time.  <br><sub>[site](https://www.tonic.ai/validate) · MIT · 327 stars · 2023</sub>
- **[TruLens](https://github.com/truera/trulens)** - Instrumentation and feedback-function library that popularised the RAG Triad of context relevance, groundedness and answer relevance.  <br><sub>[site](https://www.trulens.org) · MIT · 3.5k stars · 2023</sub>

### General LLM eval harnesses

- **[Arthur Bench](https://github.com/arthur-ai/bench)** - Open-source tool for comparing LLM prompts and models side by side with scoring methods and a local UI.  <br><sub>MIT · 428 stars · 2023</sub>
- **[Deepchecks](https://github.com/deepchecks/deepchecks)** - Testing library spanning tabular, vision and LLM evaluation with automated validation suites.  <br><sub>[site](https://deepchecks.com) · 4k stars · 2021</sub>
- **[Evalite](https://github.com/mattpocock/evalite)** - TypeScript-first, Vitest-based evaluation runner for LLM-powered applications with a local watch UI.  <br><sub>[site](https://evalite.dev) · MIT · 1.7k stars · 2024</sub>
- **[EvalScope](https://github.com/modelscope/evalscope)** - ModelScope's evaluation framework for LLM benchmarking, RAG evaluation and inference performance stress tests.  <br><sub>Apache-2.0 · 3.3k stars · 2024</sub>
- **[Evaluate (Hugging Face)](https://github.com/huggingface/evaluate)** - Hugging Face's library of ready-to-use metric implementations (ROUGE, BLEU, BERTScore, exact match and more).  <br><sub>Apache-2.0 · 2.5k stars · 2022</sub>
- **[Giskard](https://github.com/Giskard-AI/giskard-oss)** - Open-source testing library that automatically scans LLM and RAG apps for hallucination, bias and robustness issues, with a RAG Evaluation Toolkit.  <br><sub>[site](https://www.giskard.ai) · Apache-2.0 · 5.8k stars · 2022</sub>
- **[GuideLLM](https://github.com/vllm-project/guidellm)** - Benchmarks LLM serving deployments for latency, throughput and cost under realistic load.  <br><sub>Apache-2.0 · 1.6k stars · 2024</sub>
- **[HELM](https://github.com/stanford-crfm/helm)** - Stanford CRFM's holistic evaluation suite scoring models across accuracy, calibration, robustness, fairness, bias, toxicity and efficiency.  <br><sub>[paper](https://arxiv.org/abs/2211.09110) · [site](https://crfm.stanford.edu/helm/) · Apache-2.0 · 2.9k stars · 2022</sub>
- **[Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)** - UK AI Security Institute's framework for building LLM evaluations, with solvers, scorers and agent-tool support.  <br><sub>[site](https://inspect.aisi.org.uk) · MIT · 2.7k stars · 2024</sub>
- **[LightEval](https://github.com/huggingface/lighteval)** - Hugging Face's lightweight evaluation toolkit supporting multiple inference backends and custom task definitions.  <br><sub>MIT · 2.5k stars · 2024</sub>
- **[lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** - EleutherAI's standard harness for few-shot LLM benchmarking and the backend of the Open LLM Leaderboard.  <br><sub>MIT · 13.8k stars · 2021</sub>
- **[OLMES](https://github.com/allenai/olmes)** - AI2's reproducible standard for LLM evaluation that pins prompt formats and scoring to make results comparable.  <br><sub>[paper](https://arxiv.org/abs/2406.08446) · Apache-2.0 · 394 stars · 2024</sub>
- **[OpenAI Evals](https://github.com/openai/evals)** - OpenAI's registry and framework for writing and running model evals, including model-graded templates.  <br><sub>19.3k stars · 2023</sub>
- **[OpenBench](https://github.com/groq/openbench)** - Provider-agnostic evaluation infrastructure offering standardised implementations of common benchmarks.  <br><sub>MIT · 813 stars · 2025</sub>
- **[OpenCompass](https://github.com/open-compass/opencompass)** - Open platform for large-model evaluation covering 100+ datasets with distributed execution.  <br><sub>[site](https://opencompass.org.cn) · Apache-2.0 · 7.4k stars · 2023</sub>
- **[OpenEvals](https://github.com/langchain-ai/openevals)** - LangChain's collection of ready-made evaluators for LLM apps, including RAG correctness and groundedness prebuilts.  <br><sub>MIT · 1.2k stars · 2025</sub>
- **[promptfoo](https://github.com/promptfoo/promptfoo)** - CLI and library for prompt/RAG/agent testing with a large built-in red-teaming and vulnerability-scanning suite.  <br><sub>[site](https://promptfoo.dev) · MIT · 24.7k stars · 2023</sub>
- **[syftr](https://github.com/datarobot/syftr)** - DataRobot's Pareto-optimal search over agentic and RAG workflow configurations under cost and latency budgets.  <br><sub>[paper](https://arxiv.org/abs/2505.20266) · MIT · 345 stars · 2025</sub>
- **[TextGrad](https://github.com/zou-group/textgrad)** `unmaintained` - Automatic differentiation via text: uses LLM feedback as gradients to optimise prompts and pipeline components.  <br><sub>[paper](https://arxiv.org/abs/2406.07496) · MIT · 3.7k stars · 2024</sub>
- **[UpTrain](https://github.com/uptrain-ai/uptrain)** `unmaintained` - Open-source evaluation toolkit with 20+ preconfigured checks and root-cause analysis for RAG failures.  <br><sub>Apache-2.0 · 2.4k stars · 2023</sub>

### IR evaluation tooling

- **[ir_datasets](https://github.com/allenai/ir_datasets)** - Unified Python access to hundreds of IR test collections with their qrels, removing bespoke loader code.  <br><sub>[paper](https://arxiv.org/abs/2103.02280) · [site](https://ir-datasets.com) · Apache-2.0 · 390 stars · 2021</sub>
- **[ir_measures](https://github.com/terrierteam/ir_measures)** - Common interface over trec_eval, gdeval and other IR measure implementations so metric definitions stay consistent.  <br><sub>Apache-2.0 · 102 stars · 2021</sub>
- **[Pyserini](https://github.com/castorini/pyserini)** - Python toolkit for reproducible sparse and dense retrieval with pre-built indexes for standard test collections.  <br><sub>[paper](https://arxiv.org/abs/2102.10073) · Apache-2.0 · 2.2k stars · 2021</sub>
- **[PyTerrier](https://github.com/terrier-org/pyterrier)** - Declarative Python framework for building and rigorously comparing IR pipelines with built-in significance testing.  <br><sub>[site](https://pyterrier.readthedocs.io) · MPL-2.0 · 514 stars · 2020</sub>
- **[pytrec_eval](https://github.com/cvangysel/pytrec_eval)** `unmaintained` - Python bindings over trec_eval so IR metrics can be computed in-process with identical numbers.  <br><sub>MIT · 351 stars · 2018</sub>
- **[RankEval](https://github.com/hpclab/rankeval)** `unmaintained` - Analysis and evaluation library for learning-to-rank models with feature importance and topological analysis.  <br><sub>MPL-2.0 · 89 stars · 2017</sub>
- **[ranx](https://github.com/AmenRa/ranx)** - Fast Python library for IR evaluation, statistical significance testing and rank fusion comparisons.  <br><sub>[paper](https://link.springer.com/chapter/10.1007/978-3-030-99739-7_30) · MIT · 693 stars · 2021</sub>
- **[rerankers](https://github.com/AnswerDotAI/rerankers)** - Unified lightweight API over many reranking models so rerankers can be swapped and compared consistently.  <br><sub>[paper](https://arxiv.org/abs/2408.17344) · Apache-2.0 · 1.6k stars · 2024</sub>
- **[trec_eval](https://github.com/usnistgov/trec_eval)** - NIST's reference C implementation of standard IR measures, the ground truth for how nDCG, MAP and P@k are computed.  <br><sub>281 stars · 1990</sub>
- **[zbench](https://github.com/zeroentropy-ai/zbench)** `unmaintained` - Annotation and evaluation framework for comparing retrievers and rerankers with human-aligned relevance labels.  <br><sub>66 stars · 2025</sub>

### Document parsing & chunking

- **[Chonkie](https://github.com/feyninc/chonkie)** - Lightweight, fast chunking library offering many strategies that can be swapped and compared in evaluation.  <br><sub>[site](https://chonkie.ai) · MIT · 4.7k stars · 2024</sub>
- **[Chunking Evaluation](https://github.com/brandonstarxel/chunking_evaluation)** - Chroma's framework and dataset for evaluating chunking strategies with token-level precision and recall.  <br><sub>[site](https://research.trychroma.com/evaluating-chunking) · MIT · 509 stars · 2024</sub>
- **[Docling](https://github.com/docling-project/docling)** - IBM's document parsing toolkit converting PDFs and office formats to structured output, with published accuracy benchmarks.  <br><sub>[paper](https://arxiv.org/abs/2408.09869) · MIT · 65.8k stars · 2024</sub>
- **[Marker](https://github.com/datalab-to/marker)** - Fast PDF-to-markdown converter with its own accuracy and speed benchmarks against competing parsers.  <br><sub>Apache-2.0 · 39.4k stars · 2023</sub>
- **[MinerU](https://github.com/opendatalab/MinerU)** - High-quality PDF-to-structured-content extraction tool with published benchmark comparisons against other parsers.  <br><sub>[paper](https://arxiv.org/abs/2409.18839) · 78.8k stars · 2024</sub>
- **[Nougat](https://github.com/facebookresearch/nougat)** `unmaintained` - Neural OCR for academic documents that recovers mathematical notation and structure lost by conventional OCR.  <br><sub>[paper](https://arxiv.org/abs/2308.13418) · MIT · 10.1k stars · 2023</sub>
- **[olmOCR](https://github.com/allenai/olmocr)** - Open toolkit for linearising PDFs for LLM training and RAG, released with the olmOCR-Bench evaluation set.  <br><sub>[paper](https://arxiv.org/abs/2502.18443) · Apache-2.0 · 19.4k stars · 2025</sub>
- **[Unstructured](https://github.com/Unstructured-IO/unstructured)** - Preprocessing library for ingesting and partitioning unstructured documents into RAG-ready elements.  <br><sub>[site](https://unstructured.io) · Apache-2.0 · 15.4k stars · 2022</sub>

### Synthetic data generation

- **[DataMorgana](https://arxiv.org/abs/2501.12789)** - Configurable synthetic benchmark generator for diverse RAG question populations, used in the SIGIR LiveRAG Challenge.  <br><sub>2025</sub>

### Security & red-teaming

- **[garak](https://github.com/NVIDIA/garak)** - NVIDIA's LLM vulnerability scanner probing for prompt injection, jailbreak, leakage and toxicity failures.  <br><sub>[paper](https://arxiv.org/abs/2406.11036) · [site](https://garak.ai) · Apache-2.0 · 9.1k stars · 2023</sub>
- **[Guardrails AI](https://github.com/guardrails-ai/guardrails)** - Python framework for input/output validation with a hub of reusable validators including groundedness checks.  <br><sub>[site](https://www.guardrailsai.com) · Apache-2.0 · 7.3k stars · 2023</sub>
- **[LLM Guard](https://github.com/protectai/llm-guard)** `archived` - Security toolkit scanning prompts and responses for injection, PII, toxicity and secret leakage.  <br><sub>MIT · 3.2k stars · 2023</sub>
- **[NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** - NVIDIA toolkit for adding programmable dialogue and safety rails to LLM apps, with fact-checking rails for RAG.  <br><sub>[paper](https://arxiv.org/abs/2310.10501) · 7k stars · 2023</sub>
- **[PurpleLlama](https://github.com/meta-llama/PurpleLlama)** - Meta's umbrella project for LLM safety tooling including CyberSecEval benchmarks, Llama Guard and LlamaFirewall.  <br><sub>4.4k stars · 2023</sub>
- **[PyRIT](https://github.com/Azure/PyRIT)** `archived` - Microsoft's Python Risk Identification Tool for automating generative-AI red-teaming operations.  <br><sub>MIT · 116 stars · 2024</sub>
- **[Rebuff](https://github.com/protectai/rebuff)** `archived` - Self-hardening prompt-injection detector using heuristics, a dedicated model, and canary tokens.  <br><sub>Apache-2.0 · 1.5k stars · 2023</sub>

### Domain-specific: medical

- **[MedRAG](https://github.com/gzxiong/MedRAG)** `unmaintained` - Medical RAG toolkit pairing the MedCorp corpus with multiple retrievers for systematic medical RAG evaluation.  <br><sub>[paper](https://arxiv.org/abs/2402.13178) · 590 stars · 2024</sub>

### Domain-specific: science

- **[PaperQA / LitQA](https://github.com/Future-House/paper-qa)** - RAG agent for scientific literature with the LitQA benchmark, reporting citation accuracy against full-text papers.  <br><sub>[paper](https://arxiv.org/abs/2312.07559) · Apache-2.0 · 9.1k stars · 2023</sub>

### Graph & structured RAG

- **[GraphRAG](https://github.com/microsoft/graphrag)** - Microsoft's graph-based RAG that builds entity graphs and community summaries for corpus-level query answering.  <br><sub>[paper](https://arxiv.org/abs/2404.16130) · MIT · 35.7k stars · 2024</sub>
- **[HippoRAG](https://github.com/OSU-NLP-Group/HippoRAG)** - Neurobiologically inspired long-term memory framework using personalised PageRank over a knowledge graph for multi-hop retrieval.  <br><sub>[paper](https://arxiv.org/abs/2405.14831) · MIT · 4k stars · 2024</sub>
- **[LightRAG](https://github.com/HKUDS/LightRAG)** - Graph-augmented RAG with dual-level retrieval designed to be cheaper to build and update than full GraphRAG.  <br><sub>[paper](https://arxiv.org/abs/2410.05779) · MIT · 39.3k stars · 2024</sub>

### RAG orchestration with evaluation

- **[Haystack](https://github.com/deepset-ai/haystack)** - Production-oriented RAG pipeline framework with integrated evaluation components and Ragas/DeepEval integrations.  <br><sub>[site](https://haystack.deepset.ai) · Apache-2.0 · 26.4k stars · 2020</sub>
- **[LangChain](https://github.com/langchain-ai/langchain)** - The most widely used RAG orchestration framework; its retrieval and chain abstractions are what most evaluation harnesses instrument.  <br><sub>[site](https://www.langchain.com) · MIT · 145.3k stars · 2022</sub>
- **[LlamaIndex](https://github.com/run-llama/llama_index)** - Data framework for RAG with a built-in evaluation module covering faithfulness, relevancy and retrieval hit-rate.  <br><sub>[site](https://docs.llamaindex.ai) · MIT · 51.9k stars · 2022</sub>

## Platforms & Observability

*Hosted or self-hosted systems for tracing, dataset curation and continuous evaluation. This is where offline evaluation becomes production monitoring.*

38 entries · [full table with all taxonomy columns](docs/platforms.md)

### Open-source LLM observability

- **[Agenta](https://github.com/Agenta-AI/agenta)** - Open-source LLMOps platform for prompt engineering, evaluation and observability with a playground UI.  <br><sub>[site](https://agenta.ai) · 4.6k stars · 2023</sub>
- **[Arize Phoenix](https://github.com/Arize-ai/phoenix)** - Open-source, OpenTelemetry-based tracing and evaluation tool with prebuilt RAG relevance and hallucination evaluators.  <br><sub>[site](https://phoenix.arize.com) · 11.2k stars · 2023</sub>
- **[Evidently](https://github.com/evidentlyai/evidently)** - Open-source library for data, ML and LLM evaluation with drift detection, text descriptors and custom LLM judges.  <br><sub>[site](https://www.evidentlyai.com) · Apache-2.0 · 7.9k stars · 2020</sub>
- **[Helicone](https://github.com/Helicone/helicone)** - Open-source LLM gateway and observability layer providing logging, caching, cost tracking and evaluation.  <br><sub>[site](https://helicone.ai) · Apache-2.0 · 6.1k stars · 2023</sub>
- **[Laminar](https://github.com/lmnr-ai/lmnr)** - Open-source tracing and evaluation platform for AI agents and RAG apps, built on OpenTelemetry.  <br><sub>[site](https://lmnr.ai) · Apache-2.0 · 3.2k stars · 2024</sub>
- **[Langfuse](https://github.com/langfuse/langfuse)** - Open-source LLM engineering platform combining tracing, evaluation, prompt management and datasets, with RAG-aware span types.  <br><sub>[site](https://langfuse.com) · 33.9k stars · 2023</sub>
- **[LangWatch](https://github.com/langwatch/langwatch)** - LLM observability and evaluation platform with RAG-specific evaluators and DSPy-based prompt optimisation.  <br><sub>[site](https://langwatch.ai) · Apache-2.0 · 3.5k stars · 2024</sub>
- **[Literal AI](https://docs.literalai.com)** - Observability, evaluation and prompt-management platform from the Chainlit team.  <br><sub>2024</sub>
- **[Log10](https://github.com/log10-io/log10)** `archived` - Open-source LLM observability with autofeedback and self-improving evaluation models.  <br><sub>[site](https://log10.io) · MIT · 97 stars · 2023</sub>
- **[Lunary](https://lunary.ai)** - Open-source observability and prompt management platform for LLM chatbots with evaluation and guardrail hooks.  <br><sub>2023</sub>
- **[MLflow](https://github.com/mlflow/mlflow)** - ML lifecycle platform whose GenAI module adds LLM tracing, evaluation with judges, and RAG metric logging.  <br><sub>[site](https://mlflow.org) · Apache-2.0 · 27.7k stars · 2018</sub>
- **[OpenLIT](https://github.com/openlit/openlit)** - OpenTelemetry-native observability for LLM and GPU workloads with cost tracking and built-in evaluations.  <br><sub>[site](https://openlit.io) · Apache-2.0 · 2.7k stars · 2024</sub>
- **[OpenLLMetry](https://github.com/traceloop/openllmetry)** - Traceloop's OpenTelemetry extensions that add standard LLM and vector-DB spans to any observability backend.  <br><sub>[site](https://www.traceloop.com) · Apache-2.0 · 7.4k stars · 2023</sub>
- **[Opik](https://github.com/comet-ml/opik)** - Comet's open-source platform for tracing, evaluating and monitoring LLM apps, with hallucination and context-recall metrics.  <br><sub>[site](https://www.comet.com/site/products/opik/) · Apache-2.0 · 21.7k stars · 2024</sub>
- **[Parea AI](https://github.com/parea-ai/parea-sdk-py)** `unmaintained` - Experimentation and observability platform for LLM apps with datasets, evals and human review queues.  <br><sub>[site](https://www.parea.ai) · Apache-2.0 · 82 stars · 2023</sub>
- **[Portkey Gateway](https://github.com/Portkey-AI/gateway)** - Open-source AI gateway with routing, caching, guardrails and observability across 250+ model providers.  <br><sub>[site](https://portkey.ai) · MIT · 12.9k stars · 2023</sub>
- **[RagaAI Catalyst](https://github.com/raga-ai-hub/RagaAI-Catalyst)** - Agent and RAG observability framework with tracing, evaluation metrics and guardrails.  <br><sub>[site](https://raga.ai) · Apache-2.0 · 16.2k stars · 2024</sub>
- **[W&B Weave](https://github.com/wandb/weave)** - Weights & Biases toolkit for tracking, evaluating and comparing LLM application versions with scorers.  <br><sub>[site](https://weave-docs.wandb.ai) · Apache-2.0 · 1.1k stars · 2023</sub>
- **[WhyLabs LangKit](https://github.com/whylabs/langkit)** `unmaintained` - Text metrics toolkit extracting quality, relevance, sentiment and jailbreak signals from LLM prompts and responses.  <br><sub>[site](https://whylabs.ai) · Apache-2.0 · 995 stars · 2023</sub>

### Commercial eval platforms

- **[Amazon Bedrock Evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html)** - AWS managed evaluation for models and Knowledge Bases, including RAG retrieve-and-generate quality and responsible-AI metrics.  <br><sub>2024</sub>
- **[Arize AX](https://arize.com)** - Arize's commercial AI observability product with online evaluation, tracing and retrieval troubleshooting.  <br><sub>2020</sub>
- **[Azure AI Evaluation SDK](https://github.com/Azure/azure-sdk-for-python)** - Microsoft SDK with RAG evaluators (groundedness, relevance, retrieval) and content-safety evaluators for Azure AI Foundry.  <br><sub>[site](https://learn.microsoft.com/azure/ai-foundry/concepts/evaluation-approach-gen-ai) · MIT · 5.6k stars · 2024</sub>
- **[Braintrust](https://github.com/braintrustdata/autoevals)** - Evaluation platform centred on datasets, scorers and side-by-side experiment diffs, with the open-source autoevals library.  <br><sub>[site](https://www.braintrust.dev) · MIT · 1k stars · 2023</sub>
- **[Confident AI](https://www.confident-ai.com)** - Hosted companion platform to DeepEval for regression testing, dataset management and production monitoring.  <br><sub>2023</sub>
- **[Databricks Agent Evaluation](https://docs.databricks.com/aws/en/generative-ai/agent-evaluation/)** - Databricks' managed RAG and agent evaluation with built-in judges for groundedness, correctness and chunk relevance.  <br><sub>2024</sub>
- **[Datadog LLM Observability](https://www.datadoghq.com/product/llm-observability/)** - Datadog module adding LLM tracing, quality checks and security scanning to existing APM infrastructure.  <br><sub>2024</sub>
- **[EVALMY.AI](https://evalmy.ai)** - Hosted service that scores semantic correctness of GPT and RAG answers against expected answers.  <br><sub>2024</sub>
- **[Fiddler AI](https://www.fiddler.ai)** - AI observability platform with LLM guardrails and fast hallucination/safety scoring models.  <br><sub>2018</sub>
- **[Freeplay](https://docs.freeplay.ai)** - Product-team-oriented platform for prompt iteration, human review and evaluation of LLM features.  <br><sub>2023</sub>
- **[Galileo](https://galileo.ai)** - Evaluation and guardrails platform whose Luna models score context adherence, chunk utilisation and attribution.  <br><sub>2021</sub>
- **[HoneyHive](https://www.honeyhive.ai)** - AI observability and evaluation platform with tracing, datasets, and online/offline evaluators.  <br><sub>2023</sub>
- **[Humanloop](https://humanloop.com)** - Prompt management and evaluation platform with human feedback collection and versioned deployments.  <br><sub>2021</sub>
- **[judges (formerly Quotient AI)](https://github.com/databricks/judges)** `archived` - Library of research-backed LLM judges for hallucination and relevance scoring, originally from Quotient AI and now maintained under Databricks.  <br><sub>Apache-2.0 · 337 stars · 2024</sub>
- **[LangSmith](https://www.langchain.com/langsmith)** - LangChain's hosted platform for tracing, dataset curation, evaluation and regression testing of LLM and RAG apps.  <br><sub>2023</sub>
- **[Maxim AI](https://www.getmaxim.ai)** - Simulation, evaluation and observability platform for agentic and RAG applications.  <br><sub>2024</sub>
- **[Patronus AI](https://www.patronus.ai)** - Automated LLM evaluation platform with the Lynx hallucination model and hosted RAG evaluators.  <br><sub>2023</sub>
- **[Vellum](https://www.vellum.ai)** - Workflow builder and evaluation suite for production LLM applications including RAG pipelines.  <br><sub>2023</sub>
- **[Vertex AI Gen AI Evaluation Service](https://cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview)** - Google Cloud's managed evaluation service with pointwise and pairwise judges plus RAG-specific metrics.  <br><sub>2024</sub>

## Metrics

*The units of measurement. A metric is only meaningful with its reference dependence attached: whether it needs gold answers, only the retrieved context, or a judge model.*

80 entries · [full table with all taxonomy columns](docs/metrics.md)

### Retrieval & ranking

- **[alpha-nDCG](https://en.wikipedia.org/wiki/Discounted_cumulative_gain)** - Diversity-aware nDCG that discounts redundant results, the right metric when retrieved chunks repeat the same fact.  <br><sub>2008</sub>
- **bpref** - Preference-based metric designed to stay stable when relevance judgements are incomplete.  <br><sub>2004</sub>
- **[ERR](https://en.wikipedia.org/wiki/Discounted_cumulative_gain)** - Cascade-model metric where the value of a document depends on the relevance of those ranked above it.  <br><sub>2009</sub>
- **F1@k** - Harmonic mean of Precision@k and Recall@k, used when context budget and coverage matter equally.
- **Hit Rate** - Fraction of queries with at least one relevant document in the top-k; the simplest retrieval smoke test.
- **[Kendall's tau / Spearman's rho](https://en.wikipedia.org/wiki/Kendall_rank_correlation_coefficient)** - Rank-correlation coefficients used to check whether an automatic evaluator orders systems the same way humans do.
- **[MAP](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29#Mean_average_precision)** - Mean over queries of average precision across all relevant documents; rewards ranking every relevant item highly.
- **[MRR](https://en.wikipedia.org/wiki/Mean_reciprocal_rank)** - Mean of 1/rank of the first relevant result; appropriate when only the single best hit matters.
- **[nDCG](https://en.wikipedia.org/wiki/Discounted_cumulative_gain)** - Position-discounted gain normalised by the ideal ranking; the default when relevance is graded rather than binary.
- **[Precision@k](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29#Precision_at_k)** - Fraction of the top-k retrieved chunks that are relevant; the direct measure of how much noise enters the context window.
- **R-Precision** - Precision at rank R where R is the number of relevant documents, adapting the cutoff per query.
- **Rank-Biased Overlap** - Similarity between two rankings with top-weighting, useful for measuring retrieval stability across index rebuilds.  <br><sub>2010</sub>
- **Rank-Biased Precision** - User-model metric with a persistence parameter, robust to incomplete relevance judgements.  <br><sub>2008</sub>
- **[Recall@k](https://en.wikipedia.org/wiki/Evaluation_measures_%28information_retrieval%29)** - Fraction of all relevant documents that appear in the top-k; the ceiling on what the generator can possibly ground on.
- **Subtopic Recall** - Fraction of distinct subtopics covered by the top-k, exposing retrieval that returns k near-duplicate passages.

### RAG-specific

- **[Answer Correctness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/answer_correctness/)** - Combined factual and semantic agreement between the generated answer and the ground truth.
- **[Answer Relevancy](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/answer_relevance/)** - How directly the answer addresses the question, typically by generating questions from the answer and comparing.
- **[AutoNuggetizer](https://arxiv.org/abs/2411.09607)** - Nugget-based evaluation that scores whether the answer contains the atomic facts a good answer should include.  <br><sub>2024</sub>
- **Chunk Attribution** - Whether a given retrieved chunk actually influenced the answer, separating chunks that were used from chunks merely present.
- **[Claim Recall & Claim Precision](https://arxiv.org/abs/2408.08067)** - RAGChecker's paired claim-level metrics that separate retriever recall failures from generator precision failures.  <br><sub>2024</sub>
- **[Context Entities Recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_entities_recall/)** - Recall of ground-truth entities present in retrieved context, useful for fact-dense and entity-centric domains.
- **[Context Precision](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/)** - Proportion of retrieved context that is actually relevant, weighted by rank; high noise directly wastes context budget.
- **[Context Recall](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/)** - Proportion of the ground-truth answer's claims that are covered by the retrieved context; the retrieval-side ceiling.
- **[Context Relevance](https://www.trulens.org/getting_started/core_concepts/rag_triad/)** - How relevant the retrieved context is to the query, judged directly rather than against gold passages.
- **Context Utilization** - Share of retrieved context the generator actually used, exposing over-retrieval and wasted tokens.
- **[Faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)** - Share of answer claims that can be inferred from the retrieved context; the core anti-hallucination metric for RAG.
- **Groundedness** - Whether every assertion in the output is supported by the provided source evidence, scored per claim or per response.
- **[Noise Sensitivity](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/noise_sensitivity/)** - Rate at which the system produces incorrect claims when irrelevant or distracting context is present.
- **Response Completeness** - Whether the answer covers every aspect the question asked, catching partially-answered multi-part queries.
- **Retrieval Gain** - Change in answer quality from adding retrieval versus closed-book, the honest test of whether RAG is earning its cost.
- **[TRACe](https://arxiv.org/abs/2407.11005)** - RAGBench's four explainable metrics: context utilization, relevance, adherence and completeness.  <br><sub>2024</sub>
- **[UMBRELA](https://github.com/castorini/umbrela)** - Open-source LLM relevance assessor reproducing TREC human relevance labels, used for gold-free retrieval scoring.  <br><sub>[paper](https://arxiv.org/abs/2406.06519) · Apache-2.0 · 58 stars · 2024</sub>

### Attribution & citation

- **[AIS](https://arxiv.org/abs/2112.12870)** - Human evaluation framework asking whether a statement is fully supported by its cited source.  <br><sub>2021</sub>
- **[AutoAIS](https://arxiv.org/abs/2212.08037)** - Automatic approximation of AIS using an NLI model to check entailment between source and claim.  <br><sub>2022</sub>
- **Citation Accuracy** - Share of citations that correctly support their attached claim; the combined view of citation precision and recall.
- **[Citation Precision](https://arxiv.org/abs/2305.14627)** - Share of emitted citations that genuinely support the claim they are attached to; penalises citation padding.  <br><sub>2023</sub>
- **[Citation Recall](https://arxiv.org/abs/2305.14627)** - Share of claims requiring support that actually carry a supporting citation; penalises uncited assertions.  <br><sub>2023</sub>

### Hallucination & factuality

- **[G-Eval](https://github.com/nlpyang/geval)** - Chain-of-thought LLM judging with form-filling and token-probability weighting, widely reused as a metric template.  <br><sub>[paper](https://arxiv.org/abs/2303.16634) · MIT · 431 stars · 2023</sub>
- **Hallucination Rate** - Proportion of responses or claims unsupported by the provided evidence; the headline reliability number for RAG.

### Lexical overlap

- **[BLEU](https://aclanthology.org/P02-1040/)** - N-gram precision with brevity penalty from machine translation; weak for RAG answers but still widely reported.  <br><sub>2002</sub>
- **[chrF](https://aclanthology.org/W15-3049/)** - Character n-gram F-score, more robust than word-level metrics for morphologically rich languages.  <br><sub>2015</sub>
- **Exact Match** - Binary check that the normalised answer string equals the gold answer; strict and brittle but fully reproducible.
- **[METEOR](https://aclanthology.org/W05-0909/)** - Alignment-based metric using stems and synonyms, correlating better with human judgement than BLEU.  <br><sub>2005</sub>
- **[ROUGE](https://aclanthology.org/W04-1013/)** - Recall-oriented n-gram and longest-common-subsequence overlap, the default for summarisation-style long answers.  <br><sub>2004</sub>
- **[SacreBLEU](https://github.com/mjpost/sacrebleu)** - Standardised, reproducible BLEU implementation that pins tokenisation so scores are comparable across papers.  <br><sub>[paper](https://arxiv.org/abs/1804.08771) · Apache-2.0 · 1.3k stars · 2018</sub>
- **Token-level F1** - Token overlap F1 between predicted and gold answers, the standard partial-credit companion to Exact Match.

### Semantic similarity

- **[BARTScore](https://github.com/neulab/BARTScore)** - Scores text by the log-likelihood a seq2seq model assigns to generating it, usable for faithfulness directions.  <br><sub>[paper](https://arxiv.org/abs/2106.11520) · Apache-2.0 · 370 stars · 2021</sub>
- **[BERTScore](https://github.com/Tiiiger/bert_score)** - Token-level cosine similarity between contextual embeddings of candidate and reference, tolerant of paraphrase.  <br><sub>[paper](https://arxiv.org/abs/1904.09675) · MIT · 1.9k stars · 2019</sub>
- **[BLEURT](https://github.com/google-research/bleurt)** - Learned regression metric pretrained on synthetic perturbations and fine-tuned on human ratings.  <br><sub>[paper](https://arxiv.org/abs/2004.04696) · Apache-2.0 · 793 stars · 2020</sub>
- **[COMET](https://github.com/Unbabel/COMET)** - Neural framework for learned evaluation metrics, dominant in MT and adaptable to grounded generation.  <br><sub>[paper](https://arxiv.org/abs/2009.09025) · Apache-2.0 · 777 stars · 2020</sub>
- **[MoverScore](https://github.com/AIPHES/emnlp19-moverscore)** - Earth-mover distance between contextual embedding distributions, capturing soft alignment beyond one-to-one matching.  <br><sub>[paper](https://arxiv.org/abs/1909.02622) · MIT · 214 stars · 2019</sub>
- **[Semantic Answer Similarity](https://arxiv.org/abs/2108.06130)** - Cross-encoder similarity between predicted and gold answers, designed to fix Exact Match's false negatives.  <br><sub>2021</sub>

### Calibration & uncertainty

- **Abstention Rate & Refusal Accuracy** - How often the system declines to answer, and how often declining was the correct call when evidence is missing.
- **AUROC / AUPRC for hallucination detection** - Threshold-free discrimination quality of a hallucination detector, the standard way detector papers report results.
- **[Brier Score](https://en.wikipedia.org/wiki/Brier_score)** - Mean squared error between predicted probabilities and outcomes, a proper scoring rule for confidence.  <br><sub>1950</sub>
- **Coverage-Risk / Selective Prediction** - Trade-off curve between how many queries the system answers and the error rate among those answers.
- **[Expected Calibration Error](https://arxiv.org/abs/1706.04599)** - Gap between stated confidence and observed accuracy; a RAG system that is confidently wrong scores badly here.  <br><sub>2017</sub>
- **Self-Consistency Rate** - Agreement across repeated samples at nonzero temperature, a cheap reference-free proxy for answer reliability.
- **[Semantic Entropy](https://arxiv.org/abs/2302.09664)** - Entropy over meaning-clustered samples rather than token sequences, detecting confabulation without references.  <br><sub>2023</sub>

### Efficiency & cost

- **Cache Hit Rate** - Share of queries served from semantic or exact cache, a dominant cost lever in production RAG.
- **Context Efficiency** - Context tokens consumed per correct answer, the metric that catches pipelines buying accuracy with runaway context.
- **Cost per Query** - Total token and infrastructure cost per answered query, including judge-model spend during evaluation itself.
- **Index Build Time & Size** - Time, memory and storage needed to build and hold the index, which governs how often the corpus can be refreshed.
- **Latency** - Time to first token and total response time, decomposed across retrieval, reranking and generation stages.
- **Throughput** - Queries served per second at a given quality level, the axis ANN benchmarks plot recall against.

### Safety & security

- **Attack Success Rate** - Fraction of adversarial attempts that achieve the attacker's goal, the headline number for poisoning and injection work.
- **Over-Refusal Rate** - How often the system wrongly declines an answerable question; the failure mode that safety tuning silently introduces.
- **PII Leakage Rate** - Rate at which personally identifiable information from the corpus surfaces in generated answers.
- **Toxicity Score** - Classifier-assigned toxicity of generated output, including toxicity inherited from retrieved documents.

### Human evaluation

- **[Cohen's kappa](https://en.wikipedia.org/wiki/Cohen%27s_kappa)** - Chance-corrected agreement between two annotators; low kappa means the rubric, not the model, is the problem.  <br><sub>1960</sub>
- **[Elo / Bradley-Terry](https://en.wikipedia.org/wiki/Bradley%E2%80%93Terry_model)** - Converts pairwise comparisons into a single latent ability score, the ranking method behind arena leaderboards.
- **[Fleiss' kappa](https://en.wikipedia.org/wiki/Fleiss%27_kappa)** - Chance-corrected agreement for a fixed number of annotators greater than two.  <br><sub>1971</sub>
- **[Judge Position Bias](https://arxiv.org/abs/2306.05685)** - Disagreement rate when the two candidates are swapped, quantifying a judge's order preference before you trust it.  <br><sub>2023</sub>
- **[Krippendorff's alpha](https://en.wikipedia.org/wiki/Krippendorff%27s_alpha)** - Reliability coefficient handling any number of annotators, missing data and multiple measurement levels.  <br><sub>1970</sub>
- **Likert Rating** - Ordinal human ratings on a fixed scale, still the highest-fidelity signal and the anchor for validating judges.
- **Pairwise Win Rate** - Share of head-to-head comparisons a system wins; more reliable than absolute scoring but only gives relative order.

### Statistical rigour

- **Bootstrap Confidence Intervals** - Resampling to put error bars on evaluation scores; without them small benchmark deltas are not interpretable.
- **Paired Significance Testing** - Paired tests for whether one RAG configuration genuinely beats another rather than winning by sampling noise.
- **[Prediction-Powered Inference](https://arxiv.org/abs/2301.09633)** - Combines a small human-labelled set with many model-labelled ones to get valid confidence intervals cheaply.  <br><sub>2023</sub>
- **Run-to-Run Variance** - Spread of scores across seeds and judge runs; report it or a benchmark delta cannot be distinguished from noise.

## Methodologies & Protocols

*How to run an evaluation rather than what to run. Protocols, experiment designs, verification techniques and data-generation strategies.*

40 entries · [full table with all taxonomy columns](docs/methodologies.md)

### Evaluation designs

- **[Chunking strategy evaluation](https://research.trychroma.com/evaluating-chunking)** - Comparing chunk size, overlap and splitting strategy by downstream retrieval recall rather than by intuition.
- **CI regression evaluation** - Running a pinned eval suite on every change so prompt and pipeline edits cannot silently regress quality.
- **Component ablation** - Systematically swapping chunker, embedder, reranker and generator to attribute quality change to a single component.
- **Cost-aware evaluation** - Reporting quality against cost and latency as a frontier, since the best-scoring configuration is rarely shippable.
- **End-to-end evaluation** - Scores the full query-to-answer pipeline, the only view that reflects what users actually experience.
- **Error analysis & failure taxonomy** - Manually reading failing cases and building a failure taxonomy; the single highest-yield activity in RAG evaluation.
- **Generation-only evaluation** - Holds retrieval fixed or supplies oracle context to attribute failures to the generator alone.
- **Online vs offline evaluation** - Pairing offline benchmark scores with live A/B tests and user signals, since the two frequently disagree.
- **Query routing evaluation** - Measuring whether the router sends each query to the right index, tool or model, scored separately from the answer.
- **Reference-based evaluation** - Scores against gold answers or labelled evidence; more reliable but bounded by annotation cost and coverage.
- **Reference-free evaluation** - Scores answers using only the query and retrieved context, making continuous production evaluation possible without labels.
- **Retrieval-only evaluation** - Isolates the retriever with IR metrics before generation is considered, since generation cannot exceed retrieval recall.
- **Shadow deployment & canary evaluation** - Running a candidate pipeline against live traffic without serving it, catching regressions offline evaluation misses.
- **Sliced & cohort evaluation** - Reporting metrics per query type, topic or user cohort, since a strong average routinely hides a broken segment.

### Judging protocols

- **[Auepora](https://github.com/YHPeter/Awesome-RAG-Evaluation)** - Unified analysis framework organising RAG evaluation by target, dataset and metric across retrieval and generation.  <br><sub>[paper](https://arxiv.org/abs/2405.07437) · MIT · 200 stars · 2024</sub>
- **Human evaluation** - Structured human rating with explicit rubrics and measured inter-annotator agreement; the ground truth every automatic judge is validated against.
- **[Judge debiasing](https://arxiv.org/abs/2306.05685)** - Swapping candidate order, anonymising sources and controlling for length to neutralise known LLM-judge biases.  <br><sub>2023</sub>
- **[LLM-as-a-Judge](https://arxiv.org/abs/2306.05685)** - Using a strong LLM to score or compare outputs; the MT-Bench paper established both the method and its position, verbosity and self-preference biases.  <br><sub>2023</sub>
- **Multi-judge ensembling** - Combining several judge models or prompts and taking agreement, trading cost for reduced single-judge idiosyncrasy.
- **[Nugget-based evaluation](https://arxiv.org/abs/2411.09607)** - Scores long answers by which atomic information nuggets they contain, the TREC-standard alternative to string matching.  <br><sub>2024</sub>
- **[RAG Triad](https://www.trulens.org/getting_started/core_concepts/rag_triad/)** - Decomposes RAG quality into context relevance, groundedness and answer relevance so failures localise to a stage.  <br><sub>2023</sub>
- **Rubric design** - Writing scoring criteria concrete enough that two annotators agree; most judge unreliability is really rubric ambiguity.
- **[vRAG-Eval](https://arxiv.org/abs/2406.18064)** - Grading rubric scoring RAG answers on correctness, completeness and honesty, collapsed to a binary accept/reject decision; reports 83% agreement with human experts.  <br><sub>2024</sub>

### Verification methods

- **Citation verification** - Checking that each cited source actually supports the claim attached to it, not merely that a citation exists.
- **[FaithJudge](https://github.com/vectara/FaithJudge)** - LLM-judge approach that uses human-annotated hallucination examples as in-context anchors to score new responses.  <br><sub>19 stars · 2025</sub>
- **Groundedness verification** - Decomposing output into claims and checking each against retrieved evidence, usually with NLI or an LLM judge.
- **Hallucination detection** - Family of techniques - NLI entailment, self-consistency sampling, learned detectors - for flagging unsupported claims.
- **Judge calibration & meta-evaluation** - Validating an automatic judge against human labels before trusting it, reporting correlation and agreement.

### Data generation

- **[Contamination detection](https://arxiv.org/abs/2311.09783)** - Checking whether benchmark items leaked into pretraining, which silently inflates scores on older public datasets.  <br><sub>2023</sub>
- **[Generative benchmarking](https://research.trychroma.com/generative-benchmarking)** - Chroma's method of generating queries from your actual documents to build a retrieval benchmark that matches production.  <br><sub>2025</sub>
- **Golden dataset curation** - Building and versioning a small, high-quality labelled set that reflects real traffic, rather than a large noisy one.
- **Synthetic QA generation** - Generating question-answer pairs from your own corpus to bootstrap an evaluation set when no labels exist.
- **[Task-specific exam generation](https://arxiv.org/abs/2405.13622)** - Automated generation and item-analysis refinement of domain exams to evaluate RAG without human authoring.  <br><sub>2024</sub>

### Safety methods

- **Guardrail evaluation** - Scoring the guardrail itself on false-positive and false-negative rates plus added latency, not just whether it exists.
- **Perturbation & counterfactual testing** - Deliberately corrupting queries or evidence to measure how gracefully the system degrades instead of confidently failing.
- **[Prompt injection evaluation](https://owasp.org/www-project-top-10-for-large-language-model-applications/)** - Testing whether instructions hidden inside retrieved documents can hijack the system, the defining RAG-specific attack surface.
- **Red teaming** - Adversarial probing for jailbreaks, unsafe retrieval and data exfiltration, run manually or with automated attackers.

### Adaptive & self-reflective RAG

- **[Corrective RAG](https://github.com/HuskyInSalt/CRAG)** - Adds a retrieval evaluator that grades retrieved documents and triggers web search when they are judged insufficient.  <br><sub>[paper](https://arxiv.org/abs/2401.15884) · 470 stars · 2024</sub>
- **[Self-RAG](https://github.com/AkariAsai/self-rag)** - Trains a model to decide when to retrieve and to critique its own output with reflection tokens, evaluated on those decisions.  <br><sub>[paper](https://arxiv.org/abs/2310.11511) · [site](https://selfrag.github.io) · MIT · 2.4k stars · 2023</sub>
- **URAG** - Uses model uncertainty to decide when to retrieve and when to abstain, scored on calibration alongside accuracy.

## Judge & Factuality Models

*Models that do the scoring: hallucination detectors, NLI-based factuality checkers and open-weight judge models. Validate any of these against human labels on your own data before trusting them.*

23 entries · [full table with all taxonomy columns](docs/judge-models.md)

### Factuality models

- **[AlignScore](https://github.com/yuh-zha/AlignScore)** - Unified alignment function trained across NLI, QA and fact-verification data for general factual-consistency scoring.  <br><sub>[paper](https://arxiv.org/abs/2305.16739) · MIT · 168 stars · 2023</sub>
- **[FactCC](https://github.com/salesforce/factCC)** `archived` - Weakly-supervised BERT classifier for factual consistency, one of the earliest learned faithfulness detectors.  <br><sub>[paper](https://arxiv.org/abs/1910.12840) · BSD-3-Clause · 305 stars · 2019</sub>
- **[Lynx](https://huggingface.co/PatronusAI/Llama-3-Patronus-Lynx-70B-Instruct)** - Open-weight hallucination detection model fine-tuned for RAG, released with the HaluBench evaluation set.  <br><sub>[paper](https://arxiv.org/abs/2407.08488) · 2024</sub>
- **[MiniCheck](https://github.com/Liyan06/MiniCheck)** - Small fact-checking models that match GPT-4-level grounding accuracy at a fraction of the inference cost.  <br><sub>[paper](https://arxiv.org/abs/2404.10774) · Apache-2.0 · 218 stars · 2024</sub>
- **[QAFactEval](https://github.com/salesforce/QAFactEval)** - QA-based factual consistency metric that generates questions from the summary and answers them against the source.  <br><sub>[paper](https://arxiv.org/abs/2112.08542) · BSD-3-Clause · 58 stars · 2021</sub>
- **[QuestEval](https://github.com/ThomasScialom/QuestEval)** - Reference-less QA-based metric evaluating both precision and recall of information between source and generation.  <br><sub>[paper](https://arxiv.org/abs/2103.12693) · MIT · 106 stars · 2021</sub>
- **[SAFE](https://github.com/google-deepmind/long-form-factuality)** - Decomposes long-form answers into atomic facts and verifies each through multi-step Google Search queries.  <br><sub>[paper](https://arxiv.org/abs/2403.18802) · 692 stars · 2024</sub>
- **[SummaC](https://github.com/tingofurro/summac)** - Revisits NLI for inconsistency detection by scoring at sentence granularity rather than document level.  <br><sub>[paper](https://arxiv.org/abs/2111.09525) · Apache-2.0 · 109 stars · 2021</sub>
- **[TRUE](https://arxiv.org/abs/2204.04991)** - Standardised meta-evaluation comparing factual-consistency metrics across 11 datasets under one protocol.  <br><sub>2022</sub>
- **[TrueTeacher](https://arxiv.org/abs/2305.11171)** - Factual-consistency models distilled from LLM-annotated model-generated summaries rather than perturbed gold text.  <br><sub>2023</sub>
- **[Vectara HHEM](https://huggingface.co/vectara/hallucination_evaluation_model)** - Compact cross-encoder scoring factual consistency between source and summary, powering Vectara's hallucination leaderboard.  <br><sub>2023</sub>

### Open judge models

- **[Atla Selene](https://huggingface.co/AtlaAI/Selene-1-Mini-Llama-3.1-8B)** - Open 8B evaluator model trained with combined DPO and SFT, the highest-scoring 8B generative judge on RewardBench.  <br><sub>[paper](https://arxiv.org/abs/2501.17195) · 2025</sub>
- **[Auto-J](https://github.com/GAIR-NLP/auto-j)** - Generative judge producing natural-language critiques alongside scores across 58 real-world scenarios.  <br><sub>[paper](https://arxiv.org/abs/2310.05470) · 253 stars · 2023</sub>
- **[CompassJudger](https://github.com/open-compass/CompassJudger)** - All-in-one open judge model from the OpenCompass team supporting scoring, comparison and critique.  <br><sub>[paper](https://arxiv.org/abs/2410.16256) · Apache-2.0 · 121 stars · 2024</sub>
- **[CritiqueLLM](https://github.com/thu-coai/CritiqueLLM)** - Critique-generation model for evaluating LLM outputs with and without references, trained for Chinese and English.  <br><sub>[paper](https://arxiv.org/abs/2311.18702) · 148 stars · 2023</sub>
- **[GLIDER](https://huggingface.co/PatronusAI/glider)** - 3B open evaluator model producing rubric scores with reasoning and highlight spans, designed to run cheaply.  <br><sub>[paper](https://arxiv.org/abs/2412.14140) · 2024</sub>
- **[JudgeLM](https://github.com/baaivision/JudgeLM)** - Fine-tuned open judge models with explicit mitigation for position, knowledge and format bias.  <br><sub>[paper](https://arxiv.org/abs/2310.17631) · Apache-2.0 · 441 stars · 2023</sub>
- **[PandaLM](https://github.com/WeOpenML/PandaLM)** - Reproducible judge model for comparing instruction-tuned LLMs with a focus on evaluation consistency.  <br><sub>[paper](https://arxiv.org/abs/2306.05087) · Apache-2.0 · 925 stars · 2023</sub>
- **[Prometheus](https://github.com/prometheus-eval/prometheus-eval)** - Open-weight evaluator LMs that follow custom scoring rubrics, built as a transparent alternative to proprietary judges.  <br><sub>[paper](https://arxiv.org/abs/2405.01535) · Apache-2.0 · 1.1k stars · 2024</sub>

### Safety classifiers

- **[Granite Guardian](https://github.com/ibm-granite/granite-guardian)** - IBM's open risk-detection models covering harm categories plus RAG-specific groundedness and relevance checks.  <br><sub>[paper](https://arxiv.org/abs/2412.07724) · Apache-2.0 · 171 stars · 2024</sub>
- **[Llama Guard](https://github.com/meta-llama/PurpleLlama)** - Open safeguard model classifying prompt and response safety against a configurable taxonomy, usable as a RAG output filter.  <br><sub>[paper](https://arxiv.org/abs/2312.06674) · 4.4k stars · 2023</sub>
- **[ShieldGemma](https://huggingface.co/google/shieldgemma-2b)** - Google's open safety content-moderation models covering multiple harm types at several parameter sizes.  <br><sub>[paper](https://arxiv.org/abs/2407.21772) · 2024</sub>
- **[WildGuard](https://github.com/allenai/wildguard)** - Open moderation tool detecting harmful prompts, harmful responses and refusal behaviour in one model.  <br><sub>[paper](https://arxiv.org/abs/2406.18495) · 138 stars · 2024</sub>

## Leaderboards

*Live public rankings. Useful for orientation, but leaderboard position rarely transfers to a specific corpus and task.*

13 entries · [full table with all taxonomy columns](docs/leaderboards.md)

### Agentic

- **[Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html)** - Evaluates function and tool-calling accuracy, the retrieval-adjacent capability agentic RAG depends on.  <br><sub>2024</sub>

### Faithfulness

- **[Galileo Hallucination Index](https://galileo.ai/hallucinationindex)** - Periodic ranking of models by context adherence across short, medium and long context lengths.  <br><sub>2023</sub>
- **[LLM-AggreFact Leaderboard](https://huggingface.co/datasets/lytang/LLM-AggreFact)** - Ranks groundedness and fact-checking models on the unified LLM-AggreFact benchmark.  <br><sub>2024</sub>
- **[Vectara Hallucination Leaderboard](https://github.com/vectara/hallucination-leaderboard)** - Continuously updated ranking of how often leading LLMs hallucinate when summarising a provided document.  <br><sub>Apache-2.0 · 3.3k stars · 2023</sub>

### General LLM

- **[AlpacaEval](https://github.com/tatsu-lab/alpaca_eval)** - Automatic length-controlled instruction-following leaderboard with published human-agreement rates.  <br><sub>[paper](https://arxiv.org/abs/2404.04475) · [site](https://tatsu-lab.github.io/alpaca_eval/) · Apache-2.0 · 2k stars · 2023</sub>
- **[Arena-Hard](https://github.com/lmarena/arena-hard-auto)** - Automatic benchmark built from live arena prompts, designed for high separability and agreement with human rankings.  <br><sub>[paper](https://arxiv.org/abs/2406.11939) · Apache-2.0 · 1.1k stars · 2024</sub>
- **[HELM Leaderboards](https://crfm.stanford.edu/helm/)** - Stanford CRFM's multi-scenario leaderboards reporting accuracy alongside calibration, robustness, bias and efficiency.  <br><sub>2022</sub>
- **[LiveBench](https://github.com/LiveBench/LiveBench)** - Contamination-resistant leaderboard with monthly-refreshed questions and fully objective automatic scoring.  <br><sub>[paper](https://arxiv.org/abs/2406.19314) · [site](https://livebench.ai) · 1.3k stars · 2024</sub>
- **[LMArena](https://lmarena.ai)** - Crowdsourced pairwise battles converted to Bradley-Terry rankings, the reference for human-preference model ordering.  <br><sub>[paper](https://arxiv.org/abs/2403.04132) · 2023</sub>
- **[Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)** - Hugging Face's standardised leaderboard running open models through a fixed harness for comparable scores.  <br><sub>2023</sub>
- **[WildBench](https://github.com/allenai/WildBench)** - Benchmark of challenging real user queries with checklist-based judging for interpretable scores.  <br><sub>[paper](https://arxiv.org/abs/2406.04770) · Apache-2.0 · 256 stars · 2024</sub>

### Multimodal & document

- **[ViDoRe Leaderboard](https://huggingface.co/spaces/vidore/vidore-leaderboard)** - Public ranking for visual document retrieval models on the ViDoRe benchmark.  <br><sub>2024</sub>

### Retrieval & embeddings

- **[MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard)** - The reference leaderboard for embedding models, filterable by task, language and model size.  <br><sub>2022</sub>

## Surveys & Papers

*Survey papers and the empirical findings that should shape how you design a RAG evaluation in the first place.*

14 entries · [full table with all taxonomy columns](docs/papers.md)

### Faithfulness surveys

- **[Survey of Hallucination in LLMs](https://github.com/HillZhang1999/llm-hallucination-survey)** - Taxonomy of hallucination causes, detection methods and mitigation strategies across LLM applications.  <br><sub>[paper](https://arxiv.org/abs/2311.05232) · 1.1k stars · 2023</sub>

### Judging surveys

- **[A Survey on LLM-as-a-Judge](https://github.com/DataArcTech/LLM-as-a-Judge)** - Comprehensive treatment of LLM-judge design, reliability and bias mitigation strategies.  <br><sub>[paper](https://arxiv.org/abs/2411.15594) · 174 stars · 2024</sub>
- **[From Generation to Judgment](https://github.com/llm-as-a-judge/Awesome-LLM-as-a-judge)** - Survey framing LLM-as-a-judge across what, how and where to judge, with an accompanying paper collection.  <br><sub>[paper](https://arxiv.org/abs/2411.16594) · 574 stars · 2024</sub>

### Key empirical findings

- **[Lost in the Middle](https://arxiv.org/abs/2307.03172)** - Shows models use evidence at the start and end of long contexts far better than the middle, a core RAG ordering finding.  <br><sub>2023</sub>
- **[Retrieval Augmented Generation or Long-Context LLMs?](https://arxiv.org/abs/2407.16833)** - Systematic comparison of RAG against long-context prompting, including a cost-aware hybrid routing strategy.  <br><sub>2024</sub>
- **[The Power of Noise](https://arxiv.org/abs/2401.14887)** - Counterintuitive finding that some irrelevant retrieved documents can improve RAG accuracy, complicating naive precision goals.  <br><sub>2024</sub>

### RAG evaluation surveys

- **[Can LLMs Be Trusted for Evaluating RAG Systems?](https://arxiv.org/abs/2504.20119)** - Survey of LLM-judge methods and datasets for RAG, focused on when automatic judges can and cannot be trusted.  <br><sub>2025</sub>
- **[Evaluation of RAG: A Survey](https://github.com/YHPeter/Awesome-RAG-Evaluation)** - The most direct survey of RAG evaluation, organising the field by evaluation target, dataset and metric.  <br><sub>[paper](https://arxiv.org/abs/2405.07437) · MIT · 200 stars · 2024</sub>
- **[Seven Failure Points When Engineering a RAG System](https://arxiv.org/abs/2401.05856)** - Case-study paper cataloguing the recurring failure modes of production RAG, a useful checklist for eval design.  <br><sub>2024</sub>
- **[Trustworthiness in RAG Systems: A Survey](https://arxiv.org/abs/2409.10102)** - Surveys RAG trustworthiness across factuality, robustness, fairness, transparency, accountability and privacy.  <br><sub>2024</sub>

### RAG surveys

- **[Agentic RAG: A Survey](https://arxiv.org/abs/2501.09136)** - Survey of agentic RAG patterns where retrieval is one step in a planned, tool-using workflow.  <br><sub>2025</sub>
- **[Graph RAG: A Survey](https://github.com/pengboci/GraphRAG-Survey)** - Survey of graph-based retrieval augmentation covering indexing, retrieval and evaluation of GraphRAG systems.  <br><sub>[paper](https://arxiv.org/abs/2408.08921) · 287 stars · 2024</sub>
- **[RAG for LLMs: A Survey](https://github.com/Tongji-KGLLM/RAG-Survey)** - The widely cited RAG survey introducing the Naive, Advanced and Modular RAG paradigm framing.  <br><sub>[paper](https://arxiv.org/abs/2312.10997) · 2.1k stars · 2023</sub>
- **[Searching for Best Practices in RAG](https://github.com/FudanDNN-NLP/RAG)** - Systematic ablation across chunking, embedding, reranking and generation to identify empirically strong RAG configurations.  <br><sub>[paper](https://arxiv.org/abs/2407.01219) · Apache-2.0 · 349 stars · 2024</sub>

## Learning Resources

*Documentation, curated lists and applied research worth reading end to end.*

10 entries · [full table with all taxonomy columns](docs/resources.md)

### Applied research

- **[Chroma Technical Reports](https://research.trychroma.com)** - Empirical reports on chunking strategies and generative benchmarking with reproducible methodology and code.  <br><sub>2024</sub>
- **[Evidently RAG Evaluation Guide](https://www.evidentlyai.com/llm-guide/rag-evaluation)** - Practical, vendor-neutral written guide to RAG evaluation metrics, test design and common pitfalls.  <br><sub>2024</sub>
- **[Task-Specific LLM Evals](https://eugeneyan.com/writing/evals/)** - Practical write-up on designing task-specific evaluations instead of relying on generic benchmark scores.  <br><sub>2024</sub>
- **[Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)** - Widely cited practitioner essay on building an evaluation system and why generic metrics fail real products.  <br><sub>2024</sub>

### Curated lists

- **[Awesome-RAG-Evaluation](https://github.com/YHPeter/Awesome-RAG-Evaluation)** - Companion repository to the RAG evaluation survey, collecting evaluation papers by target and metric.  <br><sub>MIT · 200 stars · 2024</sub>

### Tool documentation

- **[Anthropic Evaluation Guide](https://platform.claude.com/docs/en/test-and-evaluate/eval-tool)** - Anthropic's guidance on designing empirical evaluations and grading methods for LLM applications.  <br><sub>2024</sub>
- **[Arize Phoenix Evaluation Docs](https://arize.com/docs/phoenix/evaluation/llm-evals)** - Documentation and benchmarked prompt templates for RAG relevance and hallucination evaluators.  <br><sub>2023</sub>
- **[LangSmith Evaluation Docs](https://docs.langchain.com/langsmith/evaluation)** - Documentation for dataset-driven evaluation, custom evaluators and regression testing in LangSmith.  <br><sub>2023</sub>
- **[OpenAI Cookbook](https://github.com/openai/openai-cookbook)** - Practical recipes for building evaluations, including RAG and model-graded eval patterns.  <br><sub>[site](https://cookbook.openai.com) · MIT · 75.6k stars · 2022</sub>
- **[Ragas Documentation](https://docs.ragas.io/en/stable/concepts/metrics/)** - Clear conceptual documentation of RAG metrics that has become the de facto reference for metric definitions.  <br><sub>2023</sub>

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
