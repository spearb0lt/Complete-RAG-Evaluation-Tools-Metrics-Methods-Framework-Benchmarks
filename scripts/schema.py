"""Canonical column order and controlled vocabularies for data/entries.csv."""

COLUMNS = [
    "id",                    # stable kebab-case slug, unique
    "name",                  # display name
    "aliases",               # semicolon-separated
    "section",               # top-level README section
    "category",              # subsection within the section
    "type",                  # Benchmark | Dataset | Framework | Library | Platform |
                             # Tool | Metric | Metric family | Methodology | Model |
                             # Leaderboard | Survey | Guide | Course | Benchmark track
    "primary_criterion",
    "secondary_criteria",    # semicolon-separated
    "description",           # one sentence, no trailing period needed
    "repo_url",
    "paper_url",
    "home_url",
    "license",               # SPDX, auto-filled from GitHub
    "stars",                 # auto-filled
    "last_activity",         # auto-filled (YYYY-MM-DD)
    "year",                  # first release / publication year
    "modality",              # text | multimodal | long-context | multilingual | structured | code | any
    "pipeline_layer",        # retrieval | generation | end-to-end | indexing | monitoring | data
    "reference_dependence",  # reference-free | reference-based | judge-based | hybrid | n/a
    "deployment_stage",      # offline | development | ci | production | any
    "automation_source",     # human | heuristic | llm-judge | learned-judge | mixed | n/a
    "tags",                  # semicolon-separated free tags
    "status",                # active | archived | unmaintained | unverified
    "notes",
]

SECTIONS = [
    "Benchmarks & Datasets",
    "Frameworks & Libraries",
    "Platforms & Observability",
    "Metrics",
    "Methodologies & Protocols",
    "Judge & Factuality Models",
    "Leaderboards",
    "Surveys & Papers",
    "Learning Resources",
]
