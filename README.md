# ✈️ Agentic AI Travel Planner

A chat app that turns a request such as *"3 days in Goa from Kolkata, beaches, hotel under 4000"* into an itinerary with flight and hotel options. An LLM agent decides which tools to call and answers from their results.

> Hotel and flight data are **synthetic**. Nothing is real or bookable.

## Features
- **Agentic tool calling:** the model chooses among place, hotel and flight search
- **Retrieval (RAG):** semantic search over tourist places, filtered by city
- **Structured filtering:** Pandas filters on city, route, price and star rating
- **Chat interface:** follow-up questions keep the conversation context
- **Evaluation suite:** retrieval ranking, tool choice, arguments, grounding, latency and tokens

## Tech stack
| Part | Tool |
|---|---|
| Agent | LangChain `create_agent` |
| LLM | `openai/gpt-oss-120b` on Groq |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` |
| Vector store | ChromaDB (in memory) |
| Data filtering | Pandas |
| UI | Streamlit |

## Architecture
```mermaid
flowchart LR
    U[User] --> S[Streamlit chat] --> A[LLM agent]
    A --> P[search_places] --> C[(ChromaDB)]
    A --> H[search_hotels] --> HC[(hotels.csv)]
    A --> F[search_flights] --> FC[(flights.csv)]
    A --> R[Itinerary]
```

## How it works
1. The chat history is sent to the agent.
2. If origin, destination or trip length is missing, the prompt tells the agent to ask.
3. The agent calls the tools it needs. Place search embeds the traveller's interests and ranks places in that city; hotel and flight search return up to 5 matches, cheapest first.
4. The model writes the itinerary, options and an estimated total.

## Supported cities
Delhi, Mumbai, Kolkata, Bengaluru, Goa, Jaipur, Kochi and Varanasi.

## Project structure
    app.py                    Streamlit UI
    generate_data.py          Recreates the synthetic hotel and flight CSVs
    requirements.txt          Dependencies
    src/agent.py              Model, system prompt and tools
    src/rag.py                Embeddings and vector search
    src/filters.py            Hotel and flight filters
    data/                     places.csv, hotels.csv, flights.csv
    evaluation/cases.py       Labelled test cases
    evaluation/metrics.py     Scoring functions
    evaluation/evaluate.py    Evaluation runner
    tests/                    Unit tests

## Setup
Needs **Python 3.12** and a free API key from https://console.groq.com

Windows (PowerShell):

    py -3.12 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    copy .streamlit\secrets.toml.example .streamlit\secrets.toml

macOS or Linux:

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    cp .streamlit/secrets.toml.example .streamlit/secrets.toml

Add your key to `.streamlit/secrets.toml`, then run:

    python -m streamlit run app.py

The embedding model downloads on first use. Never commit your key.

## Example prompts
- `Plan 3 days in Goa from Kolkata. I like beaches. Hotel under 4000.`
- `Show 4 star or better hotels in Jaipur.`
- `Find flights from Delhi to Varanasi under 6000.`

## Evaluation
    python -m evaluation.evaluate retrieval     # no API key needed

For the agent evaluation, set the key first:

    $env:GROQ_API_KEY="your_key"        # PowerShell
    export GROQ_API_KEY="your_key"      # macOS or Linux
    python -m evaluation.evaluate agent

### Results (one run)
| Metric | Score | Random baseline |
|---|---|---|
| Retrieval Hit@1 (16 queries) | 1.00 | 0.33 |
| Retrieval MRR@3 (16 queries) | 1.00 | 0.61 |
| Tool selection accuracy (8 cases) | 100% | |
| Argument accuracy (cases that expect tools) | 100% | |
| Grounded answer rate (8 cases) | 100% | |
| Mean latency per case | 4.6 s | |
| Mean tokens per case | about 1,623 | |

**Reading these results:** the test set is small and hand-written, with only 3 places per city, so perfect scores do not show the system is error-free. Grounding checks flight codes and hotel names only, not prices, places or totals. Latency and tokens vary between runs.

## Tests
    python -m pip install pytest
    python -m pytest

## Deployment (Streamlit Community Cloud)
1. Push the repository to GitHub.
2. At https://share.streamlit.io create an app with main file `app.py`.
3. In Advanced settings choose Python 3.12 and add the secret `GROQ_API_KEY = "..."`.

## Troubleshooting
| Problem | Fix |
|---|---|
| `onnxruntime` has no matching distribution | Recreate the environment with Python 3.12 |
| `streamlit` is not recognised | Install requirements, then use `python -m streamlit run app.py` |
| `export` is not recognised | In PowerShell use `$env:NAME="value"` |
| Unauthenticated HF Hub warning | Safe to ignore; `HF_TOKEN` is optional |

## Limitations and future work
- Replace synthetic data with real flight and hotel APIs
- Add more cities, places and harder test cases
- Check prices and totals in answers, not only names
- Compare models on accuracy, latency and tokens