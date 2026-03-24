# Interview-to-PRD Agent

> Transform a single user interview transcript into a structured, evidence-grounded feature PRD — powered by a 3-step agentic pipeline with human-in-the-loop feature selection.

## Why This Exists

Product managers spend hours manually extracting insights from interview transcripts and translating them into actionable PRDs. This agent automates the insight→feature→PRD pipeline while keeping the PM in control at the critical decision point.

**The problem it solves:**
- Reading a 30-minute interview transcript and writing a PRD takes 2–4 hours
- Insights get lost or paraphrased without evidence
- PRDs often lack traceability to real user quotes

## How It Works

```
┌─────────────────┐
│  Interview       │   Product
│  Transcript      │   Context (JSON)
└────────┬────────┘       │
         │                │
         ▼                ▼
┌─────────────────────────────┐
│  Step 1: Insight Extractor  │  → pain points, goals, unmet needs
│  (LLM + structured output) │     with verbatim quotes
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  Step 2: Feature Recommender│  → 3 candidates: conservative,
│  (LLM + structured output) │     balanced, ambitious
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  🧑 Human-in-the-Loop      │  PM picks 1 of 3 features
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  Step 3: PRD Generator      │  → structured PRD with
│  (LLM + structured output) │     evidence, metrics, scope
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  Output: Markdown + JSON    │
└─────────────────────────────┘
```

## Key Design Decisions

| Decision | Choice | Why |
|---|---|---|
| LLM integration | OpenAI SDK (supports DashScope/Qwen) | Portable, well-documented, supports JSON mode |
| Output format | Pydantic → JSON → Markdown | Structured data enables evaluation; Markdown is human-readable |
| Feature selection | Human picks 1 of 3 | Keeps PM in control; avoids the "agent decided for you" problem |
| Prompt design | Role + rules + schema | Explicit constraints reduce hallucination and ensure grounding |

## Quick Start

### Prerequisites

- Python 3.11+
- An OpenAI API key (or DashScope/Qwen key)

### Setup

```bash
git clone https://github.com/Nianwu025/interview-to-prd-agent.git
cd interview-to-prd-agent

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
# Edit .env and add your API key
```

### Run with Sample Data

```bash
python main.py
```

This runs the agent on the included sample interview (a university student discussing second-hand trading pain points).

### Run with Your Own Data

```bash
python main.py \
  --transcript path/to/your/transcript.txt \
  --context path/to/your/context.json
```

**context.json format:**
```json
{
  "product_name": "Your Product",
  "product_context": "Brief description",
  "target_user": "Target persona",
  "business_goal": "Current objective",
  "focus_area": "Optional focus area",
  "constraints": "Team/time/tech constraints",
  "language": "zh-CN"
}
```

## Project Structure

```
interview-to-prd-agent/
├── main.py                          # CLI entry point & orchestrator
├── src/
│   ├── agent/
│   │   ├── insight_extractor.py     # Step 1: transcript → insights
│   │   ├── feature_recommender.py   # Step 2: insights → 3 features
│   │   └── prd_generator.py         # Step 3: feature → PRD
│   ├── models/
│   │   ├── input_schema.py          # Input data contracts
│   │   ├── insight_schema.py        # InterviewInsights model
│   │   ├── feature_schema.py        # FeatureRecommendations model
│   │   └── prd_schema.py            # PRDDocument model
│   ├── prompts/
│   │   ├── insight_prompt.py        # Insight extraction prompt
│   │   ├── feature_prompt.py        # Feature recommendation prompt
│   │   └── prd_prompt.py            # PRD generation prompt
│   └── utils/
│       ├── llm_client.py            # LLM API wrapper (OpenAI/DashScope)
│       └── renderer.py              # JSON → Markdown renderer
├── examples/
│   ├── sample_transcript.txt        # Sample interview transcript
│   └── sample_context.json          # Sample product context
├── eval/
│   └── rubric.md                    # Evaluation rubric (9 criteria)
├── output/                          # Generated outputs (gitignored)
├── requirements.txt
├── .env.example
└── LICENSE
```

## Prompt Engineering Highlights

Each agent step uses a carefully designed prompt with:

1. **Role assignment** — Sets expertise context (user researcher / PM)
2. **Explicit rules** — Constraints that prevent common failure modes:
   - "Quotes must be verbatim, not paraphrased"
   - "Requirements must be testable, not vague"
   - "3 features must be meaningfully different"
3. **Schema injection** — Pydantic model schema appended to guide structured output
4. **Language matching** — Output language follows the transcript language

## Evaluation

The agent is evaluated using a **Minimal Verifiable Evaluation (MVE)** framework:

- **6 test transcripts** covering clear, noisy, minimal, contradictory, and cross-domain signals
- **3 runs per transcript** to measure consistency
- **9 scoring criteria** across 3 layers (Insight / Feature / PRD)
- **Pass threshold**: Average ≥ 30/45 (67%)

See [`eval/rubric.md`](eval/rubric.md) for the full rubric.

## Using with DashScope (Qwen)

Edit `.env`:

```env
OPENAI_API_KEY=sk-your-dashscope-key
LLM_PROVIDER=dashscope
LLM_MODEL=qwen-plus
```

The agent uses OpenAI's SDK with a custom base URL, so any OpenAI-compatible API works.

## Roadmap

- [ ] Batch mode: process multiple transcripts and merge insights
- [ ] Web UI (Streamlit) for non-technical PMs
- [ ] Multi-transcript synthesis: cross-interview pattern detection
- [ ] Export to Notion / Feishu docs

## License

MIT — see [LICENSE](LICENSE).
