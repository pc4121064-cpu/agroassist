# 🌾 AgroAssist

An **offline-first AI agricultural assistant** for Nigerian smallholder farmers,
built on **Gemma 4 E2B** running locally via **Ollama**. AgroAssist guides a
farmer from the first day of farming until harvest or sale — no internet
connection required after setup.

Built for the **Build with Gemma Hackathon** — Agriculture & Food Security track.

## Why This Matters

Many farmers, especially beginners, struggle because reliable agricultural
knowledge is scattered, expensive, or difficult to access. This leads to poor
yields, undiagnosed crop/livestock disease, and poor record keeping. AgroAssist
puts that knowledge in one offline app.

## Features

| Feature | What it does |
|---|---|
| 🌱 Crop Knowledge | Full cultivation guide (land prep → storage) for Food Crops, Cash Crops, Horticulture, Forestry |
| 🐄 Animal Farming | Full rearing guide (housing → marketing) for Livestock, Poultry, Fishery, Apiculture, Heliculture, Sericulture |
| 🩺 Disease Diagnosis | Free-text symptom description → possible disease, treatment, pesticide/medicine, prevention, and when to call an extension officer |
| 📅 Step-by-Step Guide | Week-by-week timeline from planting/purchase to harvest |
| 🏭 Value Addition | Turns raw farm output (cash crops, tree/wood, animal skin/hide) into a finished, sellable product with step-by-step processing instructions |
| 📊 Farm Census | Digital record-keeping (replaces the paper notebook) for crops and livestock, with summaries and charts |
| 🧭 Farm Planner | Customized plan based on farm size, budget, region, and season |

## Why Gemma 4

Gemma 4 E2B serves as the intelligent agricultural assistant at the core of
AgroAssist. It interprets farmers' questions written in natural language,
provides personalized step-by-step cultivation and rearing guidance, explains
disease symptoms, recommends treatment options, and generates easy-to-understand
farming instructions tailored to the selected crop or livestock category.

We use **prompt engineering, not fine-tuning** — each feature has a dedicated
system prompt (see `prompts.py`) that enforces a consistent, structured,
beginner-friendly output format (fixed section headings, plain language, safety
notes). This keeps responses reliable and auditable without needing a training
pipeline, which matters for a one-day build and for a model that needs to run
on modest, low-connectivity hardware.

The E2B size was chosen specifically because it can run locally via Ollama on
low-spec hardware (this was built and tested on a 4GB RAM laptop), which
matches the real hardware constraints of the rural/offline environments this
tool targets.

## Architecture

```
agroassist/
├── app.py              # Streamlit UI - all 6 feature pages
├── ollama_client.py    # Wrapper around local Ollama calls (streaming + health check)
├── prompts.py          # All prompt engineering - system prompts per feature
├── census.py           # Pandas-backed CSV record-keeping for Farm Census
├── data/                # CSV storage (created automatically on first run)
├── requirements.txt
└── README.md
```

Flow: **Streamlit UI** → builds a (system_prompt, user_prompt) pair via
**prompts.py** → sent to **ollama_client.py** → local **Gemma 4 E2B** model via
**Ollama** → streamed back into the UI. The **Farm Census** feature is the one
exception: it's pure Pandas/CSV, no model call, by design (record-keeping
should be fast, deterministic, and not dependent on the LLM).

## Setup & Run

1. Install [Ollama](https://ollama.com) and pull the model:
   ```bash
   ollama pull gemma4-e2b
   ```
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```
4. Open the local URL Streamlit prints (usually `http://localhost:8501`).

> If your local model tag differs from `gemma4-e2b`, update `MODEL_NAME` in
> `ollama_client.py`.

## Challenges Faced (1-Day Build)

- **Hardware constraints**: built and tested on a 4GB RAM laptop, which shaped
  the decision to use the E2B model size and avoid any local fine-tuning.
- **Prompt consistency**: getting Gemma to reliably use the same section
  headings across different crops/animals required iterating on the system
  prompts until the structure held even for less common inputs.
- **Offline-first design**: everything, including record storage, had to work
  without any network call so the tool is genuinely usable in low-connectivity
  rural areas.

## Future Work

- Weather forecasts and market price predictions
- Fertilizer recommendation engine
- Voice support in English and local Nigerian languages (Igbo, Yoruba, Hausa, Pidgin)
- Image-based disease detection (photo upload)
- Packaged offline installer for non-technical users

## Track

**Agriculture & Food Security**
